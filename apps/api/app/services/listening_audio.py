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


async def prepare_set_audio(set_id) -> dict:
    async with SessionLocal() as db:
        assets = (
            await db.scalars(select(AudioAsset).where(AudioAsset.content_set_id == set_id))
        ).all()
        ready = []
        for asset in assets:
            path = asset_file(asset.uri)
            if not wav_is_playable(path):
                await ensure_asset_audio(asset)
            else:
                duration = audio_duration_seconds(path)
                if duration:
                    asset.duration_sec = duration
            ready.append(
                {
                    "id": str(asset.id),
                    "filename": Path(asset.uri).name,
                    "duration_sec": asset.duration_sec,
                    "ready": wav_is_playable(asset_file(asset.uri)),
                }
            )
        await db.commit()
        return {"assets": ready}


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
