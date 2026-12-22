"""Tests for frequency spectrum analysis."""

import numpy as np
import pytest

from analysis.fft import analyze_spectrum
from engine.oscillator import sine


@pytest.mark.parametrize("frequency", [
    100, 220, 440, 880, 1000, 5000
])
def test_peak_frequency(frequency):
    wave = sine(frequency=frequency)

    frequencies, amplitudes = analyze_spectrum(wave)

    peak = frequencies[np.argmax(amplitudes)]

    assert peak == pytest.approx(frequency)


@pytest.mark.parametrize("amplitude", [
    0.1, 0.3, 0.5, 1.0
])
def test_peak_amplitude(amplitude):
    wave = sine(amplitude=amplitude)

    _, amplitudes = analyze_spectrum(wave)

    assert np.max(amplitudes) == pytest.approx(amplitude)


def test_silence():
    _, amplitudes = analyze_spectrum(np.zeros(44100))
    assert np.all(amplitudes == 0)


def test_dc_component():
    _, amplitudes = analyze_spectrum(np.full(100, 0.5))
    assert amplitudes[0] == pytest.approx(0.5)


def test_nyquist_component():
    wave = (-1.0) ** np.arange(100)
    frequencies, amplitudes = analyze_spectrum(wave)

    assert frequencies[-1] == pytest.approx(22050)
    assert amplitudes[-1] == pytest.approx(1.0)


def test_odd_sample_count():
    n = 101
    wave = np.sin(2 * np.pi * 10 * np.arange(n) / n)

    _, amplitudes = analyze_spectrum(wave, sample_rate=n)

    assert amplitudes[10] == pytest.approx(1.0)


def test_multiple_frequencies():
    wave = (
        sine(frequency=440, amplitude=0.5)
        + sine(frequency=880, amplitude=0.25)
    )

    frequencies, amplitudes = analyze_spectrum(wave)

    assert amplitudes[440] == pytest.approx(0.5)
    assert amplitudes[880] == pytest.approx(0.25)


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
        analyze_spectrum(signal)


@pytest.mark.parametrize("sample_rate", [
    0, -44100, 44100.5, True
])
def test_invalid_sample_rate(sample_rate):
    with pytest.raises(ValueError):
        analyze_spectrum(np.zeros(100), sample_rate)
