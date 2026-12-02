"""Tests for the v2.1 rescue and overhaul (2026-12-02): path independence, terminal.py, the v2.1 Gate 4 (trough floor
and loss budget), engine/fmv.py, engine/montecarlo.py, graceful degradation and point-in-time reads.

Counts are derived from the repo (master.csv, coverage/), never typed, so a new coverage name breaks nothing here."""
import contextlib
import copy
import csv
import io
import json
import os
import pathlib
import shutil
import subprocess
import sys
import tempfile
import unittest
from datetime import date
from unittest import mock

import numpy as np

ROOT = pathlib.Path(__file__).resolve().parent.parent
REPO = ROOT.parent
for p in (ROOT / "tools", ROOT):
    if str(p) not in sys.path:
        sys.path.insert(0, str(p))

import _paths  # noqa: E402
import check_coverage  # noqa: E402
import check_report  # noqa: E402
import daily_watch  # noqa: E402
import implied_move  # noqa: E402
import macro_regime as mr  # noqa: E402
import terminal  # noqa: E402
import update_bars  # noqa: E402
from engine import fmv, montecarlo  # noqa: E402
from engine.__main__ import model_path, run  # noqa: E402
from engine.common import load_config, trough_floor, uses_floor_gate, window_text  # noqa: E402

CFG = load_config()


def valued():
    with open(ROOT / "watchlist" / "master.csv", newline="") as fh:
        return sorted(r["ticker"] for r in csv.DictReader(fh)
                      if r["status"] in ("RATED", "FIRST_PASS") and (ROOT / "coverage" / r["ticker"] / "model.json").exists())


def tmp(test):
    d = pathlib.Path(tempfile.mkdtemp())
    test.addCleanup(shutil.rmtree, d)
    return d


def py(args, cwd):
    return subprocess.run([sys.executable] + args, cwd=cwd, capture_output=True, text=True)


# A stock that already fell 70% and trades near its 2-year low (trough $2.90 after a $10.00 peak).
FALLEN = {
    "type": "growth", "ticker": "TST", "price": 3.0, "price_date": "2026-11-30",
    "worst_drawdown_2y": -0.71, "drawdown_since": "2020-01-02", "single_event": False,
    "next_event_date": "2027-03-01", "next_event_basis": "test fixture",
    "shares_mn": 100.0, "net_debt_mn": -50.0, "revenue0_mn": 200.0, "fcf0_mn": 30.0,
    "scenarios": {
        "Bad": {"prob": 0.25, "growth_y1": -0.10, "growth_y3": 0.0, "margin_y3": 0.08, "multiple_y3": 6,
                "share_change": 0.0},
        "Expected": {"prob": 0.5, "growth_y1": 0.08, "growth_y3": 0.05, "margin_y3": 0.16, "multiple_y3": 11,
                     "share_change": 0.0},
        "Strong": {"prob": 0.25, "growth_y1": 0.15, "growth_y3": 0.08, "margin_y3": 0.20, "multiple_y3": 14,
                   "share_change": 0.0}},
}
TROUGH = {"price": 2.90, "date": "2026-05-18"}


