# Digital Control System Simulator using Z-Transform

## Introduction
Digital control systems rely on discrete-time modeling and Z-transform analysis to design controllers that operate on sampled data. This project delivers a software simulator that demonstrates Z-transform based modeling, discrete PID control, stability analysis, and pole-zero visualization across multiple plants, including DC motor speed, temperature control, mass-spring-damper, two-tank level, position servo, and integrator systems.

## Objectives
- Implement a discrete-time PID controller using Z-transform concepts.
- Model and simulate multiple physical systems (DC motor, temperature, mass-spring-damper, two-tank level, position servo, and integrator).
- Provide step response, output response, error, control signal, and performance metrics.
- Perform stability analysis and visualize pole-zero plots.
- Compare different PID settings and sampling times.

## Theory
### Z-Transform
The Z-transform of a discrete-time signal x[n] is:

X(z) = sum_{n=0}^{infty} x[n] z^{-n}

Discrete-time systems are described by difference equations, which translate into transfer functions H(z) in the Z-domain. Stability is assessed by pole locations inside the unit circle.

### Discrete PID Controller
The discrete PID in incremental form is:

u[k] = u[k-1]
       + Kp (e[k] - e[k-1])
       + Ki Ts e[k]
       + (Kd / Ts) (e[k] - 2e[k-1] + e[k-2])

The Z-domain form is:

C(z) = Kp + (Ki Ts) / (1 - z^{-1}) + Kd (1 - z^{-1}) / Ts

### System Models
- DC Motor (first-order): G(s) = K / (tau s + 1)
- Temperature System (first-order): G(s) = K / (tau s + 1), with larger tau
- Mass-Spring-Damper (second-order): G(s) = 1 / (m s^2 + c s + k)
- Two-Tank Level (second-order, overdamped): G(s) = 1 / ((tau1 s + 1)(tau2 s + 1))
- Position Servo (type-1 with integrator): G(s) = K / (s (tau s + 1))
- Integrator: G(s) = 1 / s

All plants are discretized using zero-order hold (ZOH) before simulation.

## Methodology
1. Select the system and sampling time.
2. Discretize the system using ZOH.
3. Apply the discrete PID controller in a closed-loop simulation.
4. Compute output, error, and control signals per sample.
5. Calculate overshoot, settling time, and steady-state error.
6. Evaluate stability and generate pole-zero plots.

## Closed-Loop Block Diagram (Project Mapping)
```mermaid
flowchart LR
    R[Setpoint r[k]\n(streamlit input)] --> E((+))
    Y[Output y[k]\n(simulation.py)] -->|feedback| E
    E --> C[Discrete PID C(z)\n(pid.py)]
    C --> U[Control u[k]\n(simulation.py)]
    U --> G[Plant G(z)\n(systems.py)]
    G --> Y
```

## Results Explanation
- Overshoot indicates transient aggressiveness.
- Settling time measures how fast the system reaches steady state.
- Steady-state error quantifies final accuracy.
- Stable systems have closed-loop poles within the unit circle.

## Conclusion
The simulator demonstrates practical Z-transform analysis for discrete-time control systems, showcasing the effect of PID gains and sampling time on performance and stability across a diverse set of plant models.
