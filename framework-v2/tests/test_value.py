"""Fair value and its Monte Carlo (engine/value.py): the one measurement the system makes."""
import copy
import json
import pathlib
import sys
import unittest

import numpy as np

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from engine import growth, value  # noqa: E402
from engine.common import HORIZON, load_config  # noqa: E402

CFG = load_config()
EXAMPLES = ROOT / "engine" / "examples"
KE = CFG["valuation"]["risk_free_rate"] + CFG["valuation"]["beta"] * CFG["valuation"]["equity_risk_premium"]

TWO = {"type": "growth", "ticker": "TST", "price": 10.0, "price_date": "2026-12-01", "shares_mn": 100.0,
       "net_debt_mn": 0.0, "revenue0_mn": 1000.0, "fcf0_mn": 100.0,
       "scenarios": {"Bad": {"prob": 0.5, "growth_y1": 0.0, "growth_y3": 0.0, "margin_y3": 0.05, "multiple_y3": 8,
                             "share_change": 0.0},
                     "Strong": {"prob": 0.5, "growth_y1": 0.1, "growth_y3": 0.1, "margin_y3": 0.15, "multiple_y3": 16,
                                "share_change": 0.0}}}


def cfg_with(**mc):
    c = copy.deepcopy(CFG)
    c["monte_carlo"].update(mc)
    return c


class CostOfEquity(unittest.TestCase):
    def test_default_and_model_overrides(self):
        ke, parts = value.cost_of_equity(TWO, CFG)
        self.assertAlmostEqual(ke, KE)
        ke2, parts2 = value.cost_of_equity(dict(TWO, beta=1.5, premiums={"governance": 0.02, "size": 0.01}), CFG)
        self.assertAlmostEqual(ke2, CFG["valuation"]["risk_free_rate"] + 1.5 * 0.05 + 0.03)
        self.assertEqual(parts2["premium_governance"], 0.02)


class FairValueByHand(unittest.TestCase):
    def test_fair_value_is_the_3_year_value_discounted_at_ke(self):
        sc, rows = growth.project(TWO)
        table = {r["scenario"]: r for r in value.scenario_table(TWO, CFG)}
        for name in ("Bad", "Strong"):
            v3 = sc[name]["price"] + sc[name]["divs"]
            self.assertAlmostEqual(table[name]["value_y3"], v3)
            self.assertAlmostEqual(table[name]["fair_value"], v3 / (1 + KE) ** HORIZON)
        self.assertEqual([r["scenario"] for r in value.scenario_table(TWO, CFG)], ["Bad", "Strong"])   # bad first

    def test_dividends_count_in_the_3_year_value(self):
        c = dict(TWO, dividend_payout_of_fcf=0.5)
        sc, _ = growth.project(c)
        self.assertGreater(sc["Strong"]["divs"], 0)
        row = [r for r in value.scenario_table(c, CFG) if r["scenario"] == "Strong"][0]
        self.assertAlmostEqual(row["value_y3"], sc["Strong"]["price"] + sc["Strong"]["divs"])

    def test_adjustments_shift_every_fair_value_by_the_same_amount(self):
        a = value.simulate(TWO, CFG, n=500)
        b = value.simulate(dict(TWO, adjustments=[{"label": "haircut", "amount_mn": -50.0}]), CFG, n=500)
        for k in ("p10", "p50", "p90", "mean"):
            self.assertAlmostEqual(a["fair_value"][k] - b["fair_value"][k], 0.5)          # 50 / 100M shares

    def test_warrants_dilute_only_above_the_strike(self):
        c = dict(TWO, warrants={"count_mn": 20.0, "strike": 1000.0})
        self.assertEqual(value.scenario_table(c, CFG), value.scenario_table(TWO, CFG))     # never in the money
        low = dict(TWO, warrants={"count_mn": 20.0, "strike": 1.0})
        sc, rows = growth.project(TWO)
        p3, sh = sc["Strong"]["price"], [r for r in rows if r["scenario"] == "Strong"][-1]["shares_mn"]
        want = ((p3 * sh + 1.0 * 20.0) / (sh + 20.0) + sc["Strong"]["divs"]) / (1 + KE) ** HORIZON
        got = [r for r in value.scenario_table(low, CFG) if r["scenario"] == "Strong"][0]["fair_value"]
        self.assertAlmostEqual(got, want)

    def test_contingent_cost_uses_its_median_by_hand_and_its_spread_in_the_simulation(self):
        c = dict(TWO, contingent={"median_mn": 10.0, "p95_mn": 40.0, "label": "test"})
        base = value.scenario_table(TWO, CFG)[0]["fair_value"]
        self.assertAlmostEqual(value.scenario_table(c, CFG)[0]["fair_value"], base - 0.1)
        s = value.simulate(c, CFG, n=2000)
        self.assertIn("contingent cost", s["drivers"])
        self.assertLess(s["drivers"]["contingent cost"], 0)