# ------------------------------------------------------------------------------------------------ paths
class PathIndependence(unittest.TestCase):
    def test_resolve_target_forms(self):
        t = valued()[0]
        want = (ROOT / "coverage" / t).resolve()
        for arg, cwd in ((t, REPO), (t.lower(), ROOT), (f"coverage/{t}", ROOT), (f"coverage/{t}", REPO),
                         (f"framework-v2/coverage/{t}", REPO), (str(want), "/"), (f"coverage/{t}/", ROOT)):
            with self.subTest(arg=arg, cwd=str(cwd)):
                r = _paths.resolve_target(arg, cwd)
                self.assertEqual((r.ticker, r.folder), (t, want))
        rep = _paths.latest_report(ROOT / "coverage" / "GNTX")
        r = _paths.resolve_target(f"coverage/GNTX/{rep.name}", REPO)
        self.assertEqual(r.report, rep.resolve())
        self.assertEqual(_paths.resolve_target("coverage/GNTX/model.json", ROOT).report, None)

    def test_resolve_target_refusals(self):
        for bad in ("", "NOPE", "watchlist", "../README.md"):
            with self.subTest(bad), self.assertRaises(_paths.TargetError):
                _paths.resolve_target(bad, ROOT)
        d = tmp(self)
        self.assertEqual(_paths.resolve_target(str(d), allow_outside=True).folder, d.resolve())

    def test_report_sorting_puts_letters_after_the_plain_date(self):
        d = tmp(self)
        for n in ("report-2026-11-26.md", "report-2026-11-26b.md", "report-2026-11-24.md"):
            (d / n).write_text("x")
        self.assertEqual(_paths.latest_report(d).name, "report-2026-11-26b.md")

    def test_check_report_same_answer_from_root_and_framework(self):
        a = py(["framework-v2/tools/check_report.py", "coverage/GNTX"], REPO)
        b = py(["tools/check_report.py", "GNTX"], ROOT)
        c = py([str(ROOT / "tools" / "check_report.py"), "framework-v2/coverage/GNTX"], REPO)
        self.assertEqual((a.returncode, b.returncode, c.returncode), (0, 0, 0), a.stdout + a.stderr)
        self.assertEqual(a.stdout, b.stdout)
        self.assertEqual(a.stdout, c.stdout)
        bad = py(["tools/check_report.py", "NOPE"], ROOT)
        self.assertEqual(bad.returncode, 2)
        self.assertNotIn("Traceback", bad.stdout + bad.stderr)

    def test_check_coverage_accepts_folders_from_the_root(self):
        r = py(["framework-v2/tools/check_coverage.py", "coverage/GNTX", "MSFT"], REPO)
        self.assertIn("in 2 coverage folder(s)", r.stdout)

    def test_engine_model_path_from_any_directory(self):
        here = os.getcwd()
        self.addCleanup(os.chdir, here)
        for cwd in (REPO, ROOT, tmp(self)):
            os.chdir(cwd)
            self.assertEqual(model_path("GNTX").resolve(), (ROOT / "coverage" / "GNTX" / "model.json").resolve())
            self.assertEqual(model_path("coverage/GNTX").resolve(), (ROOT / "coverage" / "GNTX" / "model.json").resolve())
        with self.assertRaises(SystemExit):
            model_path("NOT-A-TICKER")

    def test_legacy_generator_refuses_to_overwrite(self):
        r = py([str(ROOT / "tools" / "gen_reports_2026-11-24.py")], REPO)
        self.assertEqual(r.returncode, 1)
        self.assertIn("historical record", r.stderr + r.stdout)


