"""Streamlit web app for the Digital Control System Simulator."""

from __future__ import annotations

import matplotlib.pyplot as plt
import streamlit as st
import control as ctrl

from simulator.pid import PIDGains
from simulator.systems import get_systems, list_systems
from simulator.simulation import simulate_closed_loop
from simulator.metrics import compute_metrics
from simulator.stability import is_stable, pid_transfer_function
from simulator.examples import EXAMPLES


def _init_state() -> None:
    defaults = {
        "system": "dc_motor",
        "kp": 1.2,
        "ki": 0.8,
        "kd": 0.05,
        "ts": 0.05,
        "setpoint": 1.0,
        "duration": 10.0,
    }
    for key, value in defaults.items():
        st.session_state.setdefault(key, value)


def _apply_example(example_key: str) -> None:
    if not example_key:
        return
    ex = EXAMPLES[example_key]
    st.session_state["system"] = ex["system"]
    st.session_state["kp"] = ex["gains"].kp
    st.session_state["ki"] = ex["gains"].ki
    st.session_state["kd"] = ex["gains"].kd
    st.session_state["ts"] = ex["ts"]
    st.session_state["setpoint"] = ex["setpoint"]
    st.session_state["duration"] = ex["duration"]


def _plot_response(result, metrics, title: str) -> plt.Figure:
    fig, axes = plt.subplots(3, 1, figsize=(9, 8), sharex=True)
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
    fig.tight_layout()
    return fig


def _plot_pole_zero(plant, controller, title: str) -> plt.Figure:
    fig, ax = plt.subplots(figsize=(5, 5))
    ctrl.pzmap(controller * plant, plot=True, title=title, ax=ax)
    unit_circle = plt.Circle((0.0, 0.0), 1.0, color="#1f5fbf", fill=False, linestyle="--", linewidth=1.2)
    ax.add_patch(unit_circle)
    ax.set_aspect("equal", adjustable="box")
    ax.grid(True)
    return fig


def _plot_pole_zero_closed_loop(plant, controller, title: str) -> plt.Figure:
    fig, ax = plt.subplots(figsize=(5, 5))
    cl = ctrl.feedback(controller * plant, 1)
    ctrl.pzmap(cl, plot=True, title=title, ax=ax)
    unit_circle = plt.Circle((0.0, 0.0), 1.0, color="#1f5fbf", fill=False, linestyle="--", linewidth=1.2)
    ax.add_patch(unit_circle)
    ax.set_aspect("equal", adjustable="box")
    ax.grid(True)
    return fig


