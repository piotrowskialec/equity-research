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


def engine_examples():
    """Every engine model example. sotp-*.json is read by tools/sotp_check.py, not the engine (added 2026-11-28)."""
    return [f for f in sorted(EXAMPLES.glob("*.json")) if not f.name.startswith("sotp-")]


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
             "drawdown_since": "2021-11-24", "next_event_date": "2027-02-20"}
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
            "drawdown on 2 years only": (self.model(drawdown_since="2024-11-25"), []),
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
             "drawdown_since": "2021-11-24", "next_event_date": "2026-12-05", "implied_move": 0.09}
        self.assertEqual(decide(c, r, [], self.CFG, self.TODAY)["rating"], "BUY")

    def test_missing_payout_ratio_is_critical(self):
        c = json.loads((EXAMPLES / "financial-example.json").read_text())
        del c["payout_ratio"]
        scen, rows = financials.project(c)
        self.assertTrue(any(w.startswith("CRITICAL") for w in financials.warnings(c, scen, rows)))

    def test_multiples_20pct_lower_is_computed_and_worse(self):
        for f in engine_examples():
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


class CodeFixes20261125(unittest.TestCase):
    """Fixes from the 2026-11-25 runs: string dates, drawdown history, CSV rows, coverage checks."""
    TOOLS = EXAMPLES.parent.parent / "tools"

    def _model(self, **kw):
        c = json.loads((EXAMPLES / "financial-example.json").read_text())
        c.update(price_date="2026-11-24", next_event_date="2027-02-01", next_event_basis="t",
                 single_event=False, drawdown_since="2021-11-24", worst_drawdown_2y=-0.01)
        c.update(kw)
        return c

    def _gate(self, r, name):
        return next(ok for n, ok, _ in r["decision"]["gates"] if n == name)

    def test_string_today_is_accepted(self):
        _, _, r = run(self._model(), today="2026-11-25")
        self.assertTrue(self._gate(r, "price fresh"))

    def test_two_years_of_history_fails_the_drawdown_gate(self):
        _, _, r = run(self._model(drawdown_since="2024-11-25"), today="2026-11-25")
        self.assertFalse(self._gate(r, "bad case at least as bad as history"))
        _, _, r = run(self._model(), today="2026-11-25")
        self.assertTrue(self._gate(r, "bad case at least as bad as history"))

    def test_missing_drawdown_since_fails(self):
        c = self._model(); del c["drawdown_since"]
        _, _, r = run(c, today="2026-11-25")
        self.assertFalse(self._gate(r, "bad case at least as bad as history"))

    def test_young_listing_passes_with_full_history(self):
        c = self._model(drawdown_since="2024-06-03", listed_on="2024-06-01")
        _, _, r = run(c, today="2026-11-25")
        self.assertTrue(self._gate(r, "bad case at least as bad as history"))

    def _tools(self):
        import sys
        if str(self.TOOLS) not in sys.path:
            sys.path.insert(0, str(self.TOOLS))

    def test_worst_fall_respects_two_year_window(self):
        self._tools()
        import drawdown
        from datetime import date as d
        rows = [(d(2020, 1, 1), 100.0), (d(2021, 1, 1), 60.0), (d(2023, 6, 1), 30.0)]
        f, hd, _, ld, _ = drawdown.worst_fall(rows)
        self.assertAlmostEqual(f, -0.4)  # 100 -> 30 is more than 730 days apart, so 100 -> 60
        self.assertEqual((hd, ld), (d(2020, 1, 1), d(2021, 1, 1)))

    def test_csvrow_keeps_crlf_and_checks_columns(self):
        self._tools()
        import csvrow, tempfile, os
        with tempfile.TemporaryDirectory() as tmp:
            p = os.path.join(tmp, "x.csv")
            pathlib.Path(p).write_bytes(b"a,b\r\n1,2\r\n")
            csvrow.append(p, '3,"x, y"')
            self.assertEqual(pathlib.Path(p).read_bytes(), b'a,b\r\n1,2\r\n3,"x, y"\r\n')
            with self.assertRaises(ValueError):
                csvrow.append(p, "1,2,3")

    def test_watchlist_row_mismatch_is_reported(self):
        self._tools()
        import check_coverage
        c = self._model()
        _, _, r = run(c)
        good = ["T", r["decision"]["rating"], f"${c['price']:.2f} (2026-11-24)", f"${r['buy_below']:.2f}",
                f"${r['trim_above']:.2f}",
                f"{r['expected_return_per_year']:.1%} / {r['compounded_return_per_year']:.1%}",
                f"{r['worst_total_return']*100:.0f}%", "x"]
        self.assertEqual(check_coverage.check_watchlist_row("T", good, c, r), [])
        bad = list(good); bad[3] = "$1.00"
        self.assertTrue(check_coverage.check_watchlist_row("T", bad, c, r))

    def test_all_coverage_matches_engine(self):
        self._tools()
        import check_coverage
        watch = check_coverage.watchlist_rows((EXAMPLES.parent.parent / "portfolio" / "watchlist.md").read_text())
        for t in sorted(p.name for p in (EXAMPLES.parent.parent / "coverage").iterdir()
                        if (p / "model.json").exists()):
            with self.subTest(t):
                self.assertEqual(check_coverage.check(t, watch), [])

    def test_every_latest_report_traces(self):
        """Each folder's latest report must trace to the current model. Older reports are the record of
        what we said then (superseded by a dated update), so they are not held to today's engine."""
        self._tools()
        import check_report
        for folder in sorted(p for p in (EXAMPLES.parent.parent / "coverage").iterdir() if p.is_dir()):
            reports = sorted(folder.glob("report-*.md"))
            if reports:
                with self.subTest(folder.name):
                    self.assertEqual(check_report.check(folder, reports[-1])[1], [])

    def test_folder_without_report_is_not_a_crash(self):
        """A first-pass folder (model, no report) used to raise IndexError (found 2026-11-28 on ACGL, AX)."""
        self._tools()
        import contextlib
        import io
        import tempfile
        import check_report
        with tempfile.TemporaryDirectory() as d:
            buf = io.StringIO()
            with contextlib.redirect_stdout(buf):
                self.assertEqual(check_report.cli(["check_report.py", d]), 0)
            self.assertIn("no report", buf.getvalue())

    def test_report_path_alone_checks_that_report(self):
        """`check_report.py coverage/<T>/report-<date>.md` used to raise IndexError (2026-12-01, SBC brief):
        a report path alone now means that report in its folder, same result as the two-argument form."""
        self._tools()
        import contextlib
        import io
        import check_report
        folder = EXAMPLES.parent.parent / "coverage" / "GNTX"
        report = sorted(folder.glob("report-*.md"))[-1]
        outs = []
        for argv in (["check_report.py", str(report)], ["check_report.py", str(folder), str(report)]):
            buf = io.StringIO()
            with contextlib.redirect_stdout(buf):
                rc = check_report.cli(argv)
            outs.append((rc, buf.getvalue()))
        self.assertEqual(outs[0], outs[1])