# ------------------------------------------------------------------------------------------------ terminal
class Terminal(unittest.TestCase):
    def out(self, argv):
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            rc = terminal.main(argv)
        return rc, buf.getvalue()

    def test_dashboard_lists_every_valued_name_once_and_is_deterministic(self):
        rc, a = self.out(["dashboard"])
        _, b = self.out(["dashboard"])
        self.assertEqual(a, b)
        self.assertEqual(rc, 0, a)
        names = valued()
        for t in names:
            self.assertEqual(sum(1 for ln in a.splitlines() if ln.split() and ln.split()[0] == t), 1, t)
        self.assertIn(f"{len(names)} valued:", a)
        for col in ("FMV_0 P50", "MoS", "Buy-below", "Trim-above", "Status", "Size", "Failing gates"):
            self.assertIn(col, a)

    def test_dashboard_same_from_repo_root(self):
        a = py(["framework-v2/terminal.py", "dashboard"], REPO)
        b = py(["terminal.py", "dashboard"], ROOT)
        self.assertEqual((a.returncode, a.stdout), (b.returncode, b.stdout))

    def test_dashboard_status_rules(self):
        day, rows, _ = terminal.dashboard_rows()
        for x in rows:
            c = json.loads((ROOT / "coverage" / x["ticker"] / "model.json").read_text())
            with self.subTest(x["ticker"]):
                self.assertIn(x["status"], ("BUY", "CANDIDATE", "HOLD", "WATCH"))
                if c.get("hold_reason"):
                    self.assertEqual(x["status"], "HOLD")
                if "fmv_config" not in c and not (ROOT / "coverage" / x["ticker"] / "monte_carlo_summary.json").exists():
                    self.assertIsNone(x["fmv0"])                       # legacy models fall back cleanly
        self.assertEqual([x["gap"] for x in rows], sorted(x["gap"] for x in rows))

    def test_audit_passes_for_a_clean_legacy_name(self):
        rc, text = self.out(["audit", "GNTX"])
        self.assertEqual(rc, 0, text)
        self.assertIn("0 untraced number(s)", text)
        self.assertIn("v2.1 trough floor", text)
        self.assertIn("audit GNTX: PASS", text)
        self.assertEqual(self.out(["audit", "NOPE"])[0], 2)

    def test_doctor_runs_every_section_without_tests(self):
        rc, text = self.out(["doctor", "--no-tests"])
        for s in ("check_coverage.py", "routine and dates", "CRLF ledgers", "doctor:"):
            self.assertIn(s, text)
        self.assertIn(rc, (0, 1))

    def test_trading_days_skip_weekends_and_holidays(self):
        got = terminal.trading_days(date(2026, 11, 25), date(2026, 12, 1))
        self.assertEqual([str(d) for d in got], ["2026-11-27", "2026-11-30", "2026-12-01"])   # Thanksgiving out

    def test_routine_gaps_name_the_missed_days(self):
        r = tmp(self)
        for sub in ("watchlist/prices", "watchlist/daily", "watchlist/bars_2y", "logs/2026-11-27", "events", "coverage"):
            (r / sub).mkdir(parents=True)
        (r / "watchlist" / "prices" / "2026-11-27.csv").write_text("ticker,close\nAAA,1\n")
        (r / "watchlist" / "master.csv").write_text("ticker,status\r\nAAA,CANDIDATE\r\n")
        (r / "events" / "calendar.csv").write_text("date,ticker\r\n2026-12-05,ZZZ\r\n")
        errors, notes = terminal.routine_gaps(r, today=date(2026, 12, 1))
        self.assertTrue(any("2026-11-30, 2026-12-01" in e for e in errors), errors)
        self.assertTrue(any("ZZZ" in n for n in notes))

    def test_daily_without_bars_is_a_clean_message(self):
        r = tmp(self)
        (r / "watchlist" / "prices").mkdir(parents=True)
        a = terminal.parser().parse_args(["daily", "--date", "2026-12-02"])
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            rc = terminal.cmd_daily(a, root=r)
        self.assertEqual(rc, 1)
        self.assertIn("NO LIVE BARS for 2026-12-02", buf.getvalue())


