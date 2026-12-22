import numpy as np
from scipy.signal import butter, sosfilt


class RealtimeLowpass:
    def __init__(
        self,
        cutoff=1500,
        sample_rate=44100,
        order=2,
    ):
        self.sample_rate = sample_rate
        self.cutoff = cutoff
        self.order = order

        self.sos = butter(
            order,
            cutoff,
            btype="lowpass",
            fs=sample_rate,
            output="sos",
        )

        self.zi = np.zeros((len(self.sos), 2))

    def process(self, signal):
        output, self.zi = sosfilt(
            self.sos,
            signal,
            zi=self.zi,
        )

        return output.astype(np.float32)

    def reset(self):
        self.zi.fill(0)
