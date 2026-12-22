"""Digital audio filtering engine."""

from numbers import Integral

import numpy as np
from scipy.signal import butter, sosfilt

from engine.validation import (
    validate_real,
    validate_sample_rate,
    MAX_SAMPLES,
)


def lowpass(
    signal: np.ndarray,
    cutoff: float = 1000.0,
    sample_rate: int = 44100,
    order: int = 2,
) -> np.ndarray:
    """Apply a Butterworth low-pass filter."""

    validate_sample_rate(sample_rate)
    validate_real("cutoff", cutoff)

    if not 0 < cutoff < sample_rate / 2:
        raise ValueError("Invalid cutoff frequency")

    if (
        isinstance(order, bool)
        or not isinstance(order, Integral)
        or not 1 <= order <= 8
    ):
        raise ValueError("Filter order must be between 1 and 8")

    signal = np.asarray(signal)

    if signal.ndim != 1:
        raise ValueError("Signal must be one-dimensional")

    if not 1 <= signal.size <= MAX_SAMPLES:
        raise ValueError("Invalid signal length")

    if signal.dtype.kind not in "fiu":
        raise ValueError("Signal must contain real numbers")

    if not np.all(np.isfinite(signal)):
        raise ValueError("Signal must contain finite values")

    sos = butter(
        order,
        cutoff,
        btype="lowpass",
        fs=sample_rate,
        output="sos",
    )

    return sosfilt(sos, signal)