# ------------------------------------------------------------------------------------------------ gate 4
class FixedDownsideGate(unittest.TestCase):
    def gate(self, c, price):
        d = copy.deepcopy(c)
        d["price"] = price
        _, _, r = run(d, CFG, today="2026-11-30")
        return {n: (ok, why) for n, ok, why in r["decision"]["gates"]}, r

    def test_legacy_gate_penalizes_a_stock_that_already_fell(self):
        g, r = self.gate(FALLEN, 3.0)
        ok, why = g["bad case at least as bad as history"]
        self.assertFalse(ok)                                   # Bad case is a far smaller fall than -71% from $3.00
        self.assertGreater(r["worst_total_return"], FALLEN["worst_drawdown_2y"])
        self.assertNotIn("worst case within the loss budget", g)

    def test_v21_floor_passes_near_the_two_year_low_at_any_price(self):
        c = dict(FALLEN, historical_trough=TROUGH)
        self.assertTrue(uses_floor_gate(c))
        results = []
        for px in (2.5, 3.0, 3.5, 6.0):
            g, r = self.gate(c, px)
            ok, why = g["bad case at least as bad as history"]
            results.append(ok)
            self.assertIn("v2.1 floor", why)
            self.assertLessEqual(r["worst_end"], TROUGH["price"] * 1.05)
        self.assertEqual(results, [True] * 4)                    # the floor never moves with the price

    def test_floor_fails_when_the_bad_case_stays_above_the_trough(self):
        c = dict(FALLEN, historical_trough={"price": 1.00, "date": "2026-05-18"})
        g, r = self.gate(c, 3.0)
        self.assertFalse(g["bad case at least as bad as history"][0])
        w = r["decision"]["buy_window"]
        self.assertFalse(w["exists"])
        self.assertIn("never reaches the trough floor", w["why"])

    def test_net_cash_adjustment_and_multiple_path(self):
        t = CFG["targets"]
        _, _, r = run(FALLEN, CFG, today="2026-11-30")
        # more net cash per share now than at the trough raises the floor by the difference
        c = dict(FALLEN, historical_trough=dict(TROUGH, net_cash_per_share=0.10))
        ok, why, d = trough_floor(c, r, t)
        self.assertAlmostEqual(d["adjusted_trough"], 2.90 + (0.50 - 0.10))
        self.assertAlmostEqual(d["threshold"], (2.90 + 0.40) * 1.05)
        # a trough multiple on the model's own basis opens the multiple path, on another basis it is n/a
        low = dict(FALLEN, historical_trough={"price": 0.5, "date": "2026-05-18", "ev_multiple": 7.0,
                                               "multiple_basis": "EV / FCF after stock pay"})
        ok, why, d = trough_floor(low, r, t)
        self.assertTrue(ok)
        self.assertFalse(d["price_ok"])
        self.assertTrue(d["multiple_ok"])                         # Bad 6x <= trough 7x
        other = dict(low, historical_trough=dict(low["historical_trough"], multiple_basis="EV / TTM net income"))
        ok, why, d = trough_floor(other, r, t)
        self.assertFalse(ok)
        self.assertIn("multiple path n/a", why)

    def test_loss_budget_gate_and_window_cap(self):
        c = dict(FALLEN, historical_trough=TROUGH)
        g, r = self.gate(c, 3.0)
        ok, why = g["worst case within the loss budget"]
        size = r["decision"]["max_size"]
        self.assertEqual(ok, -size * r["worst_total_return"] <= CFG["limits"]["max_single_name_loss"] + 1e-12)
        # at a high price the Bad case's loss grows past the budget: the gate fails and caps the window
        g_hi, r_hi = self.gate(c, 50.0)
        self.assertFalse(g_hi["worst case within the loss budget"][0])
        w = r["decision"]["buy_window"]
        self.assertTrue(w["exists"])
        self.assertIsNone(w["low"])                               # no lower bound on the v2.1 floor
        cap = r["worst_end"] / (1 - CFG["limits"]["max_single_name_loss"] / size)
        self.assertLessEqual(w["high"], cap + 1e-9)
        self.assertEqual(window_text(w), f"≤ {w['high']:.2f}")

    def test_size_cap_sizes_down_instead_of_loosening_the_budget(self):
        """User decision 2026-12-02: a name failing the 2.5% budget at 5% is sized down (size_cap), never re-budgeted."""
        c = dict(FALLEN, historical_trough=TROUGH)
        g, r = self.gate(c, 50.0)                                  # Bad case loss is deep at this price
        ok, why = g["worst case within the loss budget"]
        self.assertFalse(ok)
        fit = CFG["limits"]["max_single_name_loss"] / -r["worst_total_return"]
        self.assertIn(f"fits the budget at a size of {fit:.1%} or less", why)
        capped = dict(c, size_cap=round(fit - 0.0005, 4), size_cap_reason="test: volatile name sized down")
        g2, r2 = self.gate(capped, 50.0)
        self.assertTrue(g2["worst case within the loss budget"][0])
        self.assertAlmostEqual(r2["decision"]["max_size"], round(fit - 0.0005, 4))
        self.assertTrue(r2["decision"]["size_cap"])
        with self.assertRaises(ValueError):                          # a cap can only lower the limit
            self.gate(dict(c, size_cap=0.06, size_cap_reason="x"), 3.0)
        with self.assertRaises(ValueError):                          # and needs a reason
            self.gate(dict(c, size_cap=0.03), 3.0)

    def test_check_coverage_reads_a_window_without_floor(self):
        w = {"exists": True, "low": None, "high": 4.70}
        self.assertEqual(check_coverage.check_buy_window_stated("r", "Buy window: at or below $4.70", w), [])
        self.assertTrue(check_coverage.check_buy_window_stated("r", "Buy window: at or below $4.80", w))

    def test_every_legacy_model_keeps_the_legacy_gate(self):
        for p in sorted((ROOT / "coverage").glob("*/model.json")):
            c = json.loads(p.read_text())
            if uses_floor_gate(c):
                continue
            with self.subTest(p.parent.name):
                names = [n for n, _, _ in run(c, CFG)[2]["decision"]["gates"]]
                self.assertNotIn("worst case within the loss budget", names)


