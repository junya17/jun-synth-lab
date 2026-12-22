"""Digital waveform generation engine."""

import numpy as np
from engine.validation import validate_waveform


def sine(
    frequency: float = 440.0,
    duration: float = 1.0,
    amplitude: float = 0.5,
    phase: float = 0.0,
    sample_rate: int = 44100,
) -> np.ndarray:
    """Generate a sinusoidal waveform.

    Phase is expressed in radians.
    """
    samples = validate_waveform(
        frequency,
        duration,
        amplitude,
        phase,
        sample_rate,
    )

    t = np.arange(samples) / sample_rate

    return amplitude * np.sin(
        2 * np.pi * frequency * t + phase
    )


def sawtooth(
    frequency: float = 440.0,
    duration: float = 1.0,
    amplitude: float = 0.5,
    phase: float = 0.0,
    sample_rate: int = 44100,
) -> np.ndarray:
    """Generate a sawtooth waveform."""
    samples = validate_waveform(
        frequency,
        duration,
        amplitude,
        phase,
        sample_rate,
    )

    t = np.arange(samples) / sample_rate
    p = (frequency * t + phase / (2 * np.pi)) % 1.0
    return amplitude * (2 * p - 1)


def square(
    frequency: float = 440.0,
    duration: float = 1.0,
    amplitude: float = 0.5,
    phase: float = 0.0,
    sample_rate: int = 44100,
) -> np.ndarray:
    """Generate a square waveform."""
    samples = validate_waveform(
        frequency,
        duration,
        amplitude,
        phase,
        sample_rate,
    )

    t = np.arange(samples) / sample_rate
    p = (frequency * t + phase / (2 * np.pi)) % 1.0
    return amplitude * np.where(p < 0.5, 1.0, -1.0)


def triangle(
    frequency: float = 440.0,
    duration: float = 1.0,
    amplitude: float = 0.5,
    phase: float = 0.0,
    sample_rate: int = 44100,
) -> np.ndarray:
    """Generate a triangle waveform."""
    samples = validate_waveform(
        frequency,
        duration,
        amplitude,
        phase,
        sample_rate,
    )

    t = np.arange(samples) / sample_rate
    p = (frequency * t + phase / (2 * np.pi)) % 1.0
    return amplitude * (1 - 4 * np.abs(p - 0.5))
