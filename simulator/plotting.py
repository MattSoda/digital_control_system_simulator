"""Plotting utilities for responses and pole-zero visualization."""

from __future__ import annotations

import matplotlib.pyplot as plt
import control as ctrl

from .metrics import Metrics


def plot_responses(result, metrics: Metrics, title: str = "Response") -> None:
    fig, axes = plt.subplots(3, 1, figsize=(9, 9), sharex=True)
    axes[0].plot(result.t, result.r, "k--", label="Setpoint")
    axes[0].plot(result.t, result.y, label="Output y[n]")
    axes[0].set_ylabel("Output")
    axes[0].legend()
    axes[0].grid(True)

    axes[1].plot(result.t, result.e, label="Error e[n]")
    axes[1].set_ylabel("Error")
    axes[1].legend()
    axes[1].grid(True)

    axes[2].plot(result.t, result.u, label="Control u[n]")
    axes[2].set_ylabel("Control")
    axes[2].set_xlabel("Time (s)")
    axes[2].legend()
    axes[2].grid(True)

    fig.suptitle(
        f"{title} | Overshoot: {metrics.overshoot:.2f}% | "
        f"Settling Time: {metrics.settling_time:.2f}s | SSE: {metrics.steady_state_error:.4f}"
    )
    plt.tight_layout()


def plot_pole_zero(plant, controller=None, title: str = "Pole-Zero Plot", show: bool = False) -> None:
    plt.figure(figsize=(6, 6))
    if controller is None:
        ctrl.pzmap(plant, plot=True, title=title)
    else:
        ctrl.pzmap(controller * plant, plot=True, title=title)
    ax = plt.gca()
    unit_circle = plt.Circle((0.0, 0.0), 1.0, color="#1f5fbf", fill=False, linestyle="--", linewidth=1.2)
    ax.add_patch(unit_circle)
    ax.set_aspect("equal", adjustable="box")
    plt.grid(True)
    if show:
        plt.show(block=False)


def plot_pole_zero_closed_loop(plant, controller, title: str = "Closed-loop Pole-Zero", show: bool = False) -> None:
    plt.figure(figsize=(6, 6))
    cl = ctrl.feedback(controller * plant, 1)
    ctrl.pzmap(cl, plot=True, title=title)
    ax = plt.gca()
    unit_circle = plt.Circle((0.0, 0.0), 1.0, color="#1f5fbf", fill=False, linestyle="--", linewidth=1.2)
    ax.add_patch(unit_circle)
    ax.set_aspect("equal", adjustable="box")
    plt.grid(True)
    if show:
        plt.show(block=False)
