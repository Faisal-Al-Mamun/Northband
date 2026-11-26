"""Windows SAPI speech for listening scripts. No settings/DB import."""

from __future__ import annotations

import logging
import os
import subprocess
from pathlib import Path

logger = logging.getLogger("northband.tts")

SAPI_FEMALE_ROLES = {
    "advisor",
    "officer",
    "receptionist",
    "reception",
    "student",
    "mina",
    "sara",
    "mei",
    "nadia",
    "clerk",
    "visitor",
    "nia",
    "helen",
    "nora",
    "lisa",
    "ruth",
    "lena",
    "aisha",
    "pat",
}
SAPI_FEMALE_HINTS = ("zira", "hazel", "susan", "catherine", "sonia", "jenny", "linda", "eva")
SAPI_MALE_HINTS = ("david", "george", "mark", "james", "richard", "guy", "ryan", "ravi")
_sapi_voices: list[str] | None = None


def _role_key(role: str) -> str:
    import re

    return re.sub(r"[^a-z]+", "", role.lower())


def sapi_voice_hint(role: str, accent: str = "en-GB") -> str:
    """Return male/female plus accent so Windows SAPI can pick a distinct speaker."""
    gender = "female" if _role_key(role) in SAPI_FEMALE_ROLES else "male"
    region = "GB" if accent == "en-GB" else "AU" if accent == "en-AU" else "US"
    return f"{gender}-{region}"


def powershell_bin() -> str | None:
    from shutil import which

    return which("pwsh") or which("powershell")


def sapi_available() -> bool:
    return os.name == "nt" and powershell_bin() is not None


def sapi_installed_voices() -> list[str]:
    global _sapi_voices
    if _sapi_voices is not None:
        return _sapi_voices
    exe = powershell_bin()
    if not exe:
        _sapi_voices = []
        return _sapi_voices
    script = (
        "Add-Type -AssemblyName System.Speech; "
        "$s = New-Object System.Speech.Synthesis.SpeechSynthesizer; "
        "$s.GetInstalledVoices() | ForEach-Object { $_.VoiceInfo.Name }"
    )
    try:
        result = subprocess.run(
            [exe, "-NoProfile", "-Command", script],
            check=True,
            capture_output=True,
            text=True,
            timeout=30,
        )
        _sapi_voices = [line.strip() for line in result.stdout.splitlines() if line.strip()]
    except Exception:
        logger.exception("Could not list Windows SAPI voices")
        _sapi_voices = []
    return _sapi_voices


def pick_sapi_voice(role: str, accent: str, used: set[str]) -> str | None:
    installed = sapi_installed_voices()
    if not installed:
        return None
    female = _role_key(role) in SAPI_FEMALE_ROLES
    hints = SAPI_FEMALE_HINTS if female else SAPI_MALE_HINTS
    region = "GB" if accent == "en-GB" else "AU" if accent == "en-AU" else "US"
    ranked: list[tuple[int, str]] = []
    for name in installed:
        lower = name.lower()
        score = 0
        if any(hint in lower for hint in hints):
            score += 4
        if region.lower() in lower or ("english" in lower and region == "US"):
            score += 2
        if name not in used:
            score += 1
        ranked.append((score, name))
    ranked.sort(key=lambda item: (-item[0], item[1]))
    for _score, name in ranked:
        if name not in used:
            return name
    return ranked[0][1] if ranked else None


def sapi_speak_to_wav(text: str, dest: Path, voice: str | None = None) -> None:
    exe = powershell_bin()
    if not exe:
        raise RuntimeError("PowerShell is required for Windows SAPI")
    dest = Path(dest)
    dest.parent.mkdir(parents=True, exist_ok=True)
    script_path = dest.with_suffix(".ps1")
    text_path = dest.with_suffix(".txt")
    text_path.write_text(text, encoding="utf-8")
    dest_lit = str(dest).replace('"', "")
    text_lit = str(text_path).replace('"', "")
    voice_line = f'try {{ $s.SelectVoice("{voice.replace(chr(34), "")}") }} catch {{ }}\n' if voice else ""
    script_path.write_text(
        "Add-Type -AssemblyName System.Speech\n"
        "$s = New-Object System.Speech.Synthesis.SpeechSynthesizer\n"
        "$s.Rate = -1\n"
        f"{voice_line}"
        f'$s.SetOutputToWaveFile("{dest_lit}")\n'
        f'$text = [System.IO.File]::ReadAllText("{text_lit}")\n'
        "$s.Speak($text)\n"
        "$s.Dispose()\n",
        encoding="utf-8",
    )
    try:
        subprocess.run(
            [exe, "-NoProfile", "-ExecutionPolicy", "Bypass", "-File", str(script_path)],
            check=True,
            capture_output=True,
            text=True,
            timeout=180,
        )
    finally:
        script_path.unlink(missing_ok=True)
        text_path.unlink(missing_ok=True)
    if not dest.exists() or dest.stat().st_size < 1000:
        raise RuntimeError("Windows SAPI wrote an empty WAV")
