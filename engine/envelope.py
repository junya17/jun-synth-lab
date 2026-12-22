import math
import numpy as np


class ADSR:
    def __init__(
        self,
        attack=0.01,
        decay=0.2,
        sustain=0.7,
        release=0.3,
        sample_rate=44100,
    ):
        for value in (attack, decay, release):
            if not math.isfinite(value) or value < 0:
                raise ValueError("Invalid envelope time")

        if not 0 <= sustain <= 1:
            raise ValueError("Invalid sustain")

        if not math.isfinite(sample_rate) or sample_rate <= 0:
            raise ValueError("Invalid sample rate")

        self.attack = attack
        self.decay = decay
        self.sustain = sustain
        self.release = release
        self.sample_rate = sample_rate

        self.level = 0.0
        self.stage = "attack"
        self.release_step = 0.0

    def note_off(self):
        if self.stage in ("release", "idle"):
            return

        self.stage = "release"
        self.release_step = self.level / max(
            1, round(self.release * self.sample_rate)
        )

    def process(self, frames):
        output = np.zeros(frames, dtype=np.float32)

        for i in range(frames):
            if self.stage == "attack":
                self.level += 1.0 / max(
                    1, round(self.attack * self.sample_rate)
                )

                if self.level >= 1.0:
                    self.level = 1.0
                    self.stage = "decay"

            elif self.stage == "decay":
                self.level -= (1.0 - self.sustain) / max(
                    1, round(self.decay * self.sample_rate)
                )

                if self.level <= self.sustain:
                    self.level = self.sustain
                    self.stage = "sustain"

            elif self.stage == "sustain":
                self.level = self.sustain

            elif self.stage == "release":
                self.level -= self.release_step

                if self.level <= 1e-9:
                    self.level = 0.0
                    self.stage = "idle"

            output[i] = self.level

        return output

    @property
    def finished(self):
        return self.stage == "idle"
