"""Common validation utilities for DSP engines."""

import math
from numbers import Real, Integral

MAX_SAMPLES = 10_000_000
MAX_SAMPLE_RATE = 192_000


def validate_real(name, value):
    """Validate a finite real number."""
    if isinstance(value, bool) or not isinstance(value, Real):
        raise ValueError(f"{name} must be a real number")

    if not math.isfinite(value):
        raise ValueError(f"{name} must be finite")


def validate_sample_rate(sample_rate):
    """Validate the sampling frequency."""
    if (
        isinstance(sample_rate, bool)
        or not isinstance(sample_rate, Integral)
        or not 1 <= sample_rate <= MAX_SAMPLE_RATE
    ):
        raise ValueError("Invalid sample rate")


def validate_waveform(
    frequency,
    duration,
    amplitude,
    phase,
    sample_rate,
):
    """Validate waveform generation parameters."""

    validate_sample_rate(sample_rate)

    for name, value in (
        ("frequency", frequency),
        ("duration", duration),
        ("amplitude", amplitude),
        ("phase", phase),
    ):
        validate_real(name, value)

    if not 0 < frequency < sample_rate / 2:
        raise ValueError("Frequency must be below Nyquist")

    if not 0 <= amplitude <= 1:
        raise ValueError("Amplitude must be between 0 and 1")

    if not 1 / sample_rate <= duration <= MAX_SAMPLES / sample_rate:
        raise ValueError("Invalid duration or sample count")

    samples = int(sample_rate * duration)

    if not 1 <= samples <= MAX_SAMPLES:
        raise ValueError("Invalid sample count")

    return samples
