"""Tests for supersaw synthesis."""

import numpy as np
import pytest

from engine.supersaw import supersaw
from engine.oscillator import sawtooth


@pytest.mark.parametrize("voices", [1, 3, 7, 16, 32])
def test_voice_count(voices):
    wave = supersaw(voices=voices, duration=0.1)
    assert len(wave) == 4410
    assert np.all(np.isfinite(wave))


def test_single_voice():
    wave = supersaw(voices=1, duration=1, detune=20)
    expected = sawtooth(duration=1)
    np.testing.assert_allclose(wave, expected)


def test_zero_detune():
    wave = supersaw(voices=7, detune=0, duration=1)
    expected = sawtooth(duration=1)
    np.testing.assert_allclose(wave, expected)


def test_amplitude():
    wave = supersaw(amplitude=0.3)
    assert np.max(np.abs(wave)) <= 0.3 + 1e-10


def test_silence():
    assert np.all(supersaw(amplitude=0) == 0)


@pytest.mark.parametrize("params", [
    {"voices": 0},
    {"voices": -1},
    {"voices": 33},
    {"voices": 2.5},
    {"voices": True},
    {"detune": -1},
    {"detune": 101},
    {"detune": float("nan")},
    {"detune": float("inf")},
    {"frequency": 22000, "detune": 100},
    {"duration": 0},
    {"amplitude": 2},
])
def test_invalid_parameters(params):
    with pytest.raises(ValueError):
        supersaw(**params)
