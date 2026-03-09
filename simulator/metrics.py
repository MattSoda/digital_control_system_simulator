"""Response metrics for discrete-time systems."""

from __future__ import annotations

import numpy as np


class Metrics:
    def __init__(self, overshoot: float, settling_time: float, steady_state_error: float):
        self.overshoot = overshoot
        self.settling_time = settling_time
        self.steady_state_error = steady_state_error


def compute_metrics(t: np.ndarray, y: np.ndarray, r: np.ndarray, band: float = 0.02) -> Metrics:
    final_value = r[-1]
    if final_value == 0:
        overshoot = 0.0
    else:
        overshoot = max(0.0, (np.max(y) - final_value) / abs(final_value) * 100.0)

    steady_state_error = abs(final_value - y[-1])

    band_value = abs(final_value) * band
    upper = final_value + band_value
    lower = final_value - band_value
    settling_time = t[-1]
    for k in range(len(t)):
        if np.all((y[k:] <= upper) & (y[k:] >= lower)):
            settling_time = t[k]
            break

    return Metrics(overshoot=overshoot, settling_time=settling_time, steady_state_error=steady_state_error)