# ------------------------------------------------------------------------------------------------ fmv
FC = {"cash_mn": 100.0, "other_cash_mn": 0.0, "debt_mn": 20.0, "other_claims_mn": 0.0, "cash_haircut": 0.4,
      "cash_haircut_sensitivity": [0.0, 0.4, 0.6], "tax_rate": 0.25, "ebit_weight": 0.5,
      "contingent_liability": {"base_mn": 5, "bear_mn": 15, "p95_mn": 25, "skip_scenarios": ["Bad"]},
      "warrants": {"count_mn": 10.0, "strike": 11.5},
      "ke": {"rf": 0.04, "beta": 1.0, "erp": 0.05, "small_cap_premium": 0.0, "governance_spread_bps": 100},
      "dcf": {"terminal_growth": 0.02, "roic_now": 0.20, "sector_median_roic": 0.10, "terminal_blend": 0.5}}
ARGS = dict(shares=10.0, fcfs=[10.0, 11.0, 12.0], revenue3=100.0, multiple3=10.0, ebit_margin3=0.2, ke=0.10,
            haircut=0.4, reserve=5.0)


class FairValue(unittest.TestCase):
    def test_ke_build(self):
        ke, parts = fmv.ke_of(FC)
        self.assertAlmostEqual(ke, 0.04 + 1.0 * 0.05 + 0.0 + 0.01)
        self.assertAlmostEqual(parts["governance_spread"], 0.01)

    def test_waterfall_by_hand_below_the_strike(self):
        w = fmv.waterfall(FC, y3_price=5.0, **ARGS)
        ev3 = 0.5 * (100 * 0.2 * 10 * 0.75) + 0.5 * (12 * 10)          # 150 and 120, blended
        pv = ev3 / 1.1 ** 3 + 10 / 1.1 + 11 / 1.1 ** 2 + 12 / 1.1 ** 3
        cash = 100 * 0.6 - 20
        self.assertAlmostEqual(w["ev3_mn"], 135.0)
        self.assertAlmostEqual(w["net_cash_mn"], 40.0)
        self.assertAlmostEqual(w["fmv0"], (pv + cash - 5) / 10)
        self.assertFalse(w["warrants_exercised"])

    def test_conditional_tsm_dilution_above_the_strike(self):
        below = fmv.waterfall(FC, y3_price=11.49, **ARGS)
        above = fmv.waterfall(FC, y3_price=11.51, **ARGS)
        self.assertAlmostEqual(below["equity0_mn"], above["equity0_mn"])
        self.assertTrue(above["warrants_exercised"])
        self.assertAlmostEqual(above["fmv0"], (above["equity0_mn"] + 11.5 * 10 / 1.1 ** 3) / (10 + 10))
        self.assertLess(above["fmv0"], below["fmv0"])                  # dilution only once in the money

    def test_cash_haircut_and_contingent_reserve(self):
        f0 = {h: fmv.waterfall(FC, y3_price=5.0, **dict(ARGS, haircut=h))["fmv0"] for h in (0.0, 0.4, 0.6)}
        self.assertAlmostEqual(f0[0.0] - f0[0.4], 100 * 0.4 / 10)       # each point of haircut on $100M cash
        self.assertAlmostEqual(f0[0.4] - f0[0.6], 100 * 0.2 / 10)
        r15 = fmv.waterfall(FC, y3_price=5.0, **dict(ARGS, reserve=15.0))["fmv0"]
        self.assertAlmostEqual(f0[0.4] - r15, 10 / 10)
        self.assertEqual(fmv.reserve_for(FC, "Bad"), 0.0)               # already in the Bad margin: no double count
        self.assertEqual(fmv.reserve_for(FC, "Expected", "p95_mn"), 25.0)

    def test_five_year_owner_earnings_dcf_by_hand(self):
        d = fmv.owner_earnings_dcf(FC, growth_y3=0.06, y3_price=5.0, **{k: v for k, v in ARGS.items()
                                                                        if k != "multiple3"}, multiple3=10.0)
        n4 = 100 * 0.2 * 0.75 * 1.04
        n5 = n4 * 1.02
        oe4, oe5 = n4 * (1 - 0.04 / 0.15), n5 * (1 - 0.02 / 0.10)
        gordon = n5 * 1.02 * (1 - 0.02 / 0.10) / (0.10 - 0.02)
        tv = 0.5 * gordon + 0.5 * oe5 * 10
        pv = sum(x / 1.1 ** t for t, x in enumerate([10, 11, 12, oe4, oe5], 1)) + tv / 1.1 ** 5
        self.assertAlmostEqual(d["value"], (pv + 40 - 5) / 10)
        self.assertEqual([round(y["growth"], 4) for y in d["fade"]], [0.04, 0.02])
        self.assertEqual([round(y["roic"], 4) for y in d["fade"]], [0.15, 0.10])
        with self.assertRaises(ValueError):
            fmv.owner_earnings_dcf(dict(FC, dcf=dict(FC["dcf"], terminal_growth=0.2)), growth_y3=0.06, y3_price=5.0,
                                   **ARGS)

    def test_legacy_models_fall_back_cleanly(self):
        for p in sorted((ROOT / "coverage").glob("*/model.json")):
            c = json.loads(p.read_text())
            if "fmv_config" in c:
                continue
            with self.subTest(p.parent.name):
                self.assertNotIn("fmv", run(c, CFG)[2])

    def test_engine_block_for_a_v21_model(self):
        sbc = json.loads((ROOT / "coverage" / "SBC" / "model.json").read_text())
        f = run(sbc, CFG)[2]["fmv"]
        self.assertEqual(set(f["haircut_sensitivity"]), {"0.00", "0.40", "0.60"})
        hs = f["haircut_sensitivity"]
        self.assertGreater(hs["0.00"]["base"], hs["0.40"]["base"])
        self.assertGreater(hs["0.40"]["base"], hs["0.60"]["base"])
        self.assertAlmostEqual(f["margin_of_safety_base"], 1 - sbc["price"] / f["fmv0_base"])
        strong = f["scenarios"]["Strong"]
        self.assertEqual(strong["warrants_exercised"], run(sbc, CFG)[0]["Strong"]["price"] > 11.5)
        nc = sbc["fmv_config"]
        self.assertAlmostEqual(fmv.net_cash(nc, 0.0), -sbc["net_debt_mn"], places=2)   # ties to the engine's net cash


