"""Frequency spectrum analysis engine."""

import numpy as np

from engine.validation import (
    validate_sample_rate,
    MAX_SAMPLES,
)


def analyze_spectrum(
    signal: np.ndarray,
    sample_rate: int = 44100,
) -> tuple[np.ndarray, np.ndarray]:
    """Calculate a one-sided amplitude spectrum."""

    validate_sample_rate(sample_rate)

    signal = np.asarray(signal)

    if signal.ndim != 1:
        raise ValueError("Signal must be one-dimensional")

    if not 1 <= signal.size <= MAX_SAMPLES:
        raise ValueError("Invalid signal length")

    if signal.dtype.kind not in "fiu":
        raise ValueError("Signal must contain real numbers")

    if not np.all(np.isfinite(signal)):
        raise ValueError("Signal must contain finite values")

    n = len(signal)

    frequencies = np.fft.rfftfreq(
        n, d=1 / sample_rate
    )

    spectrum = np.fft.rfft(signal)

    amplitudes = np.abs(spectrum) / n

    if n % 2 == 0:
        amplitudes[1:-1] *= 2
    else:
        amplitudes[1:] *= 2

    return frequencies, amplitudes