class CashAtFace(unittest.TestCase):
    """v3.2 (2026-12-03): today's net cash counts at face value, not discounted for 3 years at the cost of equity."""

    def test_a_dollar_of_cash_today_adds_a_dollar_of_fair_value(self):
        rich = dict(TWO, net_debt_mn=-100.0)                                # $1.00 a share of net cash (100M shares)
        on, off = cfg_with(), copy.deepcopy(CFG)
        off["valuation"]["cash_at_face"] = False
        on["valuation"]["cash_at_face"] = True
        gain = lambda cfg: (value.scenario_table(rich, cfg)[0]["fair_value"] - value.scenario_table(TWO, cfg)[0]["fair_value"])
        self.assertAlmostEqual(gain(on), 1.0, places=6)                     # fails under v3.1: about 0.75 at Ke 10.06%
        self.assertAlmostEqual(gain(off), 1 / (1 + KE) ** 3, places=6)
        self.assertEqual(value.cash_at_face_per_share(dict(TWO, type="financial", net_debt_mn=-100.0), on), 0.0)


class MonteCarlo(unittest.TestCase):
    def test_same_seed_same_answer_and_a_new_seed_differs(self):
        a, b = value.simulate(TWO, CFG, n=800), value.simulate(TWO, CFG, n=800)
        self.assertEqual(json.dumps(value._r(a)), json.dumps(value._r(b)))
        self.assertNotEqual(value.simulate(TWO, CFG, n=800, seed=7)["fair_value"]["p50"], a["fair_value"]["p50"])

    def test_the_ladder_puts_each_scenario_in_the_middle_of_its_band(self):
        order, lad = value.ladder(TWO, CFG)
        self.assertEqual(order, ["Bad", "Strong"])
        pos, vals = lad["multiple_y3"]
        self.assertEqual(pos, [0.25, 0.75])
        self.assertEqual(vals, [8.0, 16.0])
        self.assertEqual(float(np.interp(0.5, pos, vals)), 12.0)          # halfway between the two
        self.assertEqual(float(np.interp(0.05, pos, vals)), 8.0)          # clamped at the Bad case
        self.assertEqual(float(value.on_ladder([0.05], pos, vals, "clamp")[0]), 8.0)   # v3 behaviour kept as an option

    def test_extended_tails_average_each_end_band_to_its_scenario(self):
        # v3.1 (2026-12-03): past the end midpoints the neighbouring slope continues, so the Bad band [0, 0.5) averages
        # to Bad (8) instead of sitting above it; the worst draws are worse than Bad. Fails under the v3 clamp (mean 9.0).
        order, lad = value.ladder(TWO, CFG)
        pos, vals = lad["multiple_y3"]
        u = (np.arange(100000) + 0.5) / 100000
        x = value.on_ladder(u, pos, vals, "extend")
        self.assertAlmostEqual(float(x[u < 0.5].mean()), 8.0, places=3)
        self.assertAlmostEqual(float(x[u > 0.5].mean()), 16.0, places=3)
        self.assertLess(float(x.min()), 8.0)
        self.assertGreaterEqual(float(value.on_ladder([0.0], [0.25, 0.75], [1.0, 9.0], "extend")[0]), 0.0)  # floored at 0

    def test_extended_tails_widen_the_downside(self):
        a = value.simulate(TWO, cfg_with(tails="clamp", input_correlation_spread=0.0), n=4000)
        b = value.simulate(TWO, cfg_with(tails="extend", input_correlation_spread=0.0), n=4000)
        self.assertLess(b["fair_value"]["p10"], a["fair_value"]["p10"])
        self.assertGreater(b["fair_value"]["p90"], a["fair_value"]["p90"])

    def test_correlation_drawn_per_path_sits_between_the_ends(self):
        s = value.simulate(dict(TWO, price=12.0), CFG, n=4000)
        lo, hi = sorted(s["correlation_check"]["p_undervalued"].values())
        self.assertTrue(lo <= s["p_undervalued"] <= hi)
        self.assertEqual(s["monte_carlo"]["input_correlation_spread"], CFG["monte_carlo"]["input_correlation_spread"])
        fixed = value.simulate(dict(TWO, input_correlation=0.6), CFG, n=500)  # a model's own correlation fixes it
        self.assertEqual(fixed["monte_carlo"]["input_correlation_spread"], 0.0)

    def test_full_correlation_reproduces_the_scenarios_at_the_ends(self):
        s = value.simulate(TWO, cfg_with(input_correlation=1.0, input_correlation_spread=0.0, tails="clamp"), n=4000)
        bad, strong = (r["fair_value"] for r in s["scenarios"])
        self.assertAlmostEqual(s["fair_value"]["p10"], bad, places=6)     # the lowest quarter sits on the Bad case
        self.assertAlmostEqual(s["fair_value"]["p90"], strong, places=6)
        self.assertTrue(bad < s["fair_value"]["p50"] < strong)

    def test_verdicts_follow_the_probability(self):
        cheap = value.simulate(dict(TWO, price=1.0), CFG, n=500)
        dear = value.simulate(dict(TWO, price=1000.0), CFG, n=500)
        # v3.1: the extended Bad tail of this two-scenario toy reaches a 0% margin, so a few paths are worth ~0
        self.assertEqual(cheap["verdict"], "UNDERVALUED")
        self.assertGreaterEqual(cheap["p_undervalued"], 0.98)
        self.assertEqual((dear["p_undervalued"], dear["verdict"]), (0.0, "OVERVALUED"))
        mid = value.simulate(dict(TWO, price=value.simulate(TWO, CFG, n=500)["fair_value"]["p50"]), CFG, n=500)
        self.assertEqual(mid["verdict"], "FAIRLY VALUED")

    def test_fx_shock_widens_the_range_without_moving_the_scenarios(self):
        a, b = value.simulate(TWO, CFG, n=2000), value.simulate(dict(TWO, fx_vol=0.10), CFG, n=2000)
        self.assertGreater(b["fair_value"]["p90"] - b["fair_value"]["p10"], a["fair_value"]["p90"] - a["fair_value"]["p10"])
        self.assertEqual(a["scenarios"], b["scenarios"])

    def test_biotech_samples_its_discrete_outcomes(self):
        c = json.loads((EXAMPLES / "biotech-example.json").read_text())
        s = value.simulate(c, CFG, n=5000)
        want = sum(r["prob"] for r in s["scenarios"] if r["fair_value"] > c["price"])
        self.assertAlmostEqual(s["p_undervalued"], want, delta=0.03)

    def test_every_example_and_every_covered_model_runs(self):
        for p in sorted(EXAMPLES.glob("*.json")) + sorted((ROOT / "coverage").glob("*/model.json")):
            with self.subTest(p.parent.name + "/" + p.name):
                s = value.simulate(json.loads(p.read_text()), CFG, n=200)
                self.assertIn(s["verdict"], ("UNDERVALUED", "FAIRLY VALUED", "OVERVALUED"))
                f = s["fair_value"]
                self.assertTrue(f["p10"] <= f["p50"] <= f["p90"])

    def test_card_states_the_answer(self):
        s = value.simulate(TWO, CFG, n=300)
        text = value.card(s, TWO)
        for want in (s["verdict"], f"${s['fair_value']['p50']:.2f}", f"{s['p_undervalued']:.0%}", "Bad", "Strong"):
            self.assertIn(want, text)


