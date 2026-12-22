# JUN Synth Lab

An experimental software synthesizer and digital signal
processing (DSP) laboratory built with Python.

JUN Synth Lab explores the mathematical foundations of
sound synthesis, harmonic analysis, digital filtering,
and audio signal processing.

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
