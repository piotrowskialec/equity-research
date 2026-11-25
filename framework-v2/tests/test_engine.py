"""Checks the maths against answers worked out by hand. Run: python3 -m unittest discover tests"""
import json
import math
import pathlib
import unittest

from engine import biotech, earnings, financials, growth
from engine.__main__ import run
from datetime import date

from engine.common import decide, load_config, summarize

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
        # 50 x 20 / 100 = 10 from the business, plus 3 years x 50 of kept cash / 100 shares = 1.5.
        self.assertAlmostEqual(scen["flat"]["price"], 11.5, places=9)
        self.assertEqual(len(rows), 3)

    def test_buyback_at_modelled_price_is_value_neutral(self):
        base = {"price": 10.0, "shares_mn": 100, "net_debt_mn": 0, "revenue0_mn": 100, "fcf0_mn": 50,
                "scenarios": {"s": {"prob": 1.0, "growth_y1": 0, "growth_y3": 0, "margin_y3": 0.5,
                                    "multiple_y3": 20, "share_change": 0}}}
        bought = json.loads(json.dumps(base))
        bought["scenarios"]["s"]["share_change"] = -0.05
        p0 = growth.project(base)[0]["s"]["price"]
        p1, rows = growth.project(bought)
        # Year 1 identical: buying at the modelled price neither creates nor destroys value that year.
        self.assertAlmostEqual(rows[0]["price"], growth.project(base)[1][0]["price"], places=6)
        # Later years differ only a little (cash spent at 20x, earning nothing here).
        self.assertLess(abs(p1["s"]["price"] - p0) / p0, 0.02)
        self.assertLess(rows[-1]["shares_mn"], 100)

    def test_loss_year_burns_cash(self):
        c = {"price": 10.0, "shares_mn": 10, "net_debt_mn": 0, "revenue0_mn": 100, "fcf0_mn": -10,
             "scenarios": {"s": {"prob": 1.0, "growth_y1": 0, "growth_y3": 0, "margin_y3": -0.1,
                                 "multiple_y3": 10, "share_change": 0}}}
        _, rows = growth.project(c)
        self.assertAlmostEqual(rows[-1]["net_debt_mn"], 30.0, places=6)

    def test_implied_growth_round_trip(self):
        g = growth.implied_growth(ev=1000, fcf0=40, rate=0.10)
        v, f = 0, 40
        for t in range(1, 11):
            f *= 1 + g
            v += f / 1.1 ** t
        v += f * 1.03 / 0.07 / 1.1 ** 10
        self.assertAlmostEqual(v, 1000, places=3)

    def test_growth_dividends_from_fcf(self):
        # Flat revenue 1000, margin 10%, 10 shares, 50% payout: 5 per share a year, 15 over 3 years.
        c = {"price": 100.0, "shares_mn": 10, "net_debt_mn": 0, "revenue0_mn": 1000, "fcf0_mn": 100,
             "dividend_payout_of_fcf": 0.5,
             "scenarios": {"s": {"prob": 1.0, "growth_y1": 0.0, "growth_y3": 0.0, "margin_y3": 0.10,
                                 "multiple_y3": 10, "share_change": 0}}}
        scen, _ = growth.project(c)
        self.assertAlmostEqual(scen["s"]["divs"], 15.0, places=9)
        # The other half (50 a year) stays as cash: 150 / 10 shares = 15 on top of 100.
        self.assertAlmostEqual(scen["s"]["price"], 115.0, places=9)