class CorrelationCheck(unittest.TestCase):
    """Every card shows the chance at input correlation 0 and 1 (same seed and shocks), and whether the verdict holds."""

    def test_the_ends_equal_a_run_at_that_correlation(self):
        for rho in (0, 1):
            with self.subTest(rho=rho):
                s = value.simulate(dict(TWO, input_correlation=rho), CFG, n=2000)
                self.assertEqual(s["correlation_check"]["p_undervalued"][str(rho)], s["p_undervalued"])

    def test_the_verdict_holds_only_when_both_ends_agree(self):
        far = value.simulate(dict(TWO, price=1.0), CFG, n=1000)          # far below every fair value
        self.assertTrue(far["correlation_check"]["verdict_holds"])
        self.assertIn("the verdict holds", value.card(far, TWO))
        # find a price where the ends disagree: the chance at correlation 1 vs 0 differs in the tails
        s = value.simulate(TWO, CFG, n=2000)
        lo, hi = s["fair_value"]["p10"], s["fair_value"]["p90"]
        prices = np.linspace(lo, hi, 25)
        shaky = [p for p in prices if not value.simulate(dict(TWO, price=float(p)), CFG, n=2000)
                 ["correlation_check"]["verdict_holds"]]
        self.assertTrue(shaky, "some price inside the range should make the verdict rest on the correlation")
        t = value.simulate(dict(TWO, price=float(shaky[0])), CFG, n=2000)
        self.assertIn("rests on the correlation judgment", value.card(t, TWO))

    def test_biotech_has_no_correlation_check(self):
        c = json.loads((EXAMPLES / "biotech-example.json").read_text())
        s = value.simulate(c, CFG, n=500)
        self.assertIsNone(s["correlation_check"])
        self.assertNotIn("correlation 0", value.card(s, c))


if __name__ == "__main__":
    unittest.main()
