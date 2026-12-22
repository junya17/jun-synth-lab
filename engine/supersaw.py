"""Multi-oscillator supersaw synthesis."""

from numbers import Integral

import numpy as np

from engine.oscillator import sawtooth
from engine.validation import (
    validate_real,
    validate_waveform,
)


def supersaw(
    frequency: float = 440.0,
    duration: float = 3.0,
    amplitude: float = 0.5,
    voices: int = 7,
    detune: float = 20.0,
    sample_rate: int = 44100,
) -> np.ndarray:
    """Generate a supersaw using detuned oscillators."""

    samples = validate_waveform(
        frequency,
        duration,
        amplitude,
        0.0,
        sample_rate,
    )

    if (
        isinstance(voices, bool)
        or not isinstance(voices, Integral)
        or not 1 <= voices <= 32
    ):
        raise ValueError("Voices must be between 1 and 32")

    validate_real("detune", detune)

    if not 0 <= detune <= 100:
        raise ValueError("Detune must be between 0 and 100 cents")

    if voices == 1:
        offsets = np.array([0.0])
    else:
        offsets = np.linspace(-detune, detune, voices)

    frequencies = frequency * np.exp2(offsets / 1200)

    if np.any(frequencies >= sample_rate / 2):
        raise ValueError("Detuned frequency exceeds Nyquist limit")

    signal = np.zeros(samples)

    for voice_frequency in frequencies:
        signal += sawtooth(
            frequency=voice_frequency,
            duration=duration,
            amplitude=1.0,
            sample_rate=sample_rate,
        )

    return amplitude * signal / voices
