"""Prepare listening WAVs from scripts and keep DB durations in sync."""

from __future__ import annotations

import asyncio
import logging
from pathlib import Path

from sqlalchemy import select

from app.config import settings
from app.db.models import AudioAsset
from app.db.session import SessionLocal
from app.services.audio_stems import recording_stems_for, speech_stem_for
from app.services.stt import audio_duration_seconds
from app.services.tts import audio_path_for, ensure_script_wav, wav_is_playable

logger = logging.getLogger("northband.tts")


def human_recording_for(stem: str, accent: str = "") -> Path | None:
    """Prefer a dropped-in human WAV over TTS when present."""
    base = settings.upload_path / "content" / "recordings"
    names = [f"{stem}_{accent}.wav", f"{stem}.wav"] if accent else [f"{stem}.wav"]
    for name in names:
        path = base / name
        if wav_is_playable(path, min_seconds=3.0):
            return path
    return None


def first_human_recording(asset: AudioAsset) -> Path | None:
    accent = asset.accent or "en-GB"
    for stem in recording_stems_for(asset):
        found = human_recording_for(stem, accent)
        if found:
            return found
    return None


def asset_file(uri: str) -> Path:
    return settings.upload_path / "content" / "audio" / Path(uri).name


async def ensure_asset_audio(asset: AudioAsset) -> float:
    dest = asset_file(asset.uri)
    # If the URI is stale (old sine-tone name), rewrite to a hashed speech file.
    hashed = audio_path_for(
        speech_stem_for(asset),
        asset.transcript or "",
        asset.accent or "en-GB",
    )
    if dest.name.startswith("listening_demo") or dest.name.startswith("listening_section") or not dest.name.endswith(".wav"):
        dest = hashed
        asset.uri = f"content/audio/{hashed.name}"
    recorded = first_human_recording(asset)
    if recorded and recorded.resolve() != dest.resolve():
        dest.parent.mkdir(parents=True, exist_ok=True)
        payload = await asyncio.to_thread(recorded.read_bytes)
        await asyncio.to_thread(dest.write_bytes, payload)
        duration = audio_duration_seconds(dest) or 0.0
        asset.uri = f"content/audio/{dest.name}"
        asset.duration_sec = duration
        return duration
    duration = await asyncio.to_thread(
        ensure_script_wav,
        asset.transcript or "",
        dest,
        asset.accent or "en-GB",
    )
    asset.uri = f"content/audio/{dest.name}"
    asset.duration_sec = duration
    return duration


async def warmup_listening_audio() -> None:
    if not settings.tts_warmup_on_start:
        return
    try:
        async with SessionLocal() as db:
            asset_ids = list((await db.scalars(select(AudioAsset.id))).all())
        for asset_id in asset_ids:
            async with SessionLocal() as db:
                asset = await db.get(AudioAsset, asset_id)
                if asset is None or not (asset.transcript or "").strip():
                    continue
                path = asset_file(asset.uri)
                if wav_is_playable(path):
                    duration = audio_duration_seconds(path) or asset.duration_sec
                    if duration and abs(float(asset.duration_sec or 0) - duration) > 0.5:
                        asset.duration_sec = duration
                        await db.commit()
                    continue
                try:
                    await ensure_asset_audio(asset)
                    await db.commit()
                    logger.info("Prepared listening audio for %s", asset.section_label)
                except Exception:
                    logger.exception("Listening audio warmup failed for %s", asset.uri)
    except Exception:
        logger.exception("Listening audio warmup skipped")


_prepare_inflight: set[str] = set()


def _asset_status_row(asset: AudioAsset) -> dict:
    path = asset_file(asset.uri)
    return {
        "id": str(asset.id),
        "filename": Path(asset.uri).name,
        "duration_sec": asset.duration_sec,
        "ready": wav_is_playable(path),
        "section": asset.section_label,
    }


