"""Closed-loop simulation engine."""

from __future__ import annotations

from dataclasses import dataclass
import numpy as np
import control as ctrl

from .pid import PIDGains, DiscretePID


@dataclass
class SimulationResult:
    t: np.ndarray
    r: np.ndarray
    y: np.ndarray
    e: np.ndarray
    u: np.ndarray


def simulate_closed_loop(
    plant: ctrl.TransferFunction,
    gains: PIDGains,
    ts: float,
    duration: float,
    setpoint: float,
    u_min: float | None = None,
    u_max: float | None = None,
) -> SimulationResult:
    steps = int(np.ceil(duration / ts)) + 1
    t = np.arange(steps) * ts
    r = np.ones(steps) * setpoint

    ss = ctrl.ss(plant)
    a, b, c, d = ctrl.ssdata(ss)

    x = np.zeros((a.shape[0],))
    y = np.zeros(steps)
    e = np.zeros(steps)
    u = np.zeros(steps)

    pid = DiscretePID(gains=gains, ts=ts, u_min=u_min, u_max=u_max)

    for k in range(steps):
        u_prev = u[k - 1] if k > 0 else 0.0
        y_val = c @ x + d * u_prev
        y[k] = float(y_val.squeeze())
        e[k] = r[k] - y[k]
        u[k] = pid.update(e[k])
        x = a @ x + b.flatten() * u[k]

    return SimulationResult(t=t, r=r, y=y, e=e, u=u)


def step_response_open_loop(plant: ctrl.TransferFunction, ts: float, duration: float) -> SimulationResult:
    steps = int(np.ceil(duration / ts)) + 1
    t = np.arange(steps) * ts
    u = np.ones(steps)
    t_out, y = ctrl.forced_response(plant, t, u)
    y = np.asarray(y)
    e = u - y
    return SimulationResult(t=t_out, r=u, y=y, e=e, u=u)