class MarketDate(unittest.TestCase):
    """tools/market_date.py (added 2026-11-28): never a UTC future date, never a weekend."""

    def setUp(self):
        import sys
        tools = str(EXAMPLES.parent.parent / "tools")
        if tools not in sys.path:
            sys.path.insert(0, tools)
        import market_date
        self.md = market_date
        from datetime import timezone
        self.utc = timezone.utc

    def at(self, *utc):
        from datetime import datetime
        return self.md.market_date(datetime(*utc, tzinfo=self.utc))

    def test_utc_saturday_is_still_new_york_friday(self):
        # 2026-11-28 02:45 UTC = Friday 2026-11-27 21:45 New York: the 2026-11-27 scheduled run
        self.assertEqual(self.at(2026, 11, 28, 2, 45).isoformat(), "2026-11-27")

    def test_weekend_steps_back_to_friday(self):
        self.assertEqual(self.at(2026, 11, 28, 18, 0).isoformat(), "2026-11-27")   # Saturday afternoon NY
        self.assertEqual(self.at(2026, 11, 30, 3, 0).isoformat(), "2026-11-27")    # Sunday night NY

    def test_before_the_close_uses_the_previous_session(self):
        self.assertEqual(self.at(2026, 11, 30, 15, 0).isoformat(), "2026-11-27")   # Monday 10:00 NY
        self.assertEqual(self.at(2026, 11, 30, 21, 30).isoformat(), "2026-11-30")  # Monday 16:30 NY

    def test_never_after_new_york_date_or_on_a_weekend(self):
        from datetime import datetime, timedelta
        t = datetime(2026, 1, 1, tzinfo=self.utc)
        for _ in range(24 * 100):                    # every hour for 100 days, across the 2026-03-08 DST change
            d = self.md.market_date(t)
            self.assertLess(d.weekday(), 5)
            self.assertLessEqual(d, t.astimezone(self.md.NY).date())
            t += timedelta(hours=1)


