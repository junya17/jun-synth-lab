"""Tests for WAV audio export."""

import numpy as np
import pytest
from scipy.io.wavfile import read

from audio.wav import export_wav
from engine.oscillator import sine


def test_wav_roundtrip(tmp_path):
    wave = sine()
    path = export_wav(tmp_path / "test.wav", wave)

    rate, data = read(path)

    assert rate == 44100
    assert data.dtype == np.float32
    assert len(data) == 44100

    np.testing.assert_allclose(
        data, wave.astype(np.float32)
    )


def test_custom_sample_rate(tmp_path):
    wave = sine(sample_rate=48000)
    path = export_wav(
        tmp_path / "test.wav",
        wave,
        sample_rate=48000,
    )

    rate, data = read(path)

    assert rate == 48000
    assert len(data) == 48000


def test_overwrite_protection(tmp_path):
    path = tmp_path / "test.wav"
    export_wav(path, sine())

    original = path.read_bytes()

    with pytest.raises(FileExistsError):
        export_wav(path, sine(frequency=880))

    assert path.read_bytes() == original


def test_explicit_overwrite(tmp_path):
    path = tmp_path / "test.wav"

    export_wav(path, sine())
    export_wav(path, np.zeros(100), overwrite=True)

    _, data = read(path)

    assert len(data) == 100
    assert np.all(data == 0)


def test_create_directory(tmp_path):
    path = tmp_path / "audio" / "test.wav"
    assert export_wav(path, sine()).is_file()


def test_invalid_extension(tmp_path):
    with pytest.raises(ValueError):
        export_wav(tmp_path / "test.mp3", sine())


def test_invalid_sample_rate(tmp_path):
    with pytest.raises(ValueError):
        export_wav(
            tmp_path / "test.wav",
            sine(),
            sample_rate=0,
        )


@pytest.mark.parametrize("signal", [
    [],
    [float("nan")],
    [float("inf")],
    [1.5],
    [-1.5],
    [[1, 2], [3, 4]],
    [1 + 2j],
    ["invalid"],
])
def test_invalid_signal(tmp_path, signal):
    path = tmp_path / "test.wav"

    with pytest.raises(ValueError):
        export_wav(path, signal)

    assert not path.exists()
