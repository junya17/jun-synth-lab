"""Generate reproducible DSP research figures."""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import numpy as np

from engine.oscillator import (
    sine,
    sawtooth,
    square,
    triangle,
)
from engine.supersaw import supersaw
from engine.filter import lowpass
from analysis.fft import analyze_spectrum


SAMPLE_RATE = 44100
OUTPUT = Path("docs/images")


def main():
    OUTPUT.mkdir(parents=True, exist_ok=True)

    signals = {
        "Sine": sine(),
        "Sawtooth": sawtooth(),
        "Square": square(),
        "Triangle": triangle(),
        "Supersaw": supersaw(
            duration=1,
            voices=7,
            detune=20,
        ),
        "Filtered Supersaw": lowpass(
            supersaw(duration=1),
            cutoff=1000,
        ),
    }

    fig, axes = plt.subplots(
        6, 2,
        figsize=(14, 16),
        constrained_layout=True,
    )

    fig.suptitle(
        "JUN Synth Lab - Digital Signal Analysis",
        fontsize=20,
    )

    for row, (name, signal) in enumerate(signals.items()):
        count = 500

        time_ms = (
            np.arange(count) / SAMPLE_RATE * 1000
        )

        ax = axes[row, 0]

        ax.plot(time_ms, signal[:count])
        ax.set_title(f"{name} - Waveform")
        ax.set_xlabel("Time (ms)")
        ax.set_ylabel("Amplitude")
        ax.set_ylim(-0.6, 0.6)
        ax.grid(alpha=0.2)

        frequencies, amplitudes = analyze_spectrum(
            signal, SAMPLE_RATE
        )

        ax = axes[row, 1]

        ax.plot(frequencies, amplitudes)
        ax.set_title(f"{name} - FFT Spectrum")
        ax.set_xlim(0, 10000)
        ax.set_ylim(0, 0.7)
        ax.set_xlabel("Frequency (Hz)")
        ax.set_ylabel("Amplitude")
        ax.grid(alpha=0.2)

    path = OUTPUT / "signal_analysis.png"

    fig.savefig(path, dpi=160)
    plt.close(fig)

    print(f"Generated: {path}")


if __name__ == "__main__":
    main()
