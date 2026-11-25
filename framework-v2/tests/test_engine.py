"""Checks the maths against answers worked out by hand. Run: python3 -m unittest discover tests"""
import json
import math
import pathlib
import unittest

from engine import biotech, earnings, financials, growth
from engine.__main__ import run
from engine.common import summarize

EXAMPLES = pathlib.Path(__file__).resolve().parent.parent / "engine" / "examples"


class Summary(unittest.TestCase):
    def test_certain_outcome(self):
        r = summarize(100, {"only": {"prob": 1.0, "price": 133.1}})
        self.assertAlmostEqual(r["expected_return_per_year"], 0.10, places=6)
        self.assertAlmostEqual(r["compounded_return_per_year"], 0.10, places=6)
        self.assertAlmostEqual(r["buy_below"], 133.1 / 1.15 ** 3, places=6)
        self.assertEqual(r["chance_of_loss"], 0)

    def test_losses_pull_compounded_return_below_average(self):
        r = summarize(100, {"up": {"prob": 0.5, "price": 200}, "down": {"prob": 0.5, "price": 50}})
        self.assertAlmostEqual(r["expected_return_per_year"], 1.25 ** (1 / 3) - 1, places=6)
        self.assertAlmostEqual(r["compounded_return_per_year"], 0.0, places=6)
        self.assertEqual(r["worst_scenario"], "down")
        self.assertAlmostEqual(r["chance_of_loss"], 0.5)

    def test_dividends_count(self):
        r = summarize(100, {"only": {"prob": 1.0, "price": 100, "divs": 10}})
        self.assertAlmostEqual(r["expected_value_at_horizon"], 110)

    def test_probabilities_must_sum_to_one(self):
        with self.assertRaises(ValueError):
            summarize(100, {"a": {"prob": 0.6, "price": 1}, "b": {"prob": 0.6, "price": 1}})


class Growth(unittest.TestCase):
    def test_flat_company_keeps_price(self):
        c = {"price": 10.0, "shares_mn": 100, "net_debt_mn": 0, "revenue0_mn": 100, "fcf0_mn": 50,
             "scenarios": {"flat": {"prob": 1.0, "growth_y1": 0, "growth_y3": 0, "margin_y3": 0.5,
                                    "multiple_y3": 20, "share_change": 0}}}
        scen, rows = growth.project(c)
        self.assertAlmostEqual(scen["flat"]["price"], 10.0, places=9)  # 50 x 20 / 100
        self.assertEqual(len(rows), 3)

    def test_implied_growth_round_trip(self):
        g = growth.implied_growth(ev=1000, fcf0=40, rate=0.10)
        v, f = 0, 40
        for t in range(1, 11):
            f *= 1 + g
            v += f / 1.1 ** t
        v += f * 1.03 / 0.07 / 1.1 ** 10
        self.assertAlmostEqual(v, 1000, places=3)


class Financial(unittest.TestCase):
    def test_book_grows_by_retained_earnings(self):
        c = {"price": 10.0, "tangible_book_per_share": 10.0, "payout_ratio": 0.5,
             "scenarios": {"s": {"prob": 1.0, "roe_y1": 0.10, "roe_y3": 0.10, "price_to_book_y3": 1.0}}}
        scen, _ = financials.project(c)
        self.assertAlmostEqual(scen["s"]["price"], 10 * 1.05 ** 3, places=9)
        self.assertAlmostEqual(scen["s"]["divs"], 0.5 * (1 + 1.05 + 1.05 ** 2), places=9)

    def test_fair_price_to_book(self):
        self.assertAlmostEqual(financials.fair_price_to_book(0.15, 0.10, 0.05), 2.0)


class Biotech(unittest.TestCase):
    def test_approval_chances_multiply_pass_rates(self):
        self.assertAlmostEqual(biotech.CHANCE_OF_APPROVAL["phase2"], 0.289 * 0.578 * 0.906, places=9)
        self.assertAlmostEqual(biotech.CHANCE_OF_APPROVAL["phase1"], 0.079, places=3)

    def test_catalyst_tree(self):
        c = {"price": 10.0, "shares_mn": 100, "cash_mn": 300, "burn_per_year_mn": 100,
             "drugs": [{"name": "A", "stage": "phase3", "peak_sales_mn": 1000, "years_to_approval": 3}],
             "catalyst": {"drug": "A"}}
        scen, facts = biotech.project(c)
        fail, win = scen["fail / Base"], scen["success / Base"]
        self.assertAlmostEqual(fail["price"], 0.0)                      # cash fully burned
        self.assertAlmostEqual(win["price"], 1000 * 3 * 0.906 / 100)   # filed, approval due now
        self.assertAlmostEqual(win["prob"], 0.578)
        self.assertFalse(facts["needs_cash_before_horizon"])

    def test_flags_cash_shortfall(self):
        c = {"price": 5.0, "shares_mn": 10, "cash_mn": 100, "burn_per_year_mn": 100,
             "drugs": [{"name": "A", "stage": "phase1", "peak_sales_mn": 500, "years_to_approval": 7}],
             "catalyst": {"drug": "A"}}
        _, facts = biotech.project(c)
        self.assertTrue(facts["needs_cash_before_horizon"])


class Earnings(unittest.TestCase):
    def test_surprise_score(self):
        eps = [1, 1, 1, 1, 1.1, 1.0, 1.2, 1.0, 1.5]
        gaps = [0.1, 0.0, 0.2, 0.0, 0.4]   # each quarter minus the same quarter a year earlier
        expected = 0.4 / __import__("statistics").stdev(gaps[:-1])
        self.assertAlmostEqual(earnings.surprise_score(eps), expected)

    def test_implied_move(self):
        self.assertAlmostEqual(earnings.implied_move(100, 5, 5), 0.08)


class Examples(unittest.TestCase):
    def test_all_examples_run(self):
        for f in EXAMPLES.glob("*.json"):
            with self.subTest(f.name):
                _, _, r = run(json.loads(f.read_text()))
                self.assertTrue(math.isfinite(r["expected_return_per_year"]))


if __name__ == "__main__":
    unittest.main()
