"""Tests for waveform generation."""

import numpy as np
import pytest

from engine.oscillator import (
    sine,
    sawtooth,
    square,
    triangle,
)

OSCILLATORS = [sine, sawtooth, square, triangle]


@pytest.mark.parametrize("oscillator", OSCILLATORS)
def test_sample_count(oscillator):
    wave = oscillator(duration=1)
    assert len(wave) == 44100


@pytest.mark.parametrize("oscillator", OSCILLATORS)
def test_amplitude(oscillator):
    wave = oscillator(amplitude=0.3)
    assert np.max(np.abs(wave)) <= 0.3 + 1e-10


@pytest.mark.parametrize("oscillator", OSCILLATORS)
def test_silence(oscillator):
    wave = oscillator(amplitude=0)
    assert np.all(wave == 0)


@pytest.mark.parametrize("oscillator", OSCILLATORS)
@pytest.mark.parametrize("params", [
    {"frequency": 0},
    {"frequency": -440},
    {"frequency": 22050},
    {"frequency": 30000},
    {"frequency": float("nan")},
    {"duration": 0},
    {"duration": -1},
    {"amplitude": -0.5},
    {"amplitude": 1.5},
    {"sample_rate": 0},
    {"phase": float("inf")},
])
def test_invalid_parameters(oscillator, params):
    with pytest.raises(ValueError):
        oscillator(**params)


def test_sine_frequency():
    wave = sine(frequency=440, duration=1)
    spectrum = np.abs(np.fft.rfft(wave))
    frequencies = np.fft.rfftfreq(len(wave), 1 / 44100)

    peak = frequencies[np.argmax(spectrum)]

    assert peak == pytest.approx(440)
