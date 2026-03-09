# Digital Control System Simulator using Z-Transform

This project provides a discrete-time control system simulator that demonstrates Z-transform based modeling, discrete PID control, stability analysis, and visualization for two physical systems: a DC motor speed control system and a temperature control system.

## Project Structure

- `main.py` - Entry point. Launches GUI by default or runs CLI simulation.
- `simulator/pid.py` - Discrete PID controller (difference equation + Z-domain form).
- `simulator/systems.py` - Discrete-time models for DC motor and temperature systems.
- `simulator/simulation.py` - Closed-loop simulation engine.
- `simulator/metrics.py` - Overshoot, settling time, steady-state error.
- `simulator/stability.py` - Stability checker and closed-loop transfer function.
- `simulator/plotting.py` - Plotting utilities (responses, pole-zero plots).
- `simulator/examples.py` - Example scenarios and PID sets.
- `gui/app.py` - Simple Tkinter GUI with matplotlib plots.
- `report/report.md` - Project report content.

## How to Run

1. Install dependencies:

```powershell
pip install numpy scipy matplotlib control
```

2. Run the GUI (default):

```powershell
python main.py
```

3. Run CLI simulation (example):

```powershell
python main.py --nogui --system dc_motor --kp 1.2 --ki 0.8 --kd 0.05 --ts 0.05 --setpoint 1.0 --duration 10
```

## Sample Test Cases

- Stable, under-damped (DC motor): `Kp=1.2, Ki=0.8, Kd=0.05, Ts=0.05`
- Over-damped (Temperature): `Kp=0.6, Ki=0.15, Kd=0.0, Ts=0.2`
- Oscillatory (DC motor): `Kp=2.5, Ki=1.2, Kd=0.0, Ts=0.05`
- Unstable (DC motor): `Kp=6.0, Ki=4.0, Kd=0.5, Ts=0.05`

These are available in `simulator/examples.py` and in the GUI scenario dropdown.