class DailyWatch(unittest.TestCase):
    """tools/daily_watch.py (added 2026-11-25)."""
    ROOT = EXAMPLES.parent.parent

    def setUp(self):
        import sys
        if str(self.ROOT / "tools") not in sys.path:
            sys.path.insert(0, str(self.ROOT / "tools"))
        import daily_watch
        self.dw = daily_watch
        self.model = json.loads((self.ROOT / "coverage" / "NMIH" / "model.json").read_text())

    def test_revalue_changes_only_the_price(self):
        r_same = self.dw.revalue(self.model, self.model["price"], date(2026, 11, 24))
        _, _, r0 = run(self.model, today="2026-11-24")
        self.assertAlmostEqual(r_same["buy_below"], r0["buy_below"], places=9)
        r_low = self.dw.revalue(self.model, 30.0, date(2026, 11, 24))
        self.assertGreater(r_low["expected_return_per_year"], r0["expected_return_per_year"])

    def test_alerts(self):
        d = date(2026, 11, 24)
        r = self.dw.revalue(self.model, 30.0, d)
        a = " ".join(self.dw.alerts_for("NMIH", self.model, r, 30.0, d))
        self.assertTrue("BUY" in a)                      # at or under buy-below
        self.assertIn("BIG MOVE", a)                     # 30 vs 39.33 is -24%
        r = self.dw.revalue(self.model, 39.33, date(2027, 3, 1))
        a = " ".join(self.dw.alerts_for("NMIH", self.model, r, 39.33, date(2027, 3, 1)))
        self.assertIn("EVENT PASSED", a)
        self.assertIn("STALE RESEARCH", a)

    def test_same_day_price_mismatch_is_a_data_problem(self):
        d = date.fromisoformat(self.model["price_date"])
        self.assertIsNone(self.dw.consistency("NMIH", self.model, self.model["price"], d))
        self.assertIsNotNone(self.dw.consistency("NMIH", self.model, self.model["price"] + 1, d))

    def test_unvalued_event_alerts(self):
        row = {"ticker": "X", "status": "CANDIDATE", "next_event_date": "2026-12-01", "next_event": "data"}
        self.assertTrue(self.dw.unvalued_alerts(row, date(2026, 11, 24)))
        row["status"] = "OUT_OF_UNIVERSE"
        self.assertEqual(self.dw.unvalued_alerts(row, date(2026, 11, 24)), [])

    def test_undated_event_naming_a_month_is_flagged(self):
        # KURA's ASH data ("early December") sat undated in master.csv and never raised an alert.
        row = {"ticker": "X", "status": "CANDIDATE", "next_event_date": "",
               "next_event": "ASH 2026 oral presentations early December (company guidance)"}
        self.assertIn("UNDATED EVENT", " ".join(self.dw.unvalued_alerts(row, date(2026, 11, 27))))
        row["next_event"] = "JANX007 data 1H 2027 (company guidance)"   # no month named: nothing to date yet
        self.assertEqual(self.dw.unvalued_alerts(row, date(2026, 11, 27)), [])

    def test_master_list_matches_coverage(self):
        master = {r["ticker"]: r for r in self.dw.load_master()}
        for p in (self.ROOT / "coverage").iterdir():
            if (p / "model.json").exists():
                with self.subTest(p.name):
                    self.assertIn(p.name, master)
                    self.assertIn(master[p.name]["status"], ("RATED", "FIRST_PASS"))
        allowed = {"RATED", "FIRST_PASS", "NOT_ENOUGH_EVIDENCE", "CANDIDATE", "LEGACY_REVALUE",
                   "OUT_OF_UNIVERSE", "EXCLUDED"}
        self.assertFalse({r["status"] for r in master.values()} - allowed)

    def test_rerun_keeps_hand_written_sections(self):
        # 2026-11-27: a second run on the same day used to overwrite the filled-in Mistakes section.
        gen = "# Watchlist\n\n## Data problems\n\n- none\n\n" + self.dw.HAND_TEMPLATE
        self.assertEqual(self.dw.merge_report(gen, None), gen)
        filled = gen.replace(self.dw.HAND_TEMPLATE,
                             "## Step taken forward today\n\n- pulled RELY drawdown\n\n"
                             "## Mistakes found and fixed today\n\n- none found\n")
        regen = gen.replace("- none", "- RELY price missing", 1)
        out = self.dw.merge_report(regen, filled)
        self.assertIn("RELY price missing", out)              # generated part is fresh
        self.assertIn("pulled RELY drawdown", out)            # hand part is kept
        self.assertNotIn(self.dw.PLACEHOLDER, out)
        # an old report with only the Mistakes section gets the Step template, keeps its mistakes
        old = gen.split("## Step taken")[0] + "## Mistakes found and fixed today\n\n- typo in AII\n"
        out = self.dw.merge_report(gen, old)
        self.assertIn("typo in AII", out)
        self.assertLess(out.index("## Step taken forward today"), out.index("## Mistakes found"))

    def test_check_daily(self):
        import sys
        import tempfile
        sys.path.insert(0, str(self.ROOT / "tools"))
        import check_daily
        with tempfile.TemporaryDirectory() as t:
            root = pathlib.Path(t) / "framework-v2"
            (root / "watchlist" / "daily").mkdir(parents=True)
            (root / "logs" / "2026-11-27").mkdir(parents=True)
            (root.parent / "docs").mkdir()
            daily = root / "watchlist" / "daily" / "2026-11-27.md"
            daily.write_text("# W\n\n" + self.dw.HAND_TEMPLATE)
            p = check_daily.check("2026-11-27", root)
            self.assertEqual(len(p), 3)                        # two placeholders, no handoff
            daily.write_text("# W\n\n## Step taken forward today\n\n- did X\n\n"
                             "## Mistakes found and fixed today\n\n- wrong date on KURA\n")
            (root / "logs" / "2026-11-27" / "handoff.md").write_text("# H\n\n## Next work\n\n1. Y\n")
            lessons = root.parent / "docs" / "lessons-learned.md"
            lessons.write_text("## 2026-11-26: older\n")
            self.assertEqual(len(check_daily.check("2026-11-27", root)), 1)  # mistake not in lessons
            lessons.write_text("## 2026-11-27: daily run\n")
            self.assertEqual(check_daily.check("2026-11-27", root), [])
            daily.write_text(daily.read_text().replace("- wrong date on KURA", "- none found"))
            lessons.write_text("")
            self.assertEqual(check_daily.check("2026-11-27", root), [])

    def test_latest_daily_run_has_no_data_problems(self):
        _, valued, _, problems = self.dw.build(self.dw.latest_prices_file())
        self.assertEqual(problems, [])
        self.assertTrue(valued)


