"""Entry point for the Digital Control System Simulator."""

from __future__ import annotations

import argparse

import matplotlib.pyplot as plt

from simulator.pid import PIDGains
from simulator.systems import get_systems
from simulator.simulation import simulate_closed_loop
from simulator.metrics import compute_metrics
from simulator.stability import is_stable, pid_transfer_function
from simulator.plotting import plot_responses, plot_pole_zero, plot_pole_zero_closed_loop
from simulator.examples import EXAMPLES


def run_cli(args: argparse.Namespace) -> None:
    systems = get_systems(args.ts)
    plant = systems[args.system].tf

    if args.compare:
        plt.figure(figsize=(9, 5))
        for name, ex in EXAMPLES.items():
            if ex["system"] != args.system:
                continue
            ex_plant = get_systems(ex["ts"])[ex["system"]].tf
            result = simulate_closed_loop(ex_plant, ex["gains"], ex["ts"], ex["duration"], ex["setpoint"])
            plt.plot(result.t, result.y, label=name)
        plt.title(f"Comparison of PID settings - {args.system}")
        plt.xlabel("Time (s)")
        plt.ylabel("Output y[n]")
        plt.grid(True)
        plt.legend()
        plt.show()
        return

    gains = PIDGains(args.kp, args.ki, args.kd)
    result = simulate_closed_loop(plant, gains, args.ts, args.duration, args.setpoint)
    metrics = compute_metrics(result.t, result.y, result.r)
    stable, poles = is_stable(plant, gains, args.ts)

    status = "Stable" if stable else "Unstable"
    poles_str = ", ".join([f"{p:.4f}" for p in poles])
    print(f"System: {args.system}")
    print(f"Status: {status}")
    print(f"Overshoot: {metrics.overshoot:.2f}%")
    print(f"Settling Time: {metrics.settling_time:.2f}s")
    print(f"Steady-State Error: {metrics.steady_state_error:.4f}")
    print(f"Poles: {poles_str}")

    plot_responses(result, metrics, title=f"{args.system} closed-loop")
    controller = pid_transfer_function(gains, args.ts)
    plot_pole_zero(plant, controller, title="Open-loop Pole-Zero", show=False)
    plot_pole_zero_closed_loop(plant, controller, title="Closed-loop Pole-Zero", show=False)
    plt.show()


def main() -> None:
    parser = argparse.ArgumentParser(description="Digital Control System Simulator using Z-Transform")
    parser.add_argument("--nogui", action="store_true", help="Run without GUI")
    parser.add_argument("--system", choices=["dc_motor", "temperature"], default="dc_motor")
    parser.add_argument("--kp", type=float, default=1.2)
    parser.add_argument("--ki", type=float, default=0.8)
    parser.add_argument("--kd", type=float, default=0.05)
    parser.add_argument("--ts", type=float, default=0.05)
    parser.add_argument("--setpoint", type=float, default=1.0)
    parser.add_argument("--duration", type=float, default=10.0)
    parser.add_argument("--compare", action="store_true", help="Compare example PID values")
    args = parser.parse_args()

    if args.nogui:
        run_cli(args)
        return

    print("GUI has been replaced by a web app.")
    print("Run: streamlit run streamlit_app.py")


if __name__ == "__main__":
    main()
