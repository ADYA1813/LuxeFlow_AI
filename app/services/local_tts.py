"""
Maison Analog — offline formant voice booth.

Used when neural Edge voices cannot be reached. Produces a playable WAV
with a glottal source-filter model so the studio still ships audio.
"""

from __future__ import annotations

import math
import re
import struct
import wave
from pathlib import Path

SAMPLE_RATE = 22050

VOWELS = {
    "a": (730, 1090, 2440),
    "e": (530, 1840, 2480),
    "i": (270, 2290, 3010),
    "o": (570, 840, 2410),
    "u": (300, 870, 2240),
    "y": (360, 1900, 2500),
}

VOICE_PRESETS = {
    "en-US-AriaNeural": 186,
    "en-US-JennyNeural": 198,
    "en-US-AnaNeural": 210,
    "en-US-GuyNeural": 112,
    "en-US-DavisNeural": 98,
    "en-US-ChristopherNeural": 118,
    "en-GB-SoniaNeural": 180,
    "en-GB-RyanNeural": 108,
    "en-AU-NatashaNeural": 192,
    "en-AU-WilliamNeural": 104,
}


def _glottal(phase: float) -> float:
    if phase < 0.62:
        x = phase / 0.62
        return math.sin(math.pi * x) ** 2
    return 0.0


class Resonator:
    def __init__(self, freq: float, bandwidth: float, sr: int = SAMPLE_RATE):
        r = math.exp(-math.pi * bandwidth / sr)
        self.a = 2 * r * math.cos(2 * math.pi * freq / sr)
        self.b = -(r * r)
        self.y1 = 0.0
        self.y2 = 0.0

    def process(self, x: float) -> float:
        y = x + self.a * self.y1 + self.b * self.y2
        self.y2 = self.y1
        self.y1 = y
        return y


def _tokens(text: str) -> list[tuple[str, str]]:
    pieces: list[tuple[str, str]] = []
    for raw in re.findall(r"[A-Za-z']+|[.,!?;:]+|\s+", text):
        if raw.isspace():
            pieces.append(("pause", " "))
        elif re.match(r"[.,!?;:]+", raw):
            pieces.append(("pause", raw))
        else:
            pieces.append(("word", raw.lower()))
    return pieces


def _word_phones(word: str) -> list[tuple[str, float]]:
    phones: list[tuple[str, float]] = []
    i = 0
    while i < len(word):
        ch = word[i]
        nxt = word[i + 1] if i + 1 < len(word) else ""
        if ch in "aeiou":
            dur = 0.11 if nxt in "aeiou" else 0.13
            phones.append((ch, dur))
        elif ch == "y":
            phones.append(("y", 0.1))
        elif ch in "szfhc":
            phones.append(("s", 0.07))
        elif ch in "tdkpbg":
            phones.append(("t", 0.05))
        elif ch in "mn":
            phones.append(("n", 0.08))
        elif ch in "lrw":
            phones.append(("l", 0.08))
        elif ch == "'":
            pass
        else:
            phones.append(("t", 0.04))
        i += 1
    if phones and phones[-1][0] in VOWELS:
        last, dur = phones[-1]
        phones[-1] = (last, dur + 0.04)
    return phones or [("a", 0.08)]


def synthesize_wav(
    text: str,
    out_path: str | Path,
    voice_id: str = "en-US-AriaNeural",
    rate: str = "+0%",
    pitch: str = "+0Hz",
) -> Path:
    path = Path(out_path)
    path.parent.mkdir(parents=True, exist_ok=True)

    f0 = float(VOICE_PRESETS.get(voice_id, 170))
    try:
        if pitch.endswith("Hz"):
            f0 += float(pitch.replace("Hz", "").replace("+", "") or 0)
    except ValueError:
        pass
    tempo = 1.0
    try:
        if rate.endswith("%"):
            tempo = max(0.7, min(1.35, 1.0 + float(rate.replace("%", "").replace("+", "") or 0) / 100.0))
    except ValueError:
        pass

    samples: list[float] = []
    phase = 0.0

    def emit(kind: str, duration: float, vowel: str = "a") -> None:
        nonlocal phase
        n = max(1, int(duration / tempo * SAMPLE_RATE))
        if kind == "pause":
            samples.extend([0.0] * n)
            return
        formants = VOWELS.get(vowel, VOWELS["a"])
        r1, r2, r3 = (Resonator(f, 90 if i == 0 else 120) for i, f in enumerate(formants))
        for i in range(n):
            env = min(1.0, i / 80.0, (n - i) / 120.0)
            if kind in {"s"}:
                noise = ((i * 1103515245 + 12345) & 0x7FFFFFFF) / 0x7FFFFFFF - 0.5
                val = 0.12 * noise * env
            elif kind == "t":
                burst = 1.0 if i < 40 else 0.0
                noise = ((i * 214013 + 2531011) & 0x7FFFFFFF) / 0x7FFFFFFF - 0.5
                val = 0.22 * burst * noise
            else:
                phase = (phase + f0 / SAMPLE_RATE) % 1.0
                src = _glottal(phase) * 0.35
                val = (r1.process(src) * 0.012 + r2.process(src) * 0.008 + r3.process(src) * 0.004) * env
                if kind == "n":
                    val *= 0.55
                if kind == "l":
                    val *= 0.8
            samples.append(max(-1.0, min(1.0, val)))

    emit("pause", 0.12)
    for kind, raw in _tokens(text)[:4000]:
        if kind == "pause":
            emit("pause", 0.22 if raw.strip() else 0.06)
            continue
        for phone, dur in _word_phones(raw):
            if phone in VOWELS:
                emit("v", dur, phone)
            else:
                emit(phone, dur, "a")
        emit("pause", 0.05)
    emit("pause", 0.18)

    peak = max((abs(x) for x in samples), default=1.0) or 1.0
    gain = 0.86 / peak
    with wave.open(str(path), "wb") as wav:
        wav.setnchannels(1)
        wav.setsampwidth(2)
        wav.setframerate(SAMPLE_RATE)
        frames = b"".join(struct.pack("<h", int(x * gain * 32767)) for x in samples)
        wav.writeframes(frames)
    return path