class BuyWindow(unittest.TestCase):
    """engine.common.buy_window (added 2026-11-26)."""
    CFG = load_config()

    def _c(self, dd):
        return {"type": "growth", "price": 10.0, "price_date": "2026-11-24", "worst_drawdown_2y": dd,
                "drawdown_since": "2021-11-24", "next_event_date": "2027-02-20"}

    def test_window_edges_pass_and_fail_the_gates(self):
        sc = {"bad": {"prob": 0.2, "price": 5}, "good": {"prob": 0.8, "price": 30}}
        c = self._c(-0.5)
        w = decide(c, summarize(10, sc), [], self.CFG, date(2026, 11, 25))["buy_window"]
        self.assertTrue(w["exists"])
        gate = lambda p: dict((n, ok) for n, ok, _ in decide(dict(c, price=p), summarize(p, sc), [], self.CFG,
                                                              date(2026, 11, 25))["gates"])
        for p in (w["low"] * 1.001, w["high"] * 0.999):
            g = gate(p)
            self.assertTrue(g["price at or below buy-below"] and g["compounded return high enough"]
                            and g["bad case at least as bad as history"], p)
        self.assertFalse(gate(w["low"] * 0.99)["bad case at least as bad as history"])
        self.assertFalse(gate(w["high"] * 1.01)["price at or below buy-below"]
                         and gate(w["high"] * 1.01)["compounded return high enough"])

    def test_no_window_when_bad_case_too_mild_at_buy_prices(self):
        sc = {"bad": {"prob": 0.2, "price": 9}, "good": {"prob": 0.8, "price": 20}}
        w = decide(self._c(-0.5), summarize(10, sc), [], self.CFG, date(2026, 11, 25))["buy_window"]
        self.assertFalse(w["exists"])
        self.assertIn("no price", w["why"])