class Financial(unittest.TestCase):
    def test_book_grows_by_retained_earnings(self):
        c = {"price": 10.0, "tangible_book_per_share": 10.0, "payout_ratio": 0.5,
             "scenarios": {"s": {"prob": 1.0, "roe_y1": 0.10, "roe_y3": 0.10, "price_to_book_y3": 1.0}}}
        scen, _ = financials.project(c)
        self.assertAlmostEqual(scen["s"]["price"], 10 * 1.05 ** 3, places=9)
        self.assertAlmostEqual(scen["s"]["divs"], 0.5 * (1 + 1.05 + 1.05 ** 2), places=9)

    def test_buyback_at_book_leaves_book_per_share_unchanged(self):
        # ROE 0, P/B 1 throughout: a 5% buyback at book must not change book per share.
        c = {"price": 10.0, "tangible_book_per_share": 10.0, "payout_ratio": 0.0,
             "scenarios": {"s": {"prob": 1.0, "roe_y1": 0.0, "roe_y3": 0.0, "price_to_book_y3": 1.0,
                                 "share_change": -0.05}}}
        scen, rows = financials.project(c)
        self.assertAlmostEqual(rows[-1]["tangible_book"], 10.0, places=2)

    def test_buyback_above_book_shrinks_book_per_share(self):
        # P/B 3 throughout, ROE 0, 10% buyback in year 1: book per share = (10 - 0.1*30) / 0.9.
        c = {"price": 30.0, "tangible_book_per_share": 10.0, "payout_ratio": 0.0,
             "scenarios": {"s": {"prob": 1.0, "roe_y1": 0.0, "roe_y3": 0.0, "price_to_book_y3": 3.0,
                                 "share_change": -0.10}}}
        _, rows = financials.project(c)
        self.assertAlmostEqual(rows[0]["tangible_book"], (10 - 3.0) / 0.9, places=2)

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
        # A straddle pays |S_T - K|, so its price is the average absolute move: 10 / 100.
        self.assertAlmostEqual(earnings.implied_move(100, 5, 5), 0.10)
        self.assertAlmostEqual(earnings.one_sd_move(100, 5, 5), 0.10 / math.sqrt(2 / math.pi))

    def test_straddle_matches_normal_average_move(self):
        # Check against simulation: for normal moves with sd 10, a straddle is worth E|move| = 7.98.
        import random
        random.seed(1)
        n = 200000
        avg = sum(abs(random.gauss(0, 10)) for _ in range(n)) / n
        self.assertAlmostEqual(earnings.one_sd_move(100, avg / 2, avg / 2), 0.10, places=3)


class AuditFixes(unittest.TestCase):
    """One test per defect found in the 2026-11-25 engine audit (docs/lessons-learned.md)."""

    def test_loss_year_pays_no_dividend(self):
        c = {"price": 10.0, "tangible_book_per_share": 10.0, "payout_ratio": 0.5,
             "scenarios": {"s": {"prob": 1.0, "roe_y1": -0.2, "roe_y3": -0.2, "price_to_book_y3": 1.0}}}
        scen, rows = financials.project(c)
        self.assertEqual(scen["s"]["divs"], 0.0)
        self.assertAlmostEqual(rows[0]["tangible_book"], 8.0, places=6)

    def test_biotech_cash_shortfall_reduces_value(self):
        c = {"price": 10.0, "shares_mn": 10, "cash_mn": 50, "burn_per_year_mn": 100,
             "drugs": [{"name": "A", "stage": "phase3", "peak_sales_mn": 500, "years_to_approval": 3}],
             "catalyst": {"drug": "A", "date": "2027-06-01"}}
        scen, facts = biotech.project(c)
        # (-250 cash + 500 x 3 x 0.906 pipeline) / 10 shares
        self.assertAlmostEqual(scen["success / Base"]["price"], (-250 + 1359) / 10, places=6)
        self.assertEqual(scen["fail / Base"]["price"], 0.0)
        self.assertTrue(any(w.startswith("CRITICAL") for w in biotech.warnings(c, scen, facts)))

    def test_biotech_tree_averages_to_unconditional_value(self):
        for chance in (None, 0.05, 0.12):
            d = {"name": "A", "stage": "phase2", "peak_sales_mn": 1000, "years_to_approval": 5}
            if chance:
                d["chance"] = chance
            c = {"price": 10.0, "shares_mn": 100, "cash_mn": 0, "burn_per_year_mn": 0,
                 "drugs": [d], "catalyst": {"drug": "A", "date": "2027-06-01"}}
            scen, _ = biotech.project(c)
            tree = sum(s["prob"] * s["price"] for s in scen.values()) * 100
            with self.subTest(chance=chance):
                self.assertAlmostEqual(tree, biotech.drug_value(d, 0.12, 3), places=6)

    def test_lower_evidence_chance_lowers_value(self):
        def value(chance):
            d = {"name": "A", "stage": "phase2", "peak_sales_mn": 1000, "years_to_approval": 5, "chance": chance}
            c = {"price": 10.0, "shares_mn": 100, "cash_mn": 0, "burn_per_year_mn": 0,
                 "drugs": [d], "catalyst": {"drug": "A", "date": "2027-06-01"}}
            return sum(s["prob"] * s["price"] for s in biotech.project(c)[0].values())
        self.assertLess(value(0.05), value(0.151))

    def test_development_cost_after_year3_is_subtracted(self):
        d = {"name": "A", "stage": "phase2", "peak_sales_mn": 1000, "years_to_approval": 5, "cost_after_year3_mn": 200}
        self.assertAlmostEqual(biotech.drug_value(d, 0.12, 3),
                               biotech.drug_value(dict(d, cost_after_year3_mn=0), 0.12, 3) - 200, places=9)

    def test_negative_probability_rejected(self):
        with self.assertRaises(ValueError):
            summarize(10, {"a": {"prob": 1.2, "price": 20}, "b": {"prob": -0.2, "price": 1}})

    def test_negative_year3_fcf_is_flagged_not_priced(self):
        c = {"price": 10.0, "shares_mn": 10, "net_debt_mn": -50, "revenue0_mn": 100, "fcf0_mn": -5,
             "scenarios": {"s": {"prob": 1.0, "growth_y1": 0.3, "growth_y3": 0.3, "margin_y3": -0.02, "multiple_y3": 30}}}
        scen, rows = growth.project(c)
        self.assertGreaterEqual(scen["s"]["price"], 0.0)
        self.assertTrue(any(w.startswith("CRITICAL") for w in growth.warnings(c, scen, rows)))