def main() -> None:
    st.set_page_config(page_title="Digital Control System Simulator", layout="wide")
    st.markdown(
        """
        <style>
        :root {
            --dcs-blue: #1f5fbf;
            --dcs-blue-dark: #0f3f8f;
            --dcs-blue-soft: #e0ecff;
            --dcs-ink: #0b0f16;
            --dcs-surface: #f2f6ff;
        }
        .stApp {
            background: radial-gradient(1200px 600px at 10% 10%, #dbe9ff 0%, #eaf2ff 40%, #f7f9ff 70%);
            color: var(--dcs-ink);
        }
        .stApp h1, .stApp h2, .stApp h3 {
            color: var(--dcs-blue-dark);
            letter-spacing: 0.4px;
        }
        .stApp p, .stApp li, .stApp span, .stApp label, .stApp .stMarkdown {
            color: var(--dcs-ink);
        }
        .stApp h1 {
            font-weight: 800;
        }
        .stApp a, .stApp .stMarkdown a {
            color: var(--dcs-blue);
        }
        [data-testid="stSidebar"] {
            background: linear-gradient(180deg, #e7f0ff 0%, #f6f9ff 85%);
            border-right: 1px solid #d6e4ff;
        }
        [data-testid="stSidebar"] h2, [data-testid="stSidebar"] h3 {
            color: var(--dcs-blue-dark);
        }
        .stButton>button {
            background: linear-gradient(90deg, var(--dcs-blue) 0%, #2a7de6 100%);
            color: #ffffff;
            border: 0;
            border-radius: 8px;
            padding: 0.55rem 1rem;
            font-weight: 600;
        }
        .stButton>button:hover {
            background: linear-gradient(90deg, var(--dcs-blue-dark) 0%, var(--dcs-blue) 100%);
            color: #ffffff;
        }
        .stInfo, .stSuccess, .stWarning, .stError {
            border-radius: 10px;
        }
        .stMetric {
            background: var(--dcs-surface);
            border: 1px solid #cfe0ff;
            border-radius: 10px;
            padding: 0.25rem 0.5rem;
            color: var(--dcs-ink);
        }
        </style>
        """,
        unsafe_allow_html=True,
    )
    _init_state()

    st.title("Digital Control System Simulator")
    st.write("Simulate discrete-time PID control using Z-transform models.")

    with st.sidebar:
        st.subheader("Inputs")
        example = st.selectbox("Example Scenario", [""] + list(EXAMPLES.keys()), index=0)
        if st.button("Apply Example"):
            _apply_example(example)
            st.rerun()

        st.selectbox("System", list_systems(), key="system")
        st.number_input("Sampling Time (Ts)", key="ts", step=0.01, format="%.4f")
        st.number_input("Setpoint", key="setpoint", step=0.1, format="%.4f")
        st.number_input("Duration (s)", key="duration", step=0.5, format="%.4f")
        st.number_input("Kp", key="kp", step=0.1, format="%.4f")
        st.number_input("Ki", key="ki", step=0.1, format="%.4f")
        st.number_input("Kd", key="kd", step=0.01, format="%.4f")
        

        compare = st.checkbox("Compare example PID values", value=False)
        show_pz = st.checkbox("Show open-loop pole-zero plot", value=True)
        show_pz_cl = st.checkbox("Show closed-loop pole-zero plot", value=True)
        run = st.button("Run Simulation")

    if not run:
        st.info("Set parameters in the sidebar and click Run Simulation.")
        return

    try:
        system_name = st.session_state["system"]
        gains = PIDGains(st.session_state["kp"], st.session_state["ki"], st.session_state["kd"])
        ts = float(st.session_state["ts"])
        setpoint = float(st.session_state["setpoint"])
        duration = float(st.session_state["duration"])

        systems = get_systems(ts)
        system = systems[system_name]
        plant = system.tf

        if compare:
            fig, ax = plt.subplots(figsize=(9, 5))
            for name, ex in EXAMPLES.items():
                if ex["system"] != system_name:
                    continue
                ex_plant = get_systems(ex["ts"])[ex["system"]].tf
                result = simulate_closed_loop(ex_plant, ex["gains"], ex["ts"], ex["duration"], ex["setpoint"])
                ax.plot(result.t, result.y, label=name)
            ax.set_title(f"Comparison of PID settings - {system_name}")
            ax.set_xlabel("Time (s)")
            ax.set_ylabel("Output y[n]")
            ax.grid(True)
            ax.legend()
            st.pyplot(fig, clear_figure=True)
            return

        result = simulate_closed_loop(plant, gains, ts, duration, setpoint)
        metrics = compute_metrics(result.t, result.y, result.r)
        stable, poles = is_stable(plant, gains, ts)

        col1, col2 = st.columns([2, 1])
        with col1:
            fig = _plot_response(result, metrics, title=f"{system_name} closed-loop")
            st.pyplot(fig, clear_figure=True)
        with col2:
            status = "Stable" if stable else "Unstable"
            st.subheader("Metrics")
            st.caption(system.description)
            st.write(f"Status: {status}")
            st.write(f"Overshoot: {metrics.overshoot:.2f}%")
            st.write(f"Settling Time: {metrics.settling_time:.2f}s")
            st.write(f"Steady-State Error: {metrics.steady_state_error:.4f}")
            st.write("Poles: " + ", ".join([f"{p:.4f}" for p in poles]))

        controller = pid_transfer_function(gains, ts)
        if show_pz:
            st.subheader("Open-loop Pole-Zero")
            st.pyplot(_plot_pole_zero(plant, controller, "Open-loop Pole-Zero"), clear_figure=True)
        if show_pz_cl:
            st.subheader("Closed-loop Pole-Zero")
            st.pyplot(_plot_pole_zero_closed_loop(plant, controller, "Closed-loop Pole-Zero"), clear_figure=True)
    except Exception as exc:
        st.error(f"Simulation error: {exc}")


if __name__ == "__main__":
    main()