class ReportTools(unittest.TestCase):
    """tools/update_report.py and tools/sync_watchlist.py (added 2026-11-26)."""
    ROOT = EXAMPLES.parent.parent

    def setUp(self):
        import sys
        if str(self.ROOT / "tools") not in sys.path:
            sys.path.insert(0, str(self.ROOT / "tools"))

    def test_watchlist_is_already_in_sync(self):
        import sync_watchlist, tempfile, shutil, pathlib
        with tempfile.TemporaryDirectory() as tmp:
            copy = pathlib.Path(tmp) / "watchlist.md"
            shutil.copy(self.ROOT / "portfolio" / "watchlist.md", copy)
            self.assertEqual(sync_watchlist.sync(copy), 0)   # every rated row already matches the engine

    def test_update_report_refuses_when_more_than_bad_case_changed(self):
        import update_report, json, tempfile, shutil, pathlib
        src = self.ROOT / "coverage" / "MIAX"
        with tempfile.TemporaryDirectory() as tmp:
            fake_root = pathlib.Path(tmp)
            shutil.copytree(src, fake_root / "coverage" / "MIAX")
            m = json.loads((fake_root / "coverage" / "MIAX" / "model.json").read_text())
            m["scenarios"]["Expected"]["multiple_y3"] += 5      # Expected changed: an update report is not enough
            (fake_root / "coverage" / "MIAX" / "model.json").write_text(json.dumps(m))
            old_root = update_report.ROOT
            update_report.ROOT = fake_root
            try:
                with self.assertRaises(SystemExit):
                    update_report.build("MIAX", "test", today=date(2026, 11, 27))
            finally:
                update_report.ROOT = old_root


    def _fake(self, tmp, t):
        import shutil, pathlib
        root = pathlib.Path(tmp)
        shutil.copytree(self.ROOT / "coverage" / t, root / "coverage" / t)
        return root

    def test_update_report_with_no_scenario_change(self):
        """An update that changes no scenario (e.g. an ethics hold) copies the Bad row, adds the
        section after Position and the buy window, and a second update the same day never
        overwrites the first: it is report-<day>b.md and updates report-<day>.md."""
        import update_report, tempfile
        with tempfile.TemporaryDirectory() as tmp:
            old_root, update_report.ROOT = update_report.ROOT, self._fake(tmp, "MSFT")
            try:
                for q in (update_report.ROOT / "coverage" / "MSFT").glob("report-2026-11-27.md"):
                    q.unlink()
                out = update_report.build("MSFT", "test", today=date(2026, 11, 27), section="## 6. Ethics check (updated)\n- x")
                again = update_report.build("MSFT", "test", today=date(2026, 11, 27), section="## 6. Ethics check (updated)\n- x")
                text, first_after = out.read_text(), out.read_text()
                second = again.read_text()
            finally:
                update_report.ROOT = old_root
        self.assertNotIn("**New:**", text)
        self.assertIn("no scenario changed", text)
        self.assertNotIn("report-2026-11-27.md", text.splitlines()[1])    # never an update of itself
        self.assertLess(text.index("## 5. Position"), text.index("## 6. Ethics check"))
        self.assertNotIn("(the numbers, ethics, gaps)", text)
        self.assertIn("**Buy window:**", text)
        self.assertEqual(again.name, "report-2026-11-27b.md")             # never overwrites
        self.assertEqual(first_after, text)                                # first report untouched
        self.assertIn("Update of [`report-2026-11-27.md`]", second)        # second updates the first


    def test_master_row_flags_stale_research_and_finished_drawdown(self):
        import check_coverage, pathlib
        c = {"price_date": "2026-11-24", "drawdown_since": "2021-11-24"}
        reports = [pathlib.Path("report-2026-11-24.md"), pathlib.Path("report-2026-11-26.md")]
        row = {"research": "coverage/X/report-2026-11-24.md", "last_researched": "2026-11-24",
               "next_step": "Pull 5-year drawdown"}
        self.assertEqual(len(check_coverage.check_master_row("X", row, c, reports, 5)), 3)
        row = {"research": "coverage/X/report-2026-11-26.md", "last_researched": "2026-11-26",
               "next_step": "Pull 5-year drawdown"}
        c2 = dict(c, drawdown_since="2024-11-26")                    # only 2 years: the step is still open
        self.assertEqual(check_coverage.check_master_row("X", row, c2, reports, 5), [])
        self.assertEqual(check_coverage.check_master_row("X", dict(row, next_step="Revisit"), c, reports, 5), [])


    def test_calendar_is_in_sync_and_sync_keeps_bytes(self):
        import sync_watchlist, tempfile, shutil, pathlib
        with tempfile.TemporaryDirectory() as tmp:
            copy = pathlib.Path(tmp) / "calendar.csv"
            shutil.copy(self.ROOT / "events" / "calendar.csv", copy)
            before = copy.read_bytes()
            self.assertEqual(sync_watchlist.sync_calendar(copy), 0)   # every rated row matches the engine
            self.assertEqual(copy.read_bytes(), before)               # untouched rows stay byte for byte

    def test_calendar_check_flags_stale_view(self):
        import check_coverage, pathlib
        r = {"decision": {"rating": "WATCH"}, "buy_below": 20.57}
        reports = [pathlib.Path("report-2026-11-26.md")]
        stale = [{"ticker": "X", "date": "2027-02-17", "our_view": "WATCH, buy below 21.44 (coverage/X/report-2026-11-24.md)"}]
        self.assertEqual(len(check_coverage.check_calendar("X", stale, r, reports)), 2)
        good = [{"ticker": "X", "date": "2027-02-17", "our_view": "WATCH, buy below 20.57 (coverage/X/report-2026-11-26.md)"}]
        self.assertEqual(check_coverage.check_calendar("X", good, r, reports), [])


    def test_check_coverage_new_rules(self):
        """Rules 8-10 (added 2026-11-26): buy window stated, MetricDuck windows without gaps,
        every ethics search present or an ethics hold."""
        import check_coverage, pathlib, tempfile
        none = {"exists": False, "low": 38.35, "high": 32.88}
        self.assertTrue(check_coverage.check_buy_window_stated("r", "it becomes a buy at $32.88", none))
        self.assertEqual(check_coverage.check_buy_window_stated("r", "**Buy window:** no price passes every gate", none), [])
        some = {"exists": True, "low": 19.58, "high": 20.57}
        self.assertTrue(check_coverage.check_buy_window_stated("r", "Buy window: from 19.58", some))
        self.assertEqual(check_coverage.check_buy_window_stated("r", "Buy window: 19.58 to 20.57", some), [])
        c = {"price_date": "2026-11-25", "drawdown_since": "2021-11-26"}
        with tempfile.TemporaryDirectory() as tmp:
            f = pathlib.Path(tmp) / "X.csv"
            f.write_text("date,close,source\n2021-11-26,1,MetricDuck 2021-11-24..2023-06-30; first\n")
            self.assertTrue(any("end" in m for m in check_coverage.check_history_windows("X", c, f)))   # NMIH's old gap
            f.write_text("date,close,source\n2021-11-26,1,MetricDuck 2021-11-24..2023-05-31\n2023-06-01,1,MetricDuck 2023-06-01..2024-11-25\n")
            self.assertEqual(check_coverage.check_history_windows("X", c, f), [])
            f.write_text("date,close,source\n2021-11-26,1,MetricDuck 2021-11-24..2023-01-31\n2023-06-01,1,MetricDuck 2023-06-01..2024-11-25\n")
            self.assertTrue(any("gap" in m for m in check_coverage.check_history_windows("X", c, f)))
        young = {"price_date": "2026-11-25", "drawdown_since": "2025-05-08"}
        self.assertEqual(check_coverage.check_history_windows("X", young, pathlib.Path("/nonexistent")), [])
        with tempfile.TemporaryDirectory() as tmp:
            r = pathlib.Path(tmp) / "report-2026-11-26.md"
            r.write_text("# X\n\n## 6. Ethics check\n| SEC | none |\n| FTC | none |\n")
            self.assertTrue(check_coverage.check_ethics({"type": "growth"}, [r]))
            self.assertEqual(check_coverage.check_ethics({"type": "growth", "hold_reason": "Ethics check incomplete"}, [r]), [])
            r.write_text("# X\n\n## 6. Ethics check\n| SEC | | FTC | | CFPB | | attorney general |\n")
            self.assertEqual(check_coverage.check_ethics({"type": "growth"}, [r]), [])
            self.assertTrue(check_coverage.check_ethics({"type": "biotech"}, [r]))   # biotech also needs FDA
        with tempfile.TemporaryDirectory() as tmp:          # a later decision-only section still passes
            r1, r2 = pathlib.Path(tmp) / "report-2026-11-26.md", pathlib.Path(tmp) / "report-2026-11-26b.md"
            r1.write_text("# X\n\n## 6. Ethics check\n| SEC | | FTC | | CFPB | | attorney general |\n\n## 7. Gaps\n")
            r2.write_text("# X\n\n## 6. Ethics check (user decision)\nNot deceptive practice.\n")
            self.assertEqual(check_coverage.check_ethics({"type": "growth"}, [r1, r2]), [])
            r1.write_text("# X\n\n## 6. Ethics check\nNone searched.\n")
            self.assertTrue(check_coverage.check_ethics({"type": "growth"}, [r1, r2]))


class Examples(unittest.TestCase):
    def test_all_examples_run(self):
        for f in engine_examples():
            with self.subTest(f.name):
                _, _, r = run(json.loads(f.read_text()))
                self.assertTrue(math.isfinite(r["expected_return_per_year"]))


if __name__ == "__main__":
    unittest.main()
