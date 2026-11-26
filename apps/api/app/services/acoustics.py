"""WAV energy, pitch, voicing and band stats. Still not a trained phoneme ASR."""

from __future__ import annotations

import array
import math
import wave
from pathlib import Path


def _empty_features(duration: float) -> dict[str, float]:
    return {
        "duration_seconds": round(duration, 2),
        "silence_ratio": 0.0,
        "rms": 0.0,
        "pause_count": 0,
        "long_pause_count": 0,
        "energy_cv": 0.0,
        "f0_hz": 0.0,
        "zcr": 0.0,
        "voiced_ratio": 0.0,
        "band_low": 0.0,
        "band_mid": 0.0,
        "band_high": 0.0,
    }


def _zero_crossing_rate(samples: array.array) -> float:
    if len(samples) < 2:
        return 0.0
    crossings = 0
    prev = samples[0]
    for sample in samples[1:]:
        if (prev >= 0 > sample) or (prev < 0 <= sample):
            crossings += 1
        prev = sample
    return crossings / (len(samples) - 1)


def _band_energy(samples: array.array) -> tuple[float, float, float]:
    """One-pole splits: low ~<400 Hz, mid residual, high faster residual."""
    if not samples:
        return 0.0, 0.0, 0.0
    low = 0.0
    mid = 0.0
    low_sq = 0.0
    mid_sq = 0.0
    high_sq = 0.0
    alpha_low = 0.08
    alpha_mid = 0.28
    for sample in samples:
        x = sample / 32768.0
        low += alpha_low * (x - low)
        mid += alpha_mid * ((x - low) - mid)
        high = x - low - mid
        low_sq += low * low
        mid_sq += mid * mid
        high_sq += high * high
    n = float(len(samples))
    return (
        math.sqrt(low_sq / n),
        math.sqrt(mid_sq / n),
        math.sqrt(high_sq / n),
    )


def _f0_hz(samples: array.array, rate: int, threshold: float) -> tuple[float, float]:
    frame = max(64, int(rate * 0.04))
    hop = max(1, int(rate * 0.02))
    min_lag = max(2, int(rate / 400))
    max_lag = max(min_lag + 1, int(rate / 70))
    pitches: list[float] = []
    voiced = 0
    frames = 0
    for start in range(0, len(samples) - frame, hop):
        chunk = samples[start : start + frame]
        frames += 1
        if max(abs(item) for item in chunk) < threshold:
            continue
        best_lag = 0
        best_corr = 0.0
        energy = sum(item * item for item in chunk) or 1.0
        for lag in range(min_lag, min(max_lag, frame - 1)):
            corr = 0.0
            for i in range(frame - lag):
                corr += chunk[i] * chunk[i + lag]
            if corr > best_corr:
                best_corr = corr
                best_lag = lag
        if best_lag and best_corr / energy > 0.25:
            voiced += 1
            pitches.append(rate / float(best_lag))
    f0 = sum(pitches) / len(pitches) if pitches else 0.0
    voiced_ratio = voiced / frames if frames else 0.0
    return f0, voiced_ratio


def acoustic_features(path: str | Path | None) -> dict[str, float] | None:
    if not path:
        return None
    audio_path = Path(path)
    if not audio_path.exists():
        return None
    try:
        with wave.open(str(audio_path), "rb") as handle:
            frames = handle.getnframes()
            rate = handle.getframerate()
            width = handle.getsampwidth()
            channels = max(1, handle.getnchannels())
            raw = handle.readframes(frames)
        if not rate or not frames or width != 2:
            duration = frames / float(rate) if rate else 0.0
            return _empty_features(duration)
        samples = array.array("h")
        samples.frombytes(raw)
        if channels > 1:
            samples = array.array("h", samples[::channels])
        if not samples:
            return None
        peak = max(abs(item) for item in samples) or 1
        rms = math.sqrt(sum((item / 32768.0) ** 2 for item in samples) / len(samples))
        threshold = 0.02 * peak
        silent = sum(1 for item in samples if abs(item) < threshold)
        min_pause = max(1, int(rate * 0.2))
        long_pause = max(1, int(rate * 0.5))
        pause_count = 0
        long_pause_count = 0
        run = 0
        for sample in samples:
            if abs(sample) < threshold:
                run += 1
            else:
                if run >= min_pause:
                    pause_count += 1
                if run >= long_pause:
                    long_pause_count += 1
                run = 0
        if run >= min_pause:
            pause_count += 1
        if run >= long_pause:
            long_pause_count += 1
        hop = max(1, int(rate * 0.02))
        frame = max(hop, int(rate * 0.04))
        energies: list[float] = []
        for start in range(0, len(samples) - frame, hop):
            chunk = samples[start : start + frame]
            energies.append(math.sqrt(sum((item / 32768.0) ** 2 for item in chunk) / len(chunk)))
        if len(energies) > 1:
            mean_e = sum(energies) / len(energies)
            var_e = sum((item - mean_e) ** 2 for item in energies) / len(energies)
            energy_cv = math.sqrt(var_e) / mean_e if mean_e > 1e-8 else 0.0
        else:
            energy_cv = 0.0
        duration = len(samples) / float(rate)
        zcr = _zero_crossing_rate(samples)
        band_low, band_mid, band_high = _band_energy(samples)
        f0_hz, voiced_ratio = _f0_hz(samples, rate, threshold)
        return {
            "duration_seconds": round(duration, 2),
            "silence_ratio": round(silent / len(samples), 3),
            "rms": round(rms, 4),
            "pause_count": pause_count,
            "long_pause_count": long_pause_count,
            "energy_cv": round(energy_cv, 3),
            "f0_hz": round(f0_hz, 1),
            "zcr": round(zcr, 4),
            "voiced_ratio": round(voiced_ratio, 3),
            "band_low": round(band_low, 4),
            "band_mid": round(band_mid, 4),
            "band_high": round(band_high, 4),
        }
    except Exception:
        return None
