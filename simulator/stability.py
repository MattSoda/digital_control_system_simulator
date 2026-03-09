"""Stability analysis utilities."""

from __future__ import annotations

import numpy as np
import control as ctrl

from .pid import PIDGains


def pid_transfer_function(gains: PIDGains, ts: float) -> ctrl.TransferFunction:
    z = ctrl.TransferFunction([1, 0], [1], ts)
    z_inv = 1 / z
    kp, ki, kd = gains.kp, gains.ki, gains.kd

    c_z = kp + ki * ts / (1 - z_inv) + kd * (1 - z_inv) / ts
    return ctrl.minreal(c_z, verbose=False)


def closed_loop_tf(plant: ctrl.TransferFunction, gains: PIDGains, ts: float) -> ctrl.TransferFunction:
    c_z = pid_transfer_function(gains, ts)
    return ctrl.feedback(c_z * plant, 1)


def is_stable(plant: ctrl.TransferFunction, gains: PIDGains, ts: float) -> tuple[bool, np.ndarray]:
    cl = closed_loop_tf(plant, gains, ts)
    poles = ctrl.poles(cl)
    stable = np.all(np.abs(poles) < 1)
    return stable, poles