# ------------------------------------------------------------------------------------------------ monte carlo
def symmetric_model():
    c = copy.deepcopy(FALLEN)
    c["scenarios"] = {"Expected": dict(FALLEN["scenarios"]["Expected"], prob=1.0)}
    e = c["scenarios"]["Expected"]
    c["mc_config"] = {"iterations": 2000, "seed": 42, "fx_vol": 0.0, "drivers": {
        "g1": {"dist": "truncnorm", "mean": e["growth_y1"], "sd": 0.01, "low": e["growth_y1"] - 0.05,
               "high": e["growth_y1"] + 0.05},
        "margin_y3": {"dist": "truncnorm", "mean": e["margin_y3"], "sd": 0.005, "low": 0.10, "high": 0.22},
        "multiple_y3": {"dist": "truncnorm", "mean": 11, "sd": 0.2, "low": 10, "high": 12}},
        "correlation": {"order": ["g1", "margin_y3", "multiple_y3"],
                        "matrix": [[1, 0, 0], [0, 1, 0], [0, 0, 1]]}}
    # the fixed inputs the drivers don't replace
    c["scenarios"]["Expected"]["growth_y3"] = e["growth_y3"]
    return c


class MonteCarlo(unittest.TestCase):
    SBC = json.loads((ROOT / "coverage" / "SBC" / "model.json").read_text())

    def test_same_seed_same_bytes(self):
        d1, d2 = tmp(self), tmp(self)
        for d in (d1, d2):
            s, paths = montecarlo.simulate(self.SBC, n=400)
            montecarlo.write(d, s, paths)
        for f in ("monte_carlo_summary.json", "monte_carlo_paths.csv"):
            self.assertEqual((d1 / f).read_bytes(), (d2 / f).read_bytes())
        other = montecarlo.simulate(self.SBC, n=400, seed=7)[0]
        self.assertNotEqual(other["price_y3"]["p50"], montecarlo.simulate(self.SBC, n=400)[0]["price_y3"]["p50"])

    def test_reproduces_the_2026_12_01_one_off(self):
        """With the breach reserve switched off, the core module rebuilds the scipy one-off's FX-translated year-3
        prices (its first four paths, as written in the retired monte_carlo_paths.csv)."""
        m = copy.deepcopy(self.SBC)
        del m["fmv_config"]
        _, paths = montecarlo.simulate(m)
        got = [round(p["price_y3_fx"], 5) for p in paths[:4]]
        for g, want in zip(got, [9.132555, 3.630084, 16.931068, 4.501645]):
            self.assertAlmostEqual(g, want, places=4)

    def test_calibration_warning_outside_40_60(self):
        s = montecarlo.simulate(self.SBC, n=2000)[0]
        c = s["calibration"]
        self.assertFalse(40 <= c["base_price_percentile"] <= 60)
        self.assertTrue(any(w.startswith("CALIBRATION WARNING") for w in c["warnings"]))

    def test_no_warning_when_the_base_case_is_the_middle_outcome(self):
        s = montecarlo.simulate(symmetric_model())[0]
        c = s["calibration"]
        self.assertTrue(40 <= c["base_price_percentile"] <= 60, c)
        self.assertEqual(c["warnings"], [])

    def test_summary_has_every_required_output(self):
        s = montecarlo.simulate(self.SBC, n=500)[0]
        for k in ("p10", "p25", "p50", "mean", "p75", "p90", "cvar_5pct"):
            self.assertIn(k, s["price_y3"])
            self.assertIn(k, s["fmv0"])
        for k in ("p_fmv0_above_price", "p_irr_at_or_above_hurdle", "p_loss_more_than_25pct"):
            self.assertIn(k, s["probabilities"])
        self.assertEqual(set(s["spearman"]), {"price_y3", "fmv0"})
        self.assertEqual(s["sensitivity_ranking"][0], max(s["spearman"]["price_y3"],
                                                           key=lambda d: abs(s["spearman"]["price_y3"][d])))
        self.assertLessEqual(s["price_y3"]["cvar_5pct"], s["price_y3"]["p5"])

    def test_a_dividend_payer_is_valued_on_the_engine_basis(self):
        """2026-12-02 (GNTX): the paths dropped dividend_payout_of_fcf. A path at the Expected inputs must equal the
        engine's Expected year-3 price plus dividends, and the calibration must compare on that basis."""
        g = json.loads((ROOT / "coverage" / "GNTX" / "model.json").read_text())
        self.assertGreater(g.get("dividend_payout_of_fcf", 0), 0)
        scen, _, _ = run(g, CFG)
        inputs = {k: v for k, v in g["scenarios"]["Expected"].items() if k != "prob"}
        value = montecarlo.value_path(g, montecarlo._base(g), inputs)[0]
        self.assertAlmostEqual(value, scen["Expected"]["price"] + scen["Expected"]["divs"], places=9)
        s = montecarlo.simulate(g, n=300)[0]
        self.assertAlmostEqual(s["calibration"]["base_price_y3"],
                               round(scen["Expected"]["price"], 2) + scen["Expected"]["divs"], places=9)

    def test_bad_inputs_are_refused(self):
        m = copy.deepcopy(self.SBC)
        m["mc_config"]["correlation"]["matrix"][0][1] = m["mc_config"]["correlation"]["matrix"][1][0] = 1.5
        with self.assertRaises(np.linalg.LinAlgError):
            montecarlo.simulate(m, n=10)
        with self.assertRaises(ValueError):
            legacy = {k: v for k, v in json.loads((ROOT / "coverage" / "GNTX" / "model.json").read_text()).items()
                      if k not in ("mc_config", "fmv_config", "historical_trough")}   # a model without mc_config
            montecarlo.simulate(legacy, n=10)

    def test_inverse_cdfs(self):
        u = np.array([0.0, 0.25, 0.5, 0.75, 1.0])
        tri = montecarlo.ppf({"dist": "triangular", "low": 0, "mode": 0.5, "high": 1}, u)
        self.assertAlmostEqual(tri[2], 0.5)
        self.assertEqual((tri[0], tri[-1]), (0.0, 1.0))
        tn = montecarlo.ppf({"dist": "truncnorm", "mean": 0, "sd": 1, "low": -1, "high": 1}, np.array([0.5]))
        self.assertAlmostEqual(tn[0], 0.0, places=9)
        self.assertAlmostEqual(montecarlo.spearman(np.arange(10.0), np.arange(10.0) ** 3), 1.0)