class Decision(unittest.TestCase):
    CFG = load_config()
    TODAY = date(2026, 11, 25)

    def model(self, **kw):
        c = {"type": "growth", "price": 10.0, "price_date": "2026-11-24", "worst_drawdown_2y": -0.30,
             "next_event_date": "2027-02-20"}
        c.update(kw)
        return c

    def test_long_shot_is_not_a_buy(self):
        # 20% chance of 9x, 80% chance of -90%: average 23%/yr, compounded -37%/yr.
        r = summarize(10, {"win": {"prob": 0.2, "price": 90}, "lose": {"prob": 0.8, "price": 1}})
        d = decide(self.model(), r, [], self.CFG, self.TODAY)
        self.assertLess(10, r["buy_below"])
        self.assertEqual(d["rating"], "WATCH")
        self.assertFalse(dict((n, ok) for n, ok, _ in d["gates"])["compounded return high enough"])

    def test_all_gates_pass_gives_buy(self):
        r = summarize(10, {"bad": {"prob": 0.2, "price": 6}, "good": {"prob": 0.8, "price": 20}})
        d = decide(self.model(worst_drawdown_2y=-0.35), r, [], self.CFG, self.TODAY)
        self.assertEqual(d["rating"], "BUY")
        self.assertEqual(d["max_size"], self.CFG["limits"]["max_per_company"])

    def test_each_gate_can_block(self):
        r = summarize(10, {"bad": {"prob": 0.2, "price": 6}, "good": {"prob": 0.8, "price": 20}})
        cases = {
            "stale price": (self.model(price_date="2026-09-01"), []),
            "missing drawdown": (self.model(worst_drawdown_2y=None), []),
            "soft bad case": (self.model(worst_drawdown_2y=-0.60), []),
            "critical warning": (self.model(), ["CRITICAL: test"]),
            "analyst hold": (self.model(hold_reason="sum-of-parts check not done"), []),
            "near event, no implied move": (self.model(next_event_date="2026-12-05"), []),
            "missing event date": (self.model(next_event_date=None), []),
        }
        for label, (c, w) in cases.items():
            with self.subTest(label):
                self.assertEqual(decide(c, r, w, self.CFG, self.TODAY)["rating"], "WATCH")

    def test_single_event_size_limit(self):
        r = summarize(10, {"bad": {"prob": 0.2, "price": 6}, "good": {"prob": 0.8, "price": 20}})
        d = decide(self.model(type="biotech"), r, [], self.CFG, self.TODAY)
        self.assertEqual(d["max_size"], self.CFG["limits"]["max_per_single_event_company"])

    def test_targets_cannot_be_overridden_in_a_model_file(self):
        c = json.loads((EXAMPLES / "growth-example.json").read_text())
        c["buy_return"] = 0.05
        with self.assertRaises(ValueError):
            run(c)


class SkillAudit(unittest.TestCase):
    """Rules added in the 2026-11-25 valuation-3y audit."""
    CFG = load_config()
    TODAY = date(2026, 11, 25)

    def test_near_event_passes_once_implied_move_recorded(self):
        r = summarize(10, {"bad": {"prob": 0.2, "price": 6}, "good": {"prob": 0.8, "price": 20}})
        c = {"type": "growth", "price": 10.0, "price_date": "2026-11-24", "worst_drawdown_2y": -0.35,
             "next_event_date": "2026-12-05", "implied_move": 0.09}
        self.assertEqual(decide(c, r, [], self.CFG, self.TODAY)["rating"], "BUY")

    def test_missing_payout_ratio_is_critical(self):
        c = json.loads((EXAMPLES / "financial-example.json").read_text())
        del c["payout_ratio"]
        scen, rows = financials.project(c)
        self.assertTrue(any(w.startswith("CRITICAL") for w in financials.warnings(c, scen, rows)))

    def test_multiples_20pct_lower_is_computed_and_worse(self):
        for f in EXAMPLES.glob("*.json"):
            with self.subTest(f.name):
                _, _, r = run(json.loads(f.read_text()))
                m = r["multiples_20pct_lower"]
                self.assertLessEqual(m["expected_return_per_year"], r["expected_return_per_year"] + 1e-12)
                self.assertLessEqual(m["buy_below"], r["buy_below"] + 1e-9)

    def test_biotech_defaults_come_from_config(self):
        d = self.CFG["biotech_defaults"]
        self.assertEqual({k: v for k, v in biotech.PASS_RATE.items() if k != "approved"}, d["pass_rate"])
        self.assertEqual(biotech.DEFAULT_DISCOUNT_RATE, d["discount_rate"])
        self.assertEqual(biotech.DEFAULT_SALES_MULTIPLE, d["sales_multiple"])


