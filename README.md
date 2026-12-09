# Process Variation-Tolerant Current-Starved VCO in FinFET Nodes

> **Project Domain:** Analog & Mixed-Signal VLSI Design (Verilog-A / FinFET / Cadence Virtuoso & Innovus Flow)

Design, behavioral modeling, and physical-flow documentation of a **3-stage Current-Starved Ring Voltage-Controlled Oscillator (`vco_3stage`)** targeting sub-20 nm **FinFET** technology. The oscillator regulates stage charging/discharging current from an external control voltage (`vctrl`), providing wide frequency tuning, low power consumption, and improved stability against process, voltage, and temperature (PVT) variations compared to conventional 90 nm planar CMOS.

---

## Architecture & Control Principle

```mermaid
flowchart LR
    VCTRL["Control Voltage (vctrl)"] --> BIAS["Current-Starved Bias Network (g = GMAX * vc / VCTRL_MAX + 1u)"]
    BIAS --> S1["Stage 1 Inverter (n3 -> n1)"]
    S1 --> S2["Stage 2 Inverter (n1 -> n2)"]
    S2 --> S3["Stage 3 Inverter (n2 -> n3)"]
    S3 -->|Closed Feedback| S1
    S3 --> VOUT["Buffered Output (vout)"]
```

---

## Performance Summary (90 nm Planar CMOS vs. FinFET)

| Parameter | 3-Stage CS-VCO (GPDK 90 nm) | 3-Stage CS-VCO (FinFET) |
| :--- | :--- | :--- |
| **Technology Type** | Planar CMOS | Multi-Gate FinFET |
| **Supply Voltage (`VDD`)** | `1.2 V` | `1.0 V` |
| **Average Power Consumption** | `0.63 mW` | `0.21 mW` |
| **Oscillation Frequency** | `16.58 MHz` | `48.2 MHz` |
| **Tuning Capability / Power Efficiency** | Moderate | High / Excellent |
| **Leakage & Parasitic Capacitance** | Higher | Very Low / Lower |

---

## Repository Structure

```text
finfet-cs-vco/
├── README.md
├── .gitignore
├── docs/
│   ├── PROJECT_DETAILS.md             # Abstract, literature review, CS-VCO theory, and references
│   └── DESIGN_FLOW_AND_COMPARISON.md  # Virtuoso ADE transient, Innovus DRC/LVS/GDSII flow, and 90nm vs FinFET table
├── veriloga/
│   └── vco_3stage.va                  # 3-stage current-starved ring VCO Verilog-A behavioral model
├── tb/
│   └── vco_3stage_tb.scs              # Spectre transient simulation testbench for vctrl sweep
├── simulator/
│   ├── __init__.py
│   └── vco_ode_sim.py                 # RK4 numerical solver mirroring vco_3stage.va differential equations
└── tests/
    └── test_vco_3stage.py             # Automated tests for oscillation startup, tuning linearity & clamping
```

---

## Quickstart

### 1. Run Automated Verification Tests (Python 3.10+)

```powershell
python -m unittest discover -s tests -v
```

### 2. Run the Verilog-A Behavioral ODE Frequency Sweep

```powershell
python -m simulator.vco_ode_sim
```

### 3. Simulate in Cadence Spectre / Virtuoso ADE

Compile `veriloga/vco_3stage.va` as a Verilog-A view and run transient analysis using `tb/vco_3stage_tb.scs`.
