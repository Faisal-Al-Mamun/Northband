import array
import math
import wave
from pathlib import Path

from app.services.acoustics import acoustic_features


def test_acoustic_features_read_silence_and_tone(tmp_path: Path) -> None:
    path = tmp_path / "tone.wav"
    rate = 8000
    samples = array.array("h")
    for i in range(rate):
        if i < 4000:
            samples.append(0)
        else:
            samples.append(int(12000 * math.sin(2 * math.pi * 220 * i / rate)))
    with wave.open(str(path), "wb") as handle:
        handle.setnchannels(1)
        handle.setsampwidth(2)
        handle.setframerate(rate)
        handle.writeframes(samples.tobytes())
    features = acoustic_features(path)
    assert features is not None
    assert features["duration_seconds"] == 1.0
    assert features["silence_ratio"] > 0.15
    assert features["rms"] > 0
    assert features["pause_count"] >= 1
    assert features["long_pause_count"] >= 1
    assert features["energy_cv"] >= 0
    assert features["f0_hz"] > 100
    assert features["zcr"] > 0
    assert features["voiced_ratio"] > 0
    assert features["band_mid"] >= 0
