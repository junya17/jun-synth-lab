"""WAV audio export engine."""

from pathlib import Path

import numpy as np
from scipy.io.wavfile import write

from engine.validation import (
    validate_sample_rate,
    MAX_SAMPLES,
)


def export_wav(
    path: str | Path,
    signal: np.ndarray,
    sample_rate: int = 44100,
    *,
    overwrite: bool = False,
) -> Path:
    """Export a mono signal as a float32 WAV file."""

    validate_sample_rate(sample_rate)

    signal = np.asarray(signal)

    if signal.ndim != 1:
        raise ValueError("Signal must be mono")

    if not 1 <= signal.size <= MAX_SAMPLES:
        raise ValueError("Invalid signal length")

    if signal.dtype.kind not in "fiu":
        raise ValueError("Signal must contain real numbers")

    if not np.all(np.isfinite(signal)):
        raise ValueError("Signal must contain finite values")

    if np.any(signal < -1) or np.any(signal > 1):
        raise ValueError("Signal amplitude exceeds [-1, 1]")

    path = Path(path)

    if path.suffix.lower() != ".wav":
        raise ValueError("Output must be a WAV file")

    path.parent.mkdir(parents=True, exist_ok=True)

    mode = "wb" if overwrite else "xb"

    with path.open(mode) as file:
        write(
            file,
            sample_rate,
            signal.astype(np.float32),
        )

    return path
