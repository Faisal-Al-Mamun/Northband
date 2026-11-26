"""Recover unique listening-script stems without importing the database stack."""

from __future__ import annotations

from pathlib import Path
from typing import Any


def speech_stem_for(asset: Any) -> str:
    """Recover the unique script stem from a seeded URI, not just the section label."""
    name = Path(getattr(asset, "uri", "") or "").stem
    if name and not name.startswith("listening_demo") and not name.startswith("listening_section"):
        return name.rsplit("_", 1)[0] if "_" in name else name
    return f"listening_{getattr(asset, 'section_label', 'section1')}"


def recording_stems_for(asset: Any) -> list[str]:
    stems: list[str] = []
    unique = speech_stem_for(asset)
    stems.append(unique)
    section = f"listening_{getattr(asset, 'section_label', 'section1')}"
    if section not in stems:
        stems.append(section)
    return stems
