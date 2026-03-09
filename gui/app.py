"""Tkinter GUI for the simulator."""

from __future__ import annotations

import tkinter as tk
from tkinter import ttk, messagebox

import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

from simulator.pid import PIDGains
from simulator.systems import get_systems
from simulator.simulation import simulate_closed_loop
from simulator.metrics import compute_metrics
from simulator.stability import is_stable, pid_transfer_function
from simulator.plotting import plot_pole_zero, plot_pole_zero_closed_loop
from simulator.examples import EXAMPLES


class SimulatorApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Digital Control System Simulator")
        self.geometry("1000x750")
        self._build_ui()

    def _build_ui(self) -> None:
        control_frame = ttk.Frame(self)
        control_frame.pack(side=tk.LEFT, fill=tk.Y, padx=10, pady=10)

        plot_frame = ttk.Frame(self)
        plot_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)

        self.system_var = tk.StringVar(value="dc_motor")
        self.example_var = tk.StringVar(value="")
        self.kp_var = tk.DoubleVar(value=1.2)
        self.ki_var = tk.DoubleVar(value=0.8)
        self.kd_var = tk.DoubleVar(value=0.05)
        self.ts_var = tk.DoubleVar(value=0.05)
        self.setpoint_var = tk.DoubleVar(value=1.0)
        self.duration_var = tk.DoubleVar(value=10.0)

        ttk.Label(control_frame, text="System").pack(anchor="w")
        ttk.Combobox(control_frame, textvariable=self.system_var, values=["dc_motor", "temperature"], state="readonly").pack(fill=tk.X)

        ttk.Label(control_frame, text="Example Scenario").pack(anchor="w", pady=(10, 0))
        ttk.Combobox(control_frame, textvariable=self.example_var, values=[""] + list(EXAMPLES.keys()), state="readonly").pack(fill=tk.X)

        ttk.Label(control_frame, text="Kp").pack(anchor="w", pady=(10, 0))
        ttk.Entry(control_frame, textvariable=self.kp_var).pack(fill=tk.X)

        ttk.Label(control_frame, text="Ki").pack(anchor="w", pady=(10, 0))
        ttk.Entry(control_frame, textvariable=self.ki_var).pack(fill=tk.X)

        ttk.Label(control_frame, text="Kd").pack(anchor="w", pady=(10, 0))
        ttk.Entry(control_frame, textvariable=self.kd_var).pack(fill=tk.X)

        ttk.Label(control_frame, text="Sampling Time (Ts)").pack(anchor="w", pady=(10, 0))
        ttk.Entry(control_frame, textvariable=self.ts_var).pack(fill=tk.X)

        ttk.Label(control_frame, text="Setpoint").pack(anchor="w", pady=(10, 0))
        ttk.Entry(control_frame, textvariable=self.setpoint_var).pack(fill=tk.X)

        ttk.Label(control_frame, text="Duration (s)").pack(anchor="w", pady=(10, 0))
        ttk.Entry(control_frame, textvariable=self.duration_var).pack(fill=tk.X)

        ttk.Button(control_frame, text="Run Simulation", command=self._run).pack(fill=tk.X, pady=(15, 0))

        self.result_label = ttk.Label(control_frame, text="", justify=tk.LEFT)
        self.result_label.pack(anchor="w", pady=(10, 0))

        self.fig, self.axes = plt.subplots(3, 1, figsize=(7, 7), sharex=True)
        self.fig.tight_layout()
        self.canvas = FigureCanvasTkAgg(self.fig, master=plot_frame)
        self.canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)

    def _apply_example(self) -> None:
        ex_key = self.example_var.get()
        if not ex_key:
            return
        ex = EXAMPLES[ex_key]
        self.system_var.set(ex["system"])
        self.kp_var.set(ex["gains"].kp)
        self.ki_var.set(ex["gains"].ki)
        self.kd_var.set(ex["gains"].kd)
        self.ts_var.set(ex["ts"])
        self.setpoint_var.set(ex["setpoint"])
        self.duration_var.set(ex["duration"])

    def _run(self) -> None:
        try:
            self._apply_example()
            system_name = self.system_var.get()
            gains = PIDGains(self.kp_var.get(), self.ki_var.get(), self.kd_var.get())
            ts = float(self.ts_var.get())
            setpoint = float(self.setpoint_var.get())
            duration = float(self.duration_var.get())

            systems = get_systems(ts)
            plant = systems[system_name].tf

            result = simulate_closed_loop(plant, gains, ts, duration, setpoint)
            metrics = compute_metrics(result.t, result.y, result.r)
            stable, poles = is_stable(plant, gains, ts)

            self._plot(result, metrics)

            status = "Stable" if stable else "Unstable"
            poles_str = ", ".join([f"{p:.3f}" for p in poles])
            self.result_label.config(
                text=(
                    f"Status: {status}\n"
                    f"Overshoot: {metrics.overshoot:.2f}%\n"
                    f"Settling Time: {metrics.settling_time:.2f}s\n"
                    f"Steady-State Error: {metrics.steady_state_error:.4f}\n"
                    f"Poles: {poles_str}"
                )
            )

            # Optional: open separate pole-zero window for open-loop (controller * plant)
            controller = pid_transfer_function(gains, ts)
            plot_pole_zero(plant, controller, title="Open-loop Pole-Zero", show=True)
            plot_pole_zero_closed_loop(plant, controller, title="Closed-loop Pole-Zero", show=True)
        except Exception as exc:
            messagebox.showerror("Error", str(exc))

    def _plot(self, result, metrics) -> None:
        for ax in self.axes:
            ax.clear()

        self.axes[0].plot(result.t, result.r, "k--", label="Setpoint")
        self.axes[0].plot(result.t, result.y, label="Output y[n]")
        self.axes[0].set_ylabel("Output")
        self.axes[0].legend()
        self.axes[0].grid(True)

        self.axes[1].plot(result.t, result.e, label="Error e[n]")
        self.axes[1].set_ylabel("Error")
        self.axes[1].legend()
        self.axes[1].grid(True)

        self.axes[2].plot(result.t, result.u, label="Control u[n]")
        self.axes[2].set_ylabel("Control")
        self.axes[2].set_xlabel("Time (s)")
        self.axes[2].legend()
        self.axes[2].grid(True)

        self.fig.suptitle(
            f"Overshoot: {metrics.overshoot:.2f}% | "
            f"Settling Time: {metrics.settling_time:.2f}s | "
            f"SSE: {metrics.steady_state_error:.4f}"
        )
        self.fig.tight_layout()
        self.canvas.draw()


def run_gui() -> None:
    app = SimulatorApp()
    app.mainloop()
