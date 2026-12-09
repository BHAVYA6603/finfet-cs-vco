"""Automated tests verifying the 3-stage current-starved VCO behavioral equations."""

import unittest

from simulator.vco_ode_sim import VcoParams, simulate_vco


class Vco3StageTests(unittest.TestCase):
    def test_oscillation_and_rail_to_rail_bounds(self) -> None:
        params = VcoParams()
        res = simulate_vco(vctrl=0.9, params=params, duration_s=150e-9)
        self.assertTrue(res.oscillating)
        self.assertGreater(res.frequency_mhz, 50.0)
        self.assertGreaterEqual(res.vout_min, -0.01)
        self.assertLessEqual(res.vout_max, params.vdd + 0.01)

    def test_monotonic_voltage_frequency_tuning(self) -> None:
        freqs = [simulate_vco(vctrl=v, duration_s=200e-9).frequency_mhz for v in (0.4, 0.9, 1.4, 1.8)]
        self.assertTrue(all(freqs[i] < freqs[i + 1] for i in range(len(freqs) - 1)))

    def test_control_voltage_clamping(self) -> None:
        at_max = simulate_vco(vctrl=1.8, duration_s=150e-9)
        above_max = simulate_vco(vctrl=3.0, duration_s=150e-9)
        self.assertAlmostEqual(at_max.effective_g_siemens, above_max.effective_g_siemens)
        self.assertAlmostEqual(at_max.frequency_mhz, above_max.frequency_mhz, places=2)


if __name__ == "__main__":
    unittest.main()
