# Design Flow & Technology Comparison

## 1. Implementation & Verification Flow

1. **Schematic & Behavioral Modeling:** Transistor-level schematic capture in Cadence Virtuoso alongside the continuous-time Verilog-A model (`veriloga/vco_3stage.va`).
2. **Transient Analysis:** Cadence ADE (and Python RK4 solver `simulator/vco_ode_sim.py`) to inspect startup behavior, periodic rail-to-rail oscillation, and frequency vs. `vctrl` tuning linearity.
3. **Physical Layout & Signoff:** Place-and-route and physical layout in Cadence Innovus followed by **DRC** (Design Rule Check), **LVS** (Layout vs. Schematic), and **GDSII** stream export.

---

## 2. Planar 90 nm CMOS vs. FinFET Comparison

| Parameter | 3-Stage VCO (GPDK 90 nm) | 3-Stage VCO (FinFET) |
| :--- | :--- | :--- |
| **Technology Type** | Planar CMOS | Multi-Gate FinFET |
| **Technology Node** | `90 nm` | Sub-20 nm (`18 nm` FinFET) |
| **Supply Voltage (`VDD`)** | `1.2 V` | `1.0 V` |
| **Number of Stages** | `3` | `3` |
| **VCO Architecture** | Current-Starved Ring VCO | Current-Starved Ring VCO |
| **Average Power Consumption** | `0.63 mW` | `0.21 mW` |
| **Oscillation Frequency** | `16.58 MHz` | `48.2 MHz` |
| **Frequency Tuning Capability** | Moderate | High |
| **Leakage Current** | High | Very Low |
| **Parasitic Capacitance** | Higher | Lower |
| **Phase Noise (Trend)** | Higher | Lower |
| **Power Efficiency** | Moderate | High |
| **Suitability for Low-Power Design** | Limited | Excellent |