# ------------------------------------------------------------------------------------------------ degradation
class GracefulDegradation(unittest.TestCase):
    def test_a_bad_close_is_a_data_problem_not_a_traceback(self):
        f = tmp(self) / "2026-12-01.csv"
        f.write_text("ticker,close,day_value_mn,source\nAAA,12.5,1,x\nBBB,,1,x\nCCC,abc,1,x\nDDD,-3,1,x\n")
        prices, problems = daily_watch.load_prices_checked(f)
        self.assertEqual(prices, {"AAA": 12.5})
        self.assertEqual(len(problems), 3)

    def test_update_bars_without_a_prices_file(self):
        r = tmp(self)
        (r / "watchlist" / "bars_2y").mkdir(parents=True)
        (r / "watchlist" / "master.csv").write_text("ticker,status\r\n")
        app, skip, prob = update_bars.update("2026-12-02", r)
        self.assertEqual((app, skip), ([], []))
        self.assertIn("no watchlist/prices/2026-12-02.csv", prob[0])

    def test_implied_move_on_a_connector_refusal(self):
        for raw in ("NOT_ENTITLED", '{"status": "NOT_AUTHORIZED", "message": "plan"}'):
            with self.subTest(raw), mock.patch("sys.stdin", io.StringIO(raw)), \
                    contextlib.redirect_stderr(io.StringIO()) as err:
                self.assertEqual(implied_move.main(["implied_move.py", "-"]), 3)
            self.assertIn("not on our plan", err.getvalue())
        with mock.patch("sys.stdin", io.StringIO('{"ticker": "X"}')), contextlib.redirect_stderr(io.StringIO()) as err:
            self.assertEqual(implied_move.main(["implied_move.py", "-"]), 1)
        self.assertIn("missing required input field", err.getvalue())