class MsftRunLessons(unittest.TestCase):
    """Added 2026-11-25 after the first valuation-3y run (MSFT)."""
    BASE = {"type": "growth", "ticker": "T", "price": 10.0, "shares_mn": 100, "net_debt_mn": 0,
            "revenue0_mn": 100, "fcf0_mn": 10,
            "scenarios": {"Expected": {"prob": 1.0, "growth_y1": 0.1, "growth_y3": 0.1, "margin_y3": 0.1,
                                       "multiple_y3": 10, "share_change": -0.01}}}

    def _ret(self, c):
        s = growth.project(c)[0]["Expected"]
        return ((s["price"] + s["divs"]) / c["price"]) ** (1 / 3) - 1

    def test_needed_margin_gives_the_target_return(self):
        m = growth.needed_for_return(self.BASE, 0.15, key="margin_y3")
        c = json.loads(json.dumps(self.BASE)); c["scenarios"]["Expected"]["margin_y3"] = m
        self.assertAlmostEqual(self._ret(c), 0.15, places=6)

    def test_needed_multiple_gives_the_target_return(self):
        x = growth.needed_for_return(self.BASE, 0.15, key="multiple_y3", hi=200.0)
        c = json.loads(json.dumps(self.BASE)); c["scenarios"]["Expected"]["multiple_y3"] = x
        self.assertAlmostEqual(self._ret(c), 0.15, places=6)

    def test_unreachable_target_is_none(self):
        self.assertIsNone(growth.needed_for_return(self.BASE, 5.0, key="margin_y3"))

    def test_engine_reports_what_expected_path_needs(self):
        c = {**self.BASE, "price_date": "2026-11-24", "worst_drawdown_2y": -0.3,
             "next_event_date": "2027-02-01", "next_event_basis": "test", "single_event": False,
             "scenarios": {k: {**self.BASE["scenarios"]["Expected"], "prob": p}
                           for k, p in (("Bad", .2), ("Weak", .2), ("Expected", .4), ("Strong", .2))}}
        _, _, r = run(c, today="2026-11-25")
        self.assertEqual(r["expected_path_needs"]["target"], load_config()["targets"]["buy_return_per_year"])
        self.assertGreater(r["expected_path_needs"]["margin_y3"], 0)

    def test_report_numbers_trace_to_sources(self):
        import sys
        sys.path.insert(0, str(EXAMPLES.parent.parent / "tools"))
        import check_report
        nums = [raw for *_, raw in check_report.numbers(
            "Price $496.13 on 2026-11-24, FY2025 growth +14.9%, 3 years, [link](https://x.com/a1.5)")]
        self.assertEqual(nums, ["$496.13", "+14.9%"])
        corpus = check_report.corpus_values(["FCF 26748", "margin 0.452"], {}, "")
        self.assertTrue(check_report.traced(26.7, 1, corpus, "bn"))  # $bn from $M
        self.assertTrue(check_report.traced(45.2, 1, corpus, "%"))   # percent from decimal
        self.assertFalse(check_report.traced(46, 0, corpus, "%"))    # the MSFT "about 46%" slip
        self.assertFalse(check_report.traced(45.2, 1, corpus, "x"))  # a decimal is not a multiple
        folder = EXAMPLES.parent.parent / "coverage" / "MSFT"
        if folder.exists():
            self.assertEqual(check_report.check(folder)[1], [])


class Examples(unittest.TestCase):
    def test_all_examples_run(self):
        for f in EXAMPLES.glob("*.json"):
            with self.subTest(f.name):
                _, _, r = run(json.loads(f.read_text()))
                self.assertTrue(math.isfinite(r["expected_return_per_year"]))


if __name__ == "__main__":
    unittest.main()
