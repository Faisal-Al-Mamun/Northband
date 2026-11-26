"""Render listening scripts to $UPLOAD_DIR/content/recordings/{stem}.wav.

Host-safe: no database or pydantic settings. Uses Windows SAPI when Pocket/say
are unavailable.

  python -m app.services.render_listening --stems listening_desk_s1 listening_museum_s1
  python -m app.services.render_listening --limit 4
"""

from __future__ import annotations

import argparse
from pathlib import Path

from app.content.listening_bank import all_listening_scripts
from app.services.sapi_tts import pick_sapi_voice, sapi_available, sapi_speak_to_wav
from app.services.tts_script import concat_pcm, parse_script, read_wav_pcm, wav_duration_seconds, write_wav


def recordings_dir(root: Path | None = None) -> Path:
    base = root or Path(__file__).resolve().parents[2] / "uploads"
    dest = base / "content" / "recordings"
    dest.mkdir(parents=True, exist_ok=True)
    return dest


def render_script(transcript: str, dest: Path, accent: str = "en-GB") -> float:
    if dest.exists() and dest.stat().st_size > 4000 and wav_duration_seconds(dest) >= 3:
        return wav_duration_seconds(dest)
    if not sapi_available():
        raise RuntimeError("No speech engine on this host (need Windows SAPI, Pocket TTS, or macOS say)")
    turns = parse_script(transcript)
    if not turns:
        raise ValueError("Empty listening script")
    chunks: list[tuple[bytes, int]] = []
    used: set[str] = set()
    tmp_dir = dest.with_suffix(".turns")
    tmp_dir.mkdir(parents=True, exist_ok=True)
    try:
        for index, (role, text) in enumerate(turns):
            part = tmp_dir / f"{index:02d}.wav"
            voice = pick_sapi_voice(role, accent, used)
            if voice:
                used.add(voice)
            sapi_speak_to_wav(text, part, voice)
            chunks.append(read_wav_pcm(part))
        pcm, rate = concat_pcm(chunks, pause_sec=0.5)
        write_wav(dest, pcm, rate)
    finally:
        for part in tmp_dir.glob("*.wav"):
            part.unlink(missing_ok=True)
        tmp_dir.rmdir()
    return wav_duration_seconds(dest)


def render_stems(stems: list[str] | None = None, limit: int | None = None, root: Path | None = None) -> list[dict]:
    dest_dir = recordings_dir(root)
    rows = all_listening_scripts()
    if stems:
        wanted = set(stems)
        rows = [row for row in rows if row["stem"] in wanted]
    if limit:
        rows = rows[:limit]
    done = []
    for row in rows:
        dest = dest_dir / f"{row['stem']}.wav"
        duration = render_script(row["transcript"], dest, row["accent"])
        done.append({"stem": row["stem"], "path": str(dest), "duration_sec": round(duration, 1)})
        print(f"{row['stem']}: {duration:.1f}s -> {dest}")
    return done


def main() -> None:
    parser = argparse.ArgumentParser(description="Render IELTS listening scripts to WAV")
    parser.add_argument("--stems", nargs="*", default=None)
    parser.add_argument("--limit", type=int, default=None)
    parser.add_argument("--root", default=None, help="Upload root (default apps/api/uploads)")
    args = parser.parse_args()
    render_stems(args.stems, args.limit, Path(args.root) if args.root else None)


if __name__ == "__main__":
    main()
