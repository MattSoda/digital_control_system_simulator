"""Discrete PID controller implementation using Z-transform concepts."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass
class PIDGains:
    kp: float
    ki: float
    kd: float


class DiscretePID:
    """
    Discrete-time PID controller using the incremental (velocity) form:

    u[k] = u[k-1]
           + Kp*(e[k] - e[k-1])
           + Ki*Ts*e[k]
           + Kd/Ts*(e[k] - 2e[k-1] + e[k-2])

    This corresponds to the Z-domain controller:
    C(z) = Kp + Ki*Ts/(1 - z^-1) + Kd*(1 - z^-1)/Ts
    """

    def __init__(self, gains: PIDGains, ts: float, u_min: float | None = None, u_max: float | None = None):
        self.gains = gains
        self.ts = ts
        self.u_min = u_min
        self.u_max = u_max
        self.reset()

    def reset(self) -> None:
        self.e_prev = 0.0
        self.e_prev2 = 0.0
        self.u_prev = 0.0

    def update(self, error: float) -> float:
        kp, ki, kd = self.gains.kp, self.gains.ki, self.gains.kd
        ts = self.ts

        du = (
            kp * (error - self.e_prev)
            + ki * ts * error
            + (kd / ts) * (error - 2.0 * self.e_prev + self.e_prev2)
        )

        u = self.u_prev + du

        if self.u_min is not None:
            u = max(self.u_min, u)
        if self.u_max is not None:
            u = min(self.u_max, u)

        self.e_prev2 = self.e_prev
        self.e_prev = error
        self.u_prev = u
        return u