async def listening_audio_status(set_id) -> dict:
    """Readiness snapshot without synthesizing (safe for fast UI polls)."""
    async with SessionLocal() as db:
        assets = list(
            (await db.scalars(select(AudioAsset).where(AudioAsset.content_set_id == set_id))).all()
        )
        ready = [_asset_status_row(asset) for asset in assets]
    ready_count = sum(1 for item in ready if item["ready"])
    key = str(set_id)
    return {
        "assets": ready,
        "ready_count": ready_count,
        "total": len(ready),
        "partial": ready_count < len(ready),
        "preparing": key in _prepare_inflight,
    }


async def prepare_set_audio(set_id, *, max_synthesize: int = 1) -> dict:
    """Synthesize missing section WAVs so the studio can poll/resume.

    At most ``max_synthesize`` missing sections are rendered per call (default 1).
    Already-playable files are only duration-synced. Commits after each section.
    """
    synthesize_left = max(0, max_synthesize)
    async with SessionLocal() as db:
        assets = list(
            (await db.scalars(select(AudioAsset).where(AudioAsset.content_set_id == set_id))).all()
        )
        ready = []
        for asset in assets:
            path = asset_file(asset.uri)
            try:
                if wav_is_playable(path):
                    duration = audio_duration_seconds(path)
                    if duration:
                        asset.duration_sec = duration
                    await db.commit()
                elif synthesize_left > 0:
                    await ensure_asset_audio(asset)
                    await db.commit()
                    synthesize_left -= 1
            except Exception:
                await db.rollback()
                logger.exception("Listening section prepare failed for %s", asset.uri)
                # Re-load so later sections still run against a clean session.
                asset = await db.get(AudioAsset, asset.id) or asset
            ready.append(_asset_status_row(asset))
        ready_count = sum(1 for item in ready if item["ready"])
        return {
            "assets": ready,
            "ready_count": ready_count,
            "total": len(ready),
            "partial": ready_count < len(ready),
            "preparing": str(set_id) in _prepare_inflight,
        }


async def _prepare_set_audio_background(set_id) -> None:
    key = str(set_id)
    try:
        while True:
            before = await listening_audio_status(set_id)
            if before["total"] == 0 or before["ready_count"] >= before["total"]:
                logger.info(
                    "Listening audio ready for set %s (%s/%s)",
                    key,
                    before["ready_count"],
                    before["total"],
                )
                return
            result = await prepare_set_audio(set_id, max_synthesize=1)
            if result["ready_count"] >= result["total"]:
                logger.info(
                    "Listening audio ready for set %s (%s/%s)",
                    key,
                    result["ready_count"],
                    result["total"],
                )
                return
            if result["ready_count"] <= before["ready_count"]:
                logger.error(
                    "Listening audio prepare stalled for set %s at %s/%s",
                    key,
                    result["ready_count"],
                    result["total"],
                )
                return
    except Exception:
        logger.exception("Background listening prepare failed for %s", key)
    finally:
        _prepare_inflight.discard(key)


def start_prepare_set_audio(set_id) -> dict | None:
    """Kick a background synthesizer if the set is incomplete. Returns None (caller should status)."""
    key = str(set_id)
    if key in _prepare_inflight:
        return None
    _prepare_inflight.add(key)
    asyncio.create_task(_prepare_set_audio_background(set_id), name=f"prepare-audio-{key}")
    return None


async def ensure_prepare_set_audio(set_id) -> dict:
    """Return current readiness and ensure background synthesis is running when needed."""
    status = await listening_audio_status(set_id)
    if status["total"] and status["ready_count"] < status["total"]:
        start_prepare_set_audio(set_id)
        status = await listening_audio_status(set_id)
    return status


async def ensure_filename_audio(filename: str) -> Path:
    safe = Path(filename).name
    path = settings.upload_path / "content" / "audio" / safe
    if wav_is_playable(path):
        return path
    async with SessionLocal() as db:
        assets = (await db.scalars(select(AudioAsset))).all()
        match = next((a for a in assets if Path(a.uri).name == safe), None)
        if match is None:
            # Hashed name might not be stored yet; match by stem prefix.
            match = next((a for a in assets if safe.startswith(Path(a.uri).stem[:18])), None)
        if match is None:
            raise FileNotFoundError(safe)
        await ensure_asset_audio(match)
        await db.commit()
        return asset_file(match.uri)
