# JUN Synth Lab

An experimental software synthesizer and digital signal
processing (DSP) laboratory built with Python.

JUN Synth Lab explores the mathematical foundations of
sound synthesis, harmonic analysis, digital filtering,
and audio signal processing.

**Explore sound from oscillator to spectrum**: generate waveforms, combine detuned voices, apply digital filtering, and export audio for offline experiments.

Start with the [Quick Start](#quick-start) to create a filtered supersaw WAV, or reproduce the [research figures](#reproduce-research-figures) to explore the signal visually. This release focuses on offline mono synthesis, not a real-time instrument or DAW plugin.

## Signal Analysis

![Digital Signal Analysis](docs/images/signal_analysis.png)

## Features

- Sine, sawtooth, square, and triangle oscillators
- Multi-voice supersaw synthesis
- Configurable oscillator detuning
- FFT-based amplitude spectrum analysis
- Butterworth low-pass filtering
- Float32 WAV audio export
- Input validation and overwrite protection
- Reproducible scientific visualizations
- 144 automated tests

## Installation

Requires Python 3.11 or later.

```sh
git clone https://github.com/junya17/jun-synth-lab.git
cd jun-synth-lab
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

## Quick Start

```python
from engine.supersaw import supersaw
from engine.filter import lowpass
from audio.wav import export_wav

wave = supersaw(
    frequency=220,
    duration=5,
    amplitude=0.3,
    voices=7,
    detune=20,
)

filtered = lowpass(wave, cutoff=2000)
export_wav("output/demo.wav", filtered)
```

## Research Topics

- Digital signal processing
- Fourier analysis
- Harmonic synthesis
- Sampling theory
- Digital filter design
- Frequency modulation
- Aliasing and anti-aliasing techniques

## Reproduce Research Figures

```sh
python -m experiments.generate_figures
```

## Run Tests

```sh
python -m pytest -q
```

## Current Limitations

- Offline audio synthesis only
- Mono audio output
- Basic oscillators are not band-limited
- FFT analysis does not apply window functions
- No real-time MIDI or plugin support

## Roadmap

- [x] Basic waveform synthesis
- [x] Supersaw synthesis
- [x] FFT analysis
- [x] Digital low-pass filtering
- [x] WAV export
- [ ] ADSR envelope
- [ ] Dynamic filter modulation
- [ ] LFO modulation
- [ ] Band-limited oscillators
- [ ] Stereo synthesis
- [ ] Real-time audio engine
- [ ] Interactive synthesizer interface
- [ ] MIDI support
- [ ] VST3 plugin

## License

MIT. See [LICENSE](LICENSE) for details.

## Author

Junya Taniguchi

https://github.com/junya17

## Feedback and related projects

Bug reports, reproducible experiments and technical feedback are welcome via [GitHub Issues](https://github.com/junya17/jun-synth-lab/issues). Please avoid including private images, credentials, network identifiers or other sensitive data in public reports.

Explore more technical projects on [Junya Taniguchi's GitHub profile](https://github.com/junya17).
