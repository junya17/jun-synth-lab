import threading
import os

import mido
import numpy as np
import sounddevice as sd
from engine.envelope import ADSR
from engine.realtime_filter import RealtimeLowpass

SAMPLE_RATE = 44100
BLOCK_SIZE = 512
ATTACK = 0.010
DECAY = 0.200
SUSTAIN = 0.7
RELEASE = 0.300
VOLUME = 0.08
WAVEFORM = os.getenv("WAVEFORM", "sine")

PORT = "microKEY-25 KEYBOARD"

voices = {}
lock = threading.Lock()

CUTOFF = float(os.getenv("CUTOFF", "1500"))

lowpass = RealtimeLowpass(
    cutoff=CUTOFF,
    sample_rate=SAMPLE_RATE,
)


def midi_to_frequency(note):
    return 440.0 * 2 ** ((note - 69) / 12)


def audio_callback(outdata, frames, time, status):
    output = np.zeros(frames, dtype=np.float32)
    t = np.arange(frames) / SAMPLE_RATE

    with lock:
        finished = []

        for key, voice in voices.items():
            env = voice["envelope"]
            envelope = env.process(frames)

            if env.finished:
                finished.append(key)

            frequency = voice["frequency"]
            amplitude = voice["amplitude"]

            offsets = (
                np.linspace(-20, 20, 7)
                if WAVEFORM == "supersaw"
                else [0]
            )

            phases = voice.setdefault(
                "phases", np.zeros(len(offsets))
            )

            for i, cents in enumerate(offsets):
                f = frequency * 2 ** (cents / 1200)
                phase = phases[i]
                angle = 2 * np.pi * f * t + phase

                if WAVEFORM in ("saw", "supersaw"):
                    wave = 2 * ((angle / (2 * np.pi)) % 1) - 1
                else:
                    wave = np.sin(angle)

                output += amplitude * wave * envelope / len(offsets)

                phases[i] = (
                    phase + 2 * np.pi * f
                    * frames / SAMPLE_RATE
                ) % (2 * np.pi)

        for key in finished:
            voices.pop(key, None)

    output = lowpass.process(output)
    outdata[:, 0] = np.clip(output, -0.8, 0.8)


def midi_callback(msg):
    if msg.type == "note_on" and msg.velocity > 0:
        frequency = midi_to_frequency(msg.note)

        with lock:
            voices[(msg.channel, msg.note)] = {
                "frequency": frequency,
                "phase": 0.0,
                "envelope": ADSR(
                    attack=ATTACK,
                    decay=DECAY,
                    sustain=SUSTAIN,
                    release=RELEASE,
                    sample_rate=SAMPLE_RATE,
                ),
                "amplitude": VOLUME * msg.velocity / 127,
            }

        print(f"Note ON: {msg.note} | {frequency:.2f} Hz")

    elif msg.type in ("note_off", "note_on"):
        with lock:
            voice = voices.get((msg.channel, msg.note))
            if voice is not None:
                voice["envelope"].note_off()


def main():
    print("JUN Synth Lab - MIDI Experiment")
    print(f"Waveform: {WAVEFORM}")
    print(f"Cutoff: {CUTOFF} Hz")
    print(f"MIDI Input: {PORT}")
    print("Press Ctrl+C to exit.")

    with sd.OutputStream(
        samplerate=SAMPLE_RATE,
        blocksize=BLOCK_SIZE,
        channels=1,
        dtype="float32",
        callback=audio_callback,
    ):
        with mido.open_input(PORT, callback=midi_callback):
            while True:
                sd.sleep(100)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nSynth stopped.")
