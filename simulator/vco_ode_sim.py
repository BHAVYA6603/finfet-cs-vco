"""RK4 transient ODE solver matching veriloga/vco_3stage.va."""

from dataclasses import dataclass
import math


@dataclass(frozen=True)
class VcoParams:
    """Parameters matching veriloga/vco_3stage.va."""

    vdd: float = 1.8
    cstage: float = 1e-12
    gmax: float = 1e-3
    vctrl_max: float = 1.8
    vs: float = 0.05


@dataclass(frozen=True)
class VcoSimSummary:
    """Transient oscillation metrics for a given control voltage."""

    vctrl: float
    effective_g_siemens: float
    frequency_mhz: float
    vout_min: float
    vout_max: float
    oscillating: bool


def _conductance(vctrl: float, p: VcoParams) -> float:
    vc = max(0.0, min(p.vctrl_max, vctrl))
    return p.gmax * (vc / p.vctrl_max) + 1e-6


def _derivs(state: tuple[float, float, float], g: float, p: VcoParams) -> tuple[float, float, float]:
    n1, n2, n3 = state
    half_vdd = 0.5 * p.vdd
    s1 = 0.5 * (1.0 + math.tanh((n3 - half_vdd) / p.vs))
    s2 = 0.5 * (1.0 + math.tanh((n1 - half_vdd) / p.vs))
    s3 = 0.5 * (1.0 + math.tanh((n2 - half_vdd) / p.vs))

    dn1 = (g * (1.0 - s1) * (p.vdd - n1) - g * s1 * n1) / p.cstage
    dn2 = (g * (1.0 - s2) * (p.vdd - n2) - g * s2 * n2) / p.cstage
    dn3 = (g * (1.0 - s3) * (p.vdd - n3) - g * s3 * n3) / p.cstage
    return dn1, dn2, dn3


def simulate_vco(
    vctrl: float,
    params: VcoParams = VcoParams(),
    duration_s: float = 120e-9,
    dt_s: float = 20e-12,
) -> VcoSimSummary:
    """Integrate the 3-stage ring VCO ODEs and measure steady-state frequency."""
    g = _conductance(vctrl, params)
    # Asymmetric initial seed triggers deterministic ring startup just like ADE `ic`
    state = (0.0, params.vdd, 0.2 * params.vdd)
    steps = int(duration_s / dt_s)
    steady_start = int(steps * 0.35)

    rising_times: list[float] = []
    v_min = params.vdd
    v_max = 0.0
    half_vdd = 0.5 * params.vdd
    prev_vout = state[2]

    for idx in range(steps):
        k1 = _derivs(state, g, params)
        s_k2 = tuple(state[i] + 0.5 * dt_s * k1[i] for i in range(3))
        k2 = _derivs(s_k2, g, params)  # type: ignore[arg-type]
        s_k3 = tuple(state[i] + 0.5 * dt_s * k2[i] for i in range(3))
        k3 = _derivs(s_k3, g, params)  # type: ignore[arg-type]
        s_k4 = tuple(state[i] + dt_s * k3[i] for i in range(3))
        k4 = _derivs(s_k4, g, params)  # type: ignore[arg-type]

        state = tuple(
            state[i] + (dt_s / 6.0) * (k1[i] + 2.0 * k2[i] + 2.0 * k3[i] + k4[i])
            for i in range(3)
        )  # type: ignore[assignment]

        vout = state[2]
        if idx >= steady_start:
            v_min = min(v_min, vout)
            v_max = max(v_max, vout)
            if prev_vout < half_vdd <= vout:
                frac = (half_vdd - prev_vout) / max(1e-12, vout - prev_vout)
                rising_times.append((idx + frac) * dt_s)
        prev_vout = vout

    freq_mhz = 0.0
    if len(rising_times) >= 2:
        periods = [rising_times[i + 1] - rising_times[i] for i in range(len(rising_times) - 1)]
        avg_period = sum(periods) / len(periods)
        freq_mhz = round((1.0 / avg_period) / 1e6, 3)

    oscillating = (v_max - v_min) > (0.5 * params.vdd) and freq_mhz > 0.0
    return VcoSimSummary(
        vctrl=vctrl,
        effective_g_siemens=g,
        frequency_mhz=freq_mhz,
        vout_min=round(v_min, 4),
        vout_max=round(v_max, 4),
        oscillating=oscillating,
    )


def main() -> None:
    print("=== 3-Stage Current-Starved VCO Behavioral Sweep (vco_3stage.va) ===")
    for vc in (0.3, 0.6, 0.9, 1.2, 1.5, 1.8):
        res = simulate_vco(vc, duration_s=200e-9)
        print(
            f"  vctrl={res.vctrl:4.2f} V | g={res.effective_g_siemens*1e3:6.4f} mS | "
            f"f_osc={res.frequency_mhz:7.3f} MHz | swing=[{res.vout_min:.3f}, {res.vout_max:.3f}] V"
        )


if __name__ == "__main__":
    main()
