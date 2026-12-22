"""Tests for digital low-pass filtering."""

import numpy as np
import pytest

from engine.filter import lowpass
from engine.oscillator import sine


def rms(signal):
    return np.sqrt(np.mean(signal ** 2))


def measure_gain(frequency, cutoff=1000, order=2):
    wave = sine(frequency=frequency, duration=2)

    filtered = lowpass(
        wave,
        cutoff=cutoff,
        order=order,
    )

    # Ignore the initial filter transient.
    return rms(filtered[44100:]) / rms(wave[44100:])


def test_low_frequency_passes():
    assert measure_gain(100) > 0.99


def test_high_frequency_attenuated():
    assert measure_gain(5000) < 0.05


def test_cutoff_minus_3db():
    gain = measure_gain(1000)
    db = 20 * np.log10(gain)

    assert db == pytest.approx(-3.0103, abs=0.05)


def test_higher_order_attenuation():
    assert measure_gain(3000, order=4) < measure_gain(
        3000, order=2
    )


def test_output_length():
    wave = sine()
    assert len(lowpass(wave)) == len(wave)


def test_silence():
    assert np.all(lowpass(np.zeros(1000)) == 0)


@pytest.mark.parametrize("order", [1, 2, 4, 8])
def test_valid_order(order):
    assert np.all(np.isfinite(lowpass(sine(), order=order)))


@pytest.mark.parametrize("params", [
    {"cutoff": 0},
    {"cutoff": -100},
    {"cutoff": 22050},
    {"cutoff": float("nan")},
    {"cutoff": float("inf")},
    {"order": 0},
    {"order": 9},
    {"order": 2.5},
    {"order": True},
    {"sample_rate": 0},
])
def test_invalid_parameters(params):
    with pytest.raises(ValueError):
        lowpass(sine(), **params)


@pytest.mark.parametrize("signal", [
    [],
    [float("nan")],
    [float("inf")],
    [[1, 2], [3, 4]],
    [1 + 2j],
    ["invalid"],
])
def test_invalid_signal(signal):
    with pytest.raises(ValueError):
        lowpass(signal)
