"""One-shot editorial pass: diversify formulaic reading closings."""

from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] if "__file__" in globals() else Path.cwd()
CANDIDATES = [
    ROOT / "apps" / "api" / "app" / "content" / "reading_bank.py",
    Path("/app/app/content/reading_bank.py"),
    Path("app/content/reading_bank.py"),
]
PATH = next((p for p in CANDIDATES if p.exists()), CANDIDATES[0])


def main() -> None:
    text = PATH.read_text(encoding="utf-8")
    before_cam = len(re.findall(r"camera crew", text, flags=re.I))
    before_pack = len(re.findall(r"packing list", text, flags=re.I))

    weather_alts = [
        "The operational log for those dates looked routine; the missing procedural step did not.",
        "Weather records for the period were unremarkable, yet the omitted control step was not.",
        "Incident files from that window show ordinary conditions and an extraordinary gap in procedure.",
        "The meteorological file was ordinary. The missing named responsibility was not.",
        "Conditions on those dates were unexceptional; the accountability gap was decisive.",
        "Nothing unusual appears in the weather archive. What is missing is the named check that should have been logged.",
    ]
    pack_pat = re.compile(
        r"The weather file for those dates was ordinary\.\s*The packing list was not\."
    )
    weather_idx = 0

    def weather_repl(_: re.Match[str]) -> str:
        nonlocal weather_idx
        out = weather_alts[weather_idx % len(weather_alts)]
        weather_idx += 1
        return out

    text, n_weather = pack_pat.subn(weather_repl, text)

    cam_alts = [
        "when publicity took priority over {0}, and {1} was treated as a backdrop.",
        "when documentation for display outranked {0}, leaving {1} unmanaged.",
        "when a publicity visit, not {0}, dominated {1}.",
        "when attention shifted to optics instead of {0}, and {1} went unchecked.",
        "when a filmed visit displaced {0} from {1}.",
    ]
    cam_pat = re.compile(r"when a camera crew, not ([^,]+), packed ([^.]+)\.")
    cam_idx = 0

    def cam_repl(match: re.Match[str]) -> str:
        nonlocal cam_idx
        tmpl = cam_alts[cam_idx % len(cam_alts)]
        cam_idx += 1
        return tmpl.format(match.group(1), match.group(2))

    text, n_cam = cam_pat.subn(cam_repl, text)

    PATH.write_text(text, encoding="utf-8")
    after_cam = len(re.findall(r"camera crew", text, flags=re.I))
    after_pack = len(re.findall(r"packing list", text, flags=re.I))
    compile(text, str(PATH), "exec")
    print(f"weather/packing replacements={n_weather}")
    print(f"camera-clause replacements={n_cam}")
    print(f"camera crew {before_cam}->{after_cam}")
    print(f"packing list {before_pack}->{after_pack}")
    print("syntax OK")


if __name__ == "__main__":
    main()
