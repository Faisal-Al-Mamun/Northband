"""Split IELTS listening scripts into speaker turns. No settings/DB import."""

from __future__ import annotations

import hashlib
import re
import wave
from pathlib import Path

TURN_RE = re.compile(r"^([A-Za-z][A-Za-z0-9' _/-]{0,40}):\s*(.*)$")


def parse_script(script: str) -> list[tuple[str, str]]:
    """Split an IELTS-style script into (role, text) turns."""
    turns: list[tuple[str, str]] = []
    role = "Narrator"
    buf: list[str] = []

    def flush() -> None:
        text = " ".join(part.strip() for part in buf if part.strip())
        if text:
            turns.append((role, text))
        buf.clear()

    for raw in (script or "").splitlines():
        line = raw.strip()
        if not line:
            continue
        match = TURN_RE.match(line)
        if match:
            flush()
            role = match.group(1).strip()
            rest = match.group(2).strip()
            if rest:
                buf.append(rest)
        else:
            buf.append(line)
    flush()
    if not turns and (script or "").strip():
        turns.append(("Narrator", " ".join((script or "").split())))
    return turns


def script_fingerprint(script: str, accent: str) -> str:
    payload = f"{accent}\n{script.strip()}".encode("utf-8")
    return hashlib.sha1(payload).hexdigest()[:12]


def read_wav_pcm(path: Path) -> tuple[bytes, int]:
    with wave.open(str(path), "rb") as handle:
        rate = handle.getframerate()
        width = handle.getsampwidth()
        channels = handle.getnchannels()
        frames = handle.readframes(handle.getnframes())
    if width != 2:
        raise ValueError(f"Unsupported sample width {width}")
    if channels == 2:
        left = bytearray()
        for i in range(0, len(frames), 4):
            left += frames[i : i + 2]
        frames = bytes(left)
    return frames, rate


def write_wav(path: Path, pcm: bytes, sample_rate: int) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with wave.open(str(path), "wb") as handle:
        handle.setnchannels(1)
        handle.setsampwidth(2)
        handle.setframerate(sample_rate)
        handle.writeframes(pcm)


def concat_pcm(chunks: list[tuple[bytes, int]], pause_sec: float = 0.45) -> tuple[bytes, int]:
    if not chunks:
        return b"", 22050
    rate = chunks[0][1]
    pause = b"\x00\x00" * max(0, int(rate * pause_sec))
    out = bytearray()
    for index, (pcm, chunk_rate) in enumerate(chunks):
        if chunk_rate != rate:
            raise ValueError("Mixed sample rates in listening render")
        if index:
            out += pause
        out += pcm
    return bytes(out), rate


def wav_duration_seconds(path: Path) -> float:
    if not path.exists():
        return 0.0
    with wave.open(str(path), "rb") as handle:
        frames = handle.getnframes()
        rate = handle.getframerate()
    return frames / float(rate) if rate else 0.0