# ------------------------------------------------------------------------------------------------ point in time
class PointInTime(unittest.TestCase):
    def test_ledger_read_as_recorded(self):
        full = mr.read_ledger()
        then = mr.read_ledger(recorded_by=date(2026, 11, 27))
        self.assertLessEqual(set(then.get("treasury-yields", {})), set(full.get("treasury-yields", {})))
        self.assertEqual(mr.latest_10y(date(2026, 11, 27))[:2], (4.85, "2026-11-25"))   # what the 11-27 run saw

    def test_check_report_traces_the_monte_carlo_summary(self):
        d = tmp(self) / "X"
        shutil.copytree(ROOT / "engine" / "examples", d.parent / "ex")
        d.mkdir()
        shutil.copy(ROOT / "engine" / "examples" / "growth-example.json", d / "model.json")
        (d / "sources.md").write_text("# X\n")
        (d / "report-2026-12-02.md").write_text("# X (X)\n\nMonte Carlo P50 $123.4567 and CVaR 5% $98.7654.\n")
        self.assertTrue(check_report.check(d)[1])
        (d / "monte_carlo_summary.json").write_text(json.dumps({"price_y3": {"p50": 123.4567, "cvar_5pct": 98.7654}}))
        self.assertEqual(check_report.check(d)[1], [])


if __name__ == "__main__":
    unittest.main()
