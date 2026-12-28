"""Checks for models/cprt_mc_200k.py on a small sample. Skipped where scipy is not installed."""
import json
import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "models"))
try:
    import numpy as np
    import cprt_mc_200k as mc
except ImportError:
    mc = None


@unittest.skipIf(mc is None, "numpy/scipy not installed")
class CopartMonteCarlo(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.o = mc.simulate(mc.draws(20_000))

    def test_option_layers_solve_exactly(self):
        o = self.o
        lhs = o["fv"] * (o["base"] + mc.RSU) + sum(n * np.maximum(o["fv"] - k, 0) for n, k in mc.OPT + mc.CEO)
        self.assertLess(np.abs(lhs - o["eq"]).max(), 1e-6)

    def test_loan_adds_no_value_on_day_one(self):
        c = mc.C
        want = c["cash"] - c["buyback"] - c["leases"] - c["excise"] - c["nci"]
        self.assertAlmostEqual(self.o["fixed"], want, places=9)

    def test_priors_hold_their_bounds_and_means(self):
        for k, spec in {**mc.LOCKED, **mc.OVERRIDE}.items():
            x = self.o["x"][k]
            self.assertGreaterEqual(x.min(), spec[3] - 1e-12, k)
            self.assertLessEqual(x.max(), spec[4] + 1e-12, k)
            self.assertLess(abs(x.mean() - spec[1]), .15 * spec[2], k)

    def test_guardrails(self):
        self.assertGreater(mc.EIG_P[0], 0)
        self.assertGreaterEqual(self.o["spread"].min(), .035)
        self.assertTrue(np.isfinite(self.o["fv"]).all())

    def test_carrier_outcomes_rank_as_they_should(self):
        clean, pressure, second_loss = (float(np.median(self.o["fv"][self.o["A"] == i])) for i in range(3))
        self.assertGreater(clean, pressure)
        self.assertGreater(pressure, second_loss)

    def test_saved_summary_matches_the_code(self):
        s = json.loads((ROOT / "outputs/cprt_mc_summary.json").read_text())
        self.assertLess(abs(np.median(self.o["fv"]) - s["stats"]["median"]), .15)


if __name__ == "__main__":
    unittest.main()
