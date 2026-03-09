"""Discrete-time system models."""

from __future__ import annotations

import control as ctrl


class SystemModel:
    def __init__(self, name: str, tf: ctrl.TransferFunction, description: str):
        self.name = name
        self.tf = tf
        self.description = description


def dc_motor_model(ts: float) -> SystemModel:
    """
    Simple DC motor speed model (first-order):
    G(s) = K / (tau*s + 1)
    """
    k = 1.0
    tau = 0.3
    g_s = ctrl.TransferFunction([k], [tau, 1.0])
    g_z = ctrl.sample_system(g_s, ts, method="zoh")
    desc = "DC motor speed model: first-order with K=1.0, tau=0.3"
    return SystemModel("dc_motor", g_z, desc)


def temperature_model(ts: float) -> SystemModel:
    """
    Temperature system model (slower first-order):
    G(s) = K / (tau*s + 1)
    """
    k = 1.0
    tau = 4.0
    g_s = ctrl.TransferFunction([k], [tau, 1.0])
    g_z = ctrl.sample_system(g_s, ts, method="zoh")
    desc = "Temperature model: first-order with K=1.0, tau=4.0"
    return SystemModel("temperature", g_z, desc)


def mass_spring_damper_model(ts: float) -> SystemModel:
    """
    Mass-spring-damper position model (second-order):
    G(s) = 1 / (m*s^2 + c*s + k)
    """
    m = 1.0
    c = 0.6
    k = 4.0
    g_s = ctrl.TransferFunction([1.0], [m, c, k])
    g_z = ctrl.sample_system(g_s, ts, method="zoh")
    desc = "Mass-spring-damper: m=1.0, c=0.6, k=4.0"
    return SystemModel("mass_spring", g_z, desc)


def two_tank_level_model(ts: float) -> SystemModel:
    """
    Two-tank level system (second-order, overdamped):
    G(s) = 1 / ((tau1*s + 1)(tau2*s + 1))
    """
    tau1 = 2.0
    tau2 = 5.0
    g_s = ctrl.TransferFunction([1.0], [tau1 * tau2, tau1 + tau2, 1.0])
    g_z = ctrl.sample_system(g_s, ts, method="zoh")
    desc = "Two-tank level: tau1=2.0, tau2=5.0"
    return SystemModel("two_tank", g_z, desc)


def position_servo_model(ts: float) -> SystemModel:
    """
    Position servo (type-1 system with integrator):
    G(s) = K / (s*(tau*s + 1))
    """
    k = 1.0
    tau = 0.4
    g_s = ctrl.TransferFunction([k], [tau, 1.0, 0.0])
    g_z = ctrl.sample_system(g_s, ts, method="zoh")
    desc = "Position servo: K=1.0, tau=0.4 with integrator"
    return SystemModel("position_servo", g_z, desc)


def integrator_model(ts: float) -> SystemModel:
    """
    Pure integrator:
    G(s) = 1 / s
    """
    g_s = ctrl.TransferFunction([1.0], [1.0, 0.0])
    g_z = ctrl.sample_system(g_s, ts, method="zoh")
    desc = "Integrator: 1/s"
    return SystemModel("integrator", g_z, desc)


def get_systems(ts: float) -> dict[str, SystemModel]:
    return {
        "dc_motor": dc_motor_model(ts),
        "temperature": temperature_model(ts),
        "mass_spring": mass_spring_damper_model(ts),
        "two_tank": two_tank_level_model(ts),
        "position_servo": position_servo_model(ts),
        "integrator": integrator_model(ts),
    }


def list_systems() -> list[str]:
    return [
        "dc_motor",
        "temperature",
        "mass_spring",
        "two_tank",
        "position_servo",
        "integrator",
    ]
