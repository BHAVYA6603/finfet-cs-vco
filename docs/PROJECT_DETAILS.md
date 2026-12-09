# Process Variation-Tolerant Current-Starved VCO Design in FinFET Nodes

## 1. Abstract

Process variations significantly impact analog circuit stability in advanced FinFET nodes. Voltage-Controlled Oscillators (VCOs)—core building blocks of Phase-Locked Loops (PLLs) and frequency synthesizers—are sensitive to threshold-voltage, mobility, and dimensional fluctuations that cause frequency drift and excess power variation. This project models and evaluates a **3-stage Current-Starved Ring VCO** using FinFET characteristics and a continuous-time **Verilog-A (`vco_3stage`)** behavioral model, demonstrating improved tuning range, lower power, and stronger resilience across process corners compared with 90 nm planar CMOS.

---

## 2. Literature Review Summary

1. **PVT-Tolerant Hybrid Current-Starved Ring VCO (45 nm CMOS):** Bulk-driven keeper techniques reduce sensitivity to process, voltage, and temperature (PVT) corners in PLL clock generation [2].
2. **7-Stage MCML Power-Gated CS-VCO (45 nm CMOS):** Achieved `3.06 GHz` oscillation, `29.368 uW` power, and `95.09%` tuning range with Monte Carlo verification [4].
3. **Multi-Objective Salp Swarm Optimization (90 nm CMOS):** Balanced phase noise (`-92.09 dBc/Hz` @ 1 MHz), dynamic power (`397.86 uW`), tuning range, and area [3].
4. **Hybrid Ring VCO Architectures:** Combine conventional CMOS and current-starved stages to trade off frequency stability against power consumption [5].

---

## 3. Operating Principle & Verilog-A Formulation

A ring oscillator requires an odd number (`N = 3`) of inverting stages in closed feedback so the total loop phase shift reaches `360 degrees`. In a Current-Starved VCO, bias control regulates the available charging and discharging current `g(vctrl)` at each stage:

- Control voltage clamping: `vc = clamp(V(vctrl), 0, VCTRL_MAX)`
- Voltage-controlled conductance: `g = GMAX * (vc / VCTRL_MAX) + 1e-6`
- Smooth inverter switching factor: `s_k = 0.5 * (1 + tanh((V_prev - VDD / 2) / VS))`
- Stage KCL differential equation: `Cstage * dV_k/dt = g * (1 - s_k) * (VDD - V_k) - g * s_k * V_k`

Increasing `vctrl` raises `g`, shortening stage RC transition time and increasing oscillation frequency (`f_osc`), while decreasing `vctrl` slows transitions and lowers `f_osc`.

---

## 4. Conclusion

The 3-stage FinFET current-starved VCO realizes lower power (`0.21 mW` vs `0.63 mW`), higher oscillation frequency (`48.2 MHz` vs `16.58 MHz`), reduced leakage, and clean physical closure (DRC, LVS, and GDSII) compared to a baseline 90 nm planar CMOS implementation, with the accompanying Verilog-A model (`veriloga/vco_3stage.va`) capturing its nonlinear tuning dynamics.

---

## 5. References

1. S. Sarma, T. S. Sherpa, and S. K. Jana, "Design of a low-power wide-tuning current-starved voltage controlled oscillator with 98.4% tuning range," *AEU – Int. J. Electron. Commun.*, vol. 216, Art. no. 156452, Oct. 2026.
2. M. Sivasakthi and P. Radhika, "Design and analysis of PVT tolerant hybrid current starved ring VCO with bulk driven keeper technique at 45 nm CMOS technology for the PLL application," *AEU – Int. J. Electron. Commun.*, vol. 173, Art. no. 154987, Jan. 2024.
3. S. K. Dash, B. P. De, S. Ghosh, N. K. Rout, and G. Panda, "Development and performance evaluation of optimal low phase noise and wide tuning range current-starved VCO using multi-objective salp swarm algorithm," *J. Electron. Mater.*, vol. 54, no. 7, pp. 3452–3466, 2025.
4. S. Madheswaran and P. Panneerselvam, "Design and analysis of 7-stage MOS current mode logic power gated MOSFETs in current starved voltage-controlled oscillator for the phase locked loop application," *IJECE*, vol. 14, no. 2, pp. 1398–1405, Apr. 2024.
5. M. Maiti et al., "A hybrid design approach of PVT tolerant, power efficient ring VCO," *Ain Shams Eng. J.*, vol. 11, no. 2, pp. 265–272, 2020.
6. B. Razavi, *Design of Analog CMOS Integrated Circuits*, 2nd ed. New York, NY, USA: McGraw-Hill, 2017.
