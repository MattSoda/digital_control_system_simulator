"""Example scenarios for comparisons."""

from __future__ import annotations

from .pid import PIDGains


EXAMPLES = {
    "under_damped_dc": {
        "system": "dc_motor",
        "gains": PIDGains(1.2, 0.8, 0.05),
        "ts": 0.05,
        "setpoint": 1.0,
        "duration": 10.0,
    },
    "over_damped_temp": {
        "system": "temperature",
        "gains": PIDGains(0.6, 0.15, 0.0),
        "ts": 0.2,
        "setpoint": 1.0,
        "duration": 25.0,
    },
    "oscillatory_dc": {
        "system": "dc_motor",
        "gains": PIDGains(2.5, 1.2, 0.0),
        "ts": 0.05,
        "setpoint": 1.0,
        "duration": 10.0,
    },
    "unstable_dc": {
        "system": "dc_motor",
        "gains": PIDGains(6.0, 4.0, 0.5),
        "ts": 0.05,
        "setpoint": 1.0,
        "duration": 5.0,
    },
    "msd_quick_settle": {
        "system": "mass_spring",
        "gains": PIDGains(3.0, 0.8, 0.2),
        "ts": 0.05,
        "setpoint": 1.0,
        "duration": 8.0,
    },
    "msd_oscillatory": {
        "system": "mass_spring",
        "gains": PIDGains(1.4, 0.4, 0.0),
        "ts": 0.05,
        "setpoint": 1.0,
        "duration": 8.0,
    },
    "two_tank_slow": {
        "system": "two_tank",
        "gains": PIDGains(1.0, 0.2, 0.0),
        "ts": 0.2,
        "setpoint": 1.0,
        "duration": 40.0,
    },
    "servo_fast": {
        "system": "position_servo",
        "gains": PIDGains(2.0, 0.9, 0.1),
        "ts": 0.05,
        "setpoint": 1.0,
        "duration": 12.0,
    },
    "integrator_conservative": {
        "system": "integrator",
        "gains": PIDGains(0.6, 0.2, 0.0),
        "ts": 0.05,
        "setpoint": 1.0,
        "duration": 12.0,
    },
}


def list_examples() -> list[str]:
    return list(EXAMPLES.keys())
