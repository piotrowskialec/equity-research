"""Tests for the 2026-11-28 generational upgrade: macro regime and analogs, the macro ledger, base rates, the
real-asset model, sum-of-parts, the discrepancy matrix and triage, the dislocation SQL (on in-memory sqlite3),
portfolio stress, the small-cap size cap, discovery facets A-H, the calibration-audit integration, the expanded
universe settings and the legacy re-admission. Deterministic and offline: no test opens a network socket."""
import contextlib
import csv
import io
import json
import math
import pathlib
import shutil
import socket
import sqlite3
import subprocess
import sys
import tempfile
import unittest
from datetime import date
from unittest import mock

ROOT = pathlib.Path(__file__).resolve().parent.parent
TOOLS = ROOT / "tools"
for p in (str(ROOT), str(TOOLS)):
    if p not in sys.path:
        sys.path.insert(0, p)

import base_rates  # noqa: E402
import calibration_audit  # noqa: E402
import check_coverage  # noqa: E402
import check_report  # noqa: E402
import discovery  # noqa: E402
import discrepancy  # noqa: E402
import dislocation_sql as ds  # noqa: E402
import macro_regime as mr  # noqa: E402
import portfolio_stress  # noqa: E402
import sotp_check  # noqa: E402
from engine import real_assets  # noqa: E402
from engine.__main__ import run  # noqa: E402
from engine.common import decide, load_config, summarize  # noqa: E402

EXAMPLES = ROOT / "engine" / "examples"
HIST = mr.History()            # the repo's archive, loaded once


def no_network():
    return mock.patch.object(socket, "socket", side_effect=AssertionError("network call"))


# ------------------------------------------------------------------------------------------- settings
class UniverseSettings(unittest.TestCase):
    CFG = load_config()

    def test_every_exclusion_is_unchanged(self):
        u = self.CFG["universe"]
        self.assertEqual(u["never"], ["gambling", "predatory or payday lending", "tobacco", "controversial weapons"])
        self.assertEqual(u["never_tickers"], ["BRK.A", "BRK.B", "COST", "LLY"])
        self.assertEqual(u["deceptive_practice_lookback_years"], 3)

    def test_sectors_tiers_and_gates(self):
        u, lim, t = self.CFG["universe"], self.CFG["limits"], self.CFG["targets"]
        self.assertEqual(u["sectors"], ["growth", "compounder", "financial", "biotech", "cyclical", "real_assets",
                                        "special_situation"])
        self.assertEqual(len(u["gics_map"]), 12)          # 11 GICS sectors + special situations
        self.assertEqual((lim["small_cap_min_market_value_usd_mn"], lim["small_cap_min_daily_trading_usd_mn"],
                          lim["max_per_small_cap_company"]), (200, 1, 0.02))
        self.assertEqual((lim["min_market_value_usd_mn"], lim["min_daily_trading_usd_mn"], lim["max_per_company"]),
                         (500, 5, 0.05))
        self.assertEqual((t["buy_return_per_year"], t["min_compounded_return_per_year"]), (0.15, 0.05))
        for facet, model in u["engine_types"].items():
            with self.subTest(facet):
                self.assertIn(model, ("growth", "financial", "biotech", "real_asset"))


class SmallCapCap(unittest.TestCase):
    CFG = load_config()

    def decide_for(self, **extra):
        c = json.loads((EXAMPLES / "growth-example.json").read_text())
        c.update(extra)
        _, _, r = run(c, self.CFG, today="2026-11-25")
        return c, r["decision"]

    def test_small_cap_caps_size_and_changes_no_gate(self):
        _, base = self.decide_for()
        _, small = self.decide_for(small_cap=True)
        self.assertFalse(base["small_cap"])
        self.assertEqual(base["max_size"], 0.05)
        self.assertTrue(small["small_cap"])
        self.assertEqual(small["max_size"], 0.02)
        self.assertEqual(base["gates"], small["gates"])
        self.assertEqual(base["rating"], small["rating"])

    def test_single_event_small_cap_stays_at_the_lower_limit(self):
        _, d = self.decide_for(small_cap=True, single_event=True)
        self.assertEqual(d["max_size"], 0.02)

    def test_no_existing_model_sets_small_cap(self):
        for p in (ROOT / "coverage").glob("*/model.json"):
            with self.subTest(p.parent.name):
                self.assertNotIn("small_cap", json.loads(p.read_text()))


# ------------------------------------------------------------------------------------------- macro
class MacroHelpers(unittest.TestCase):
    def test_quantile_pct_rank_and_months(self):
        self.assertEqual(mr.quantile([1, 2, 3, 4], 0.5), 2.5)
        self.assertAlmostEqual(mr.quantile([0, 10], 0.1), 1.0)
        self.assertIsNone(mr.quantile([], 0.5))
        self.assertEqual(mr.pct_rank([1, 2, 2, 3], 2), 0.5)      # 1 below + half of 2 ties = 2 of 4
        self.assertEqual(mr.mlabel(mr.mkey("2026-11-27")), "2026-11")
        self.assertEqual(mr.mkey("2026-01") - mr.mkey("2025-01"), 12)

    def test_cluster_counts_each_episode_once(self):
        eps = mr.cluster([0, 1, 2, 25, 26, 51, 75])
        self.assertEqual([e[0] for e in eps], [0, 51, 75])       # 2 -> 25 is 23 months (same episode); 26 -> 51 is 25
        self.assertEqual(len(eps[0]), 5)
        self.assertEqual(len(mr.cluster([0, 23])), 1)
        self.assertEqual(len(mr.cluster([0, 24])), 2)

    def test_sahm_rule_by_hand(self):
        un = {k: 4.0 for k in range(100, 112)}
        un.update({112: 4.4, 113: 4.6, 114: 4.8})
        k, v, cur, low = mr.sahm(un)
        self.assertEqual(k, 114)
        self.assertAlmostEqual(cur, (4.4 + 4.6 + 4.8) / 3)
        self.assertAlmostEqual(low, 4.0)
        self.assertAlmostEqual(v, 0.6)
        self.assertGreaterEqual(v, mr.SAHM_TRIGGER)
        un2 = dict(un)
        del un2[113]                                         # a missing month: 2 of 3 still average
        self.assertAlmostEqual(mr.sahm(un2)[2], (4.4 + 4.8) / 2)
        self.assertIsNone(mr.sahm({}))

    def test_live_sahm_from_the_ledger(self):
        live = mr.Live(mr.read_ledger(), date(2026, 11, 27))
        un = {mr.mkey(d): v for d, v in live.series("labor-market", "unemployment_rate")}
        k, v, cur, low = mr.sahm(un)
        self.assertEqual(mr.mlabel(k), "2026-10")
        self.assertAlmostEqual(cur, (4.1 + 4.2 + 4.1) / 3)    # Aug, Sep, Oct 2026 (Massive labor-market)
        self.assertLess(v, mr.SAHM_TRIGGER)


class ArchiveStitching(unittest.TestCase):
    def test_ten_year_uses_ust_from_1953_and_shiller_before(self):
        self.assertEqual(HIST.y10[mr.mkey("1950-01")], HIST.lir[mr.mkey("1950-01")])
        self.assertEqual(HIST.y10[mr.mkey("1960-01")], HIST.ust[mr.mkey("1960-01")])
        self.assertNotIn(mr.mkey("1953-03"), HIST.ust)

    def test_cpi_yoy_never_mixes_series(self):
        k = mr.mkey("1914-01")
        self.assertAlmostEqual(HIST.cpi_yoy[k], HIST.cpi[k] / HIST.cpi[k - 12] - 1)
        k = mr.mkey("1913-06")                               # 1912-06 is only in Shiller's CPI
        self.assertAlmostEqual(HIST.cpi_yoy[k], HIST.shiller_cpi[k] / HIST.shiller_cpi[k - 12] - 1)
        self.assertNotIn(mr.mkey("2025-10"), HIST.cpi)        # missing in the archive: no YoY invented
        self.assertNotIn(mr.mkey("2025-10"), HIST.cpi_yoy)

    def test_cape_lags_earnings_three_months(self):
        k = mr.mkey("1990-06")
        e10 = sum(HIST.real_earn[j] for j in range(k - 3 - 119, k - 3 + 1)) / 120
        self.assertAlmostEqual(HIST.cape[k], HIST.real_price[k] / e10)
        self.assertEqual(mr.mlabel(HIST.cape_anchor), "2023-09")

    def test_cape_proxy_after_shiller(self):
        k = max(HIST.spx)
        frozen, grown, basis = HIST.cape_proxy(k)
        a = HIST.cape_anchor
        cpi_k = max(j for j in HIST.cpi if j <= k)
        self.assertAlmostEqual(frozen, HIST.cape[a] * HIST.spx[k] / HIST.spx[a] * HIST.cpi[a] / HIST.cpi[cpi_k])
        self.assertLess(grown, frozen)
        self.assertIn("proxy", basis)


class AnalogsAreCausal(unittest.TestCase):
    def test_features_ignore_the_future(self):
        k = mr.mkey("1980-06")
        before = mr.month_features(HIST, k)
        h2 = mr.History()
        for j in list(h2.spx):
            if j > k:
                h2.spx[j] *= 3
                h2.y10[j] = 99.0
        for j in list(h2.cpi_yoy):
            if j >= k:
                h2.cpi_yoy[j] = 9.9                              # month k's own CPI isn't published by end of k
        self.assertEqual(mr.month_features(h2, k), before)

    def test_outcome_enters_next_month(self):
        t = mr.mkey("1990-01")
        o = mr.outcome(HIST, t)
        e = t + 1
        self.assertEqual(o["entry"], "1990-02")
        self.assertAlmostEqual(o["c3"], (HIST.spx[e + 36] / HIST.spx[e]) ** (1 / 3) - 1)
        self.assertAlmostEqual(o["r1"], HIST.spx[e + 12] / HIST.spx[e] - 1)
        self.assertLessEqual(o["mdd"], 0.0)
        self.assertIsNone(mr.outcome(HIST, max(HIST.spx) - 36))  # no complete 36 months after the entry

    def test_repo_analogs_invariants(self):
        st = mr.state(HIST, mr.read_ledger(), date(2026, 11, 27))
        a = mr.analogs(HIST, st)
        last = max(HIST.spx)
        self.assertLessEqual(mr.mkey(a["window"][1]) + 1 + 36, last)
        firsts = [r["first"] for r in a["episodes"]]
        for x, y in zip(firsts, firsts[1:]):
            self.assertGreaterEqual(y - x, mr.GAP_MONTHS)
        self.assertEqual(a["summary"]["n"], len(a["episodes"]))
        self.assertEqual(a["ladder"][-1]["criteria"], a["active"])
        counts = [r["months"] for r in a["ladder"]]
        self.assertEqual(counts, sorted(counts))                # dropping a criterion never matches fewer months
        self.assertEqual(a["active"], list(mr.CRITERIA)[:len(a["active"])])  # dropped from the end, in order
        self.assertEqual(a, mr.analogs(HIST, st))                # deterministic

    def test_regime_report_deterministic_and_offline(self):
        args = mock.Mock(data_dir=str(mr.DATA), ledger=str(mr.LEDGER), as_of=date(2026, 11, 27),
                         min_episodes=5, gap_months=24, tape=str(mr.TAPE))   # tape added 2026-11-28
        with no_network():
            a, b = mr.build(args, "regime"), mr.build(args, "regime")
        self.assertEqual(a, b)
        for s in ("## 1. Rates & curve", "## 5. Energy, commodity & FX", "155-year forward analogs",
                  "Relaxation ladder", "Regime-to-facet playbook"):
            self.assertIn(s, a)


class MacroLedger(unittest.TestCase):
    CSV = ("date,yield_2_year,yield_10_year\n2026-11-25,4.61,4.85\n2026-11-24,4.63,\n\n\n"
           "Next page available. To fetch, call call_api with ...\n")

    def tmp(self):
        d = pathlib.Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, d)
        return d / "macro" / "snapshots.csv"

    def test_parse_payload_forms(self):
        rows = mr.parse_payload(self.CSV)
        self.assertEqual(len(rows), 2)                       # the next-page hint is not a row
        js = json.dumps({"results": [{"date": "2026-11-25", "yield_10_year": 4.85, "yield_2_year": None}]})
        self.assertEqual(mr.parse_payload(js)[0]["yield_2_year"], "")
        self.assertEqual(len(mr.parse_payload(json.dumps({"result": self.CSV}))), 2)

    def test_record_is_idempotent_crlf_and_skips_blanks(self):
        path = self.tmp()
        self.assertEqual(mr.record("treasury-yields", self.CSV, "t", "2026-11-27", path)[:3], (3, 0, 0))
        self.assertEqual(mr.record("treasury-yields", self.CSV, "t", "2026-11-28", path)[:3], (0, 3, 0))
        raw = path.read_bytes()
        self.assertTrue(raw.endswith(b"\r\n"))
        self.assertEqual(raw.count(b"\r\n"), 4)                # header + 3 values; the blank cell is not a row
        self.assertEqual(mr.ledger_problems(path), [])

    def test_revision_appends_and_later_row_wins(self):
        path = self.tmp()
        mr.record("treasury-yields", self.CSV, "t", "2026-11-27", path)
        added, skipped, rev, _ = mr.record("treasury-yields", "date,yield_10_year\n2026-11-25,4.86\n", "t2",
                                           "2026-11-28", path)
        self.assertEqual((added, rev), (1, 1))
        self.assertEqual(mr.read_ledger(path)["treasury-yields"]["2026-11-25"]["yield_10_year"], 4.86)

    def test_bad_payload_writes_nothing(self):
        path = self.tmp()
        for ep, text, msg in (("treasury-yields", "date,yield_10_year\n11/25/2026,4.8\n", "YYYY-MM-DD"),
                              ("treasury-yields", "date,yield_10_year\n2026-11-25,n/a\n", "not a number"),
                              ("rates", self.CSV, "unknown endpoint")):
            with self.subTest(msg), self.assertRaises(ValueError) as cm:
                mr.record(ep, text, "t", "2026-11-27", path)
            self.assertIn(msg, str(cm.exception))
        self.assertFalse(path.exists())

    def test_aliases_and_unknown_fields(self):
        path = self.tmp()
        _, _, _, warns = mr.record("funding-conditions", "date,sofr,brand_new_field\n2026-11-24,3.94,1\n", "t",
                                   "2026-11-27", path)
        row = mr.read_ledger(path)["funding-conditions"]["2026-11-24"]
        self.assertEqual(row["secured_overnight_financing_rate"], 3.94)
        self.assertTrue(any("brand_new_field" in w for w in warns))

    def test_ledger_problems_catch_lf_and_bad_rows(self):
        path = self.tmp()
        path.parent.mkdir(parents=True)
        path.write_bytes(b"date,endpoint,field,value,source,recorded_on\n2026-11-25,rates,x,abc,,2026-11-27\n")
        probs = " ".join(mr.ledger_problems(path))
        for s in ("CRLF", "unknown endpoint", "not a number", "no source"):
            self.assertIn(s, probs)

    def test_repo_ledger_is_valid_and_matches_the_verified_replies(self):
        self.assertEqual(mr.ledger_problems(mr.LEDGER), [])
        l = mr.read_ledger()
        self.assertEqual(l["treasury-yields"]["2026-11-25"]["yield_10_year"], 4.85)
        self.assertEqual(l["treasury-yields"]["2025-11-25"]["yield_10_year"], 4.01)
        self.assertEqual(l["funding-conditions"]["2026-11-24"]["secured_overnight_financing_rate"], 3.94)
        self.assertNotIn("cpi", l["inflation"]["2025-10-01"])          # missing in Massive's reply: not invented
        self.assertEqual(mr.latest_10y(date(2026, 11, 26))[:2], (4.85, "2026-11-25"))   # Thanksgiving: the day before

    def test_rows_after_the_as_of_date_are_never_used(self):
        live = mr.Live(mr.read_ledger(), date(2026, 11, 27))
        d, v = live.last("funding-conditions", "interest_on_reserve_balances")
        self.assertEqual(d, date(2026, 11, 27))                # the 2026-11-29 / 30 rows are later
        st = mr.state(HIST, mr.read_ledger(), date(2026, 11, 27))
        rates = {m["name"]: m for m in st["axes"]["1. Rates & curve"]}
        # Expected values come from the newest ledger rows on or before the as-of date, so the test survives rows
        # appended by later runs (2026-12-01) while still proving later-dated rows are never used.
        led = mr.read_ledger()
        ty = led["treasury-yields"][max(k for k in led["treasury-yields"] if k <= "2026-11-27")]
        self.assertAlmostEqual(rates["2s10s spread"]["value"], (ty["yield_10_year"] - ty["yield_2_year"]) * 100)
        self.assertAlmostEqual(rates["10Y 12-month change"]["value"], (ty["yield_10_year"] - 4.01) * 100)
        fc = led["funding-conditions"]
        sofr = fc[max(k for k in fc if k <= "2026-11-27" and "secured_overnight_financing_rate" in fc[k])]
        credit = {m["name"]: m for m in st["axes"]["3. Credit & funding"]}
        self.assertLess(credit["SOFR - IORB"]["value"], 10)                 # the +13bp of 2026-11-30 is later
        self.assertAlmostEqual(credit["SOFR - IORB"]["value"],
                               (sofr["secured_overnight_financing_rate"] - 3.9) * 100)

    def test_no_ledger_falls_back_to_the_archive(self):
        st = mr.state(HIST, {}, date(2026, 10, 6))
        y = st["axes"]["1. Rates & curve"][0]
        self.assertEqual(y["source"], "ust10y_monthly (monthly average)")
        sahm = st["axes"]["4. Labor & growth"][0]
        self.assertIsNone(sahm["value"])
        self.assertIn("MISSING", sahm["source"])

    def test_playbook_regimes(self):
        f = {k: False for k in ("rates_high", "inflation_sticky", "term_premium_steep", "vix_stress",
                                "sahm_trigger", "funding_stress", "oil_shock", "disinflation", "low_vol")}
        self.assertEqual(mr.active_regimes(f), [])
        self.assertEqual(mr.active_regimes({**f, "rates_high": True, "inflation_sticky": True}),
                         ["HIGH_RATES_STICKY_INFLATION"])
        self.assertEqual(mr.active_regimes({**f, "vix_stress": True, "disinflation": True, "low_vol": True}), ["STRESS"])
        self.assertEqual(mr.active_regimes({**f, "disinflation": True, "low_vol": True}), ["DISINFLATION_LOW_VOL"])

    def test_record_cli_refuses_and_reports(self):
        path = self.tmp()
        src = path.parent.parent / "p.csv"
        src.write_text(self.CSV)
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            self.assertEqual(mr.main(["x", "record", "treasury-yields", str(src), "--ledger", str(path),
                                      "--recorded-on", "2026-11-27"]), 0)
            self.assertEqual(mr.main(["x", "record", "nope", str(src), "--ledger", str(path)]), 1)
        self.assertIn("3 row(s) added", out.getvalue())
        self.assertIn("REFUSED", out.getvalue())


# --------------------------------------------------------------------------------------------- base rates
def growth_model(**scen):
    c = json.loads((EXAMPLES / "growth-example.json").read_text())
    for k, v in scen.items():
        c["scenarios"][k].update(v)
    return c


class BaseRates(unittest.TestCase):
    def test_book_table_as_printed(self):
        for upper, name, dist, median in base_rates.BRB_3Y:
            with self.subTest(name):
                self.assertEqual(len(dist), 16)
                s = sum(dist)
                if name == "$325-700 Mn":
                    self.assertAlmostEqual(s, 92.7, places=6)   # as printed in the source; normalized in use
                else:
                    self.assertTrue(99.7 <= s <= 100.3, s)

    def test_share_at_or_above_by_hand(self):
        mega = base_rates.BRB_3Y[-1][2]
        self.assertAlmostEqual(base_rates.share_at_or_above(mega, 15.0), 0.06)                 # 3.2+1.6+0.7+0.1+0.3+0.1+0
        self.assertAlmostEqual(base_rates.share_at_or_above(mega, 12.5), (6.0 + 9.2 * 0.5) / 100)
        small = base_rates.BRB_3Y[1][2]                                                      # normalized by 92.7
        self.assertAlmostEqual(base_rates.share_at_or_above(small, 45.0), 2.9 / 92.7)

    def test_size_classes_and_labels(self):
        self.assertEqual(base_rates.size_class(999)[0], "$700-1,250 Mn")
        self.assertEqual(base_rates.size_class(60000)[0], ">$50,000 Mn")
        self.assertEqual(base_rates.size_class(30000)[0], ">$25,000 Mn")
        self.assertEqual([base_rates.size_label(x) for x in (999, 1000, 49999, 50000)],
                         ["<$1B", "$1B-$10B", "$10B-$50B", ">$50B"])

    def test_exit_erp_warning_unless_growth_backs_it(self):
        c = growth_model(Expected={"multiple_y3": 40, "growth_y3": 0.10})
        _, f = base_rates.erp_findings(c, 0.05)
        self.assertTrue(any(x.startswith("WARNING Expected") for x in f))     # 2.5% < 5% - 1%
        c = growth_model(Expected={"multiple_y3": 40, "growth_y3": 0.20})
        _, f = base_rates.erp_findings(c, 0.05)
        self.assertFalse(any("Expected" in x for x in f))
        c = growth_model(Expected={"multiple_y3": 40, "growth_y3": 0.10})
        _, f = base_rates.erp_findings(c, 0.03)                                # 2.5% >= 2%
        self.assertFalse(any("Expected" in x for x in f))

    def test_financial_gordon_check_by_hand(self):
        c = json.loads((EXAMPLES / "financial-example.json").read_text())
        c["payout_ratio"] = 0.0
        c["scenarios"]["Expected"].update(roe_y3=0.15, price_to_book_y3=2.6)     # fair = (0.15-0.05)/(0.10-0.05) = 2.0
        c["scenarios"]["Bad"].update(roe_y3=0.05, price_to_book_y3=0.9)          # fair = (0.05-0.025)/(0.10-0.025)
        rows, f = base_rates.erp_findings(c, 0.0485)
        fair = {r[0]: r[2] for r in rows}
        self.assertAlmostEqual(fair["Expected"], 2.0)
        self.assertAlmostEqual(fair["Bad"], 0.025 / 0.075)
        self.assertTrue(any(x.startswith("WARNING Expected") for x in f))
        self.assertTrue(any(x.startswith("NOTE Bad") for x in f))

    def test_skew_hurdle_dependency(self):
        c = growth_model()
        _, _, r = run(c, stress=False)
        row, f = base_rates.skew_findings(c, r, 0.15)
        sc, _ = __import__("engine.growth", fromlist=["project"]).project(c)
        end = {k: max(v["price"], 0) + v["divs"] for k, v in sc.items()}
        self.assertAlmostEqual(row["strong_share"], c["scenarios"]["Strong"]["prob"] * end["Strong"] / r["expected_value_at_horizon"])
        if r["expected_return_per_year"] >= 0.15 > row["ret_ex"]:
            self.assertTrue(any("depends on Strong" in x for x in f))

    def test_base_rate_note_in_sources(self):
        d = pathlib.Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, d)
        (d / "sources.md").write_text("# x\n- Base rate: the cloud backlog is contracted (10-K)\n")
        self.assertTrue(base_rates.has_base_rate_note(d))
        (d / "sources.md").write_text("# x\nno note\n")
        self.assertFalse(base_rates.has_base_rate_note(d))

    def test_repo_audit_flags_msft_and_is_offline(self):
        with no_network():
            text, findings = base_rates.audit(as_of=date(2026, 11, 27))
        # The 10Y is the latest ledger row on or before the as-of date; rows recorded later for that date count
        # (2026-12-01: a 2026-11-27 row of 4.94 arrived after this test was written with 4.85).
        self.assertIn(f"{mr.latest_10y(date(2026, 11, 27))[0]:.2f}%", text)
        msft = " ".join(findings["MSFT"])
        self.assertIn("WARNING Expected", msft)
        self.assertIn("top-decile persistence", msft)
        self.assertEqual(text, base_rates.audit(as_of=date(2026, 11, 27))[0])


# ---------------------------------------------------------------------------------------------- real assets
class RealAssets(unittest.TestCase):
    C = json.loads((EXAMPLES / "real-asset-example.json").read_text())

    def test_bad_case_by_hand(self):
        sc, rows = real_assets.project(self.C)
        a1 = 4.0 * 0.95 / 1.02
        a2 = a1 * 0.975 / 1.02                                # year 2 growth = midpoint of -5% and 0%
        a3 = a2 * 1.00 / 1.02
        self.assertAlmostEqual(sc["Bad"]["price"], a3 * 9.0)
        self.assertAlmostEqual(sc["Bad"]["divs"], 0.75 * (a1 + a2 + a3))
        self.assertEqual([r["year"] for r in rows if r["scenario"] == "Bad"], [1, 2, 3])

    def test_share_change_definition(self):
        c = dict(self.C, scenarios={"Flat": {"prob": 1.0, "affo_growth_y1": 0.03, "affo_growth_y3": 0.03,
                                             "price_to_affo_y3": 12.5, "share_change": 0.03}})
        sc, rows = real_assets.project(c)
        self.assertAlmostEqual(rows[-1]["affo_per_share"], 4.0, places=4)   # issuing 3% to grow total AFFO 3%
        self.assertAlmostEqual(sc["Flat"]["price"], 50.0)

    def test_total_value_goes_through_summarize(self):
        sc, _ = real_assets.project(self.C)
        _, _, r = run(self.C, stress=False)
        self.assertAlmostEqual(r["expected_value_at_horizon"],
                               sum(s["prob"] * (s["price"] + s["divs"]) for s in sc.values()))
        self.assertEqual(r, {**r, **summarize(50.0, sc)} | {"warnings": r["warnings"], "decision": r["decision"]})

    def test_critical_warnings(self):
        cases = [({"payout_ratio": None}, "payout_ratio missing"), ({"payout_ratio": 1.2}, "not covered"),
                 ({"net_debt_to_ebitda": 7.5}, "above 7x"), ({"net_debt_to_ebitda": None}, "net_debt_to_ebitda missing")]
        for change, msg in cases:
            with self.subTest(msg):
                c = json.loads(json.dumps(self.C))
                for k, v in change.items():
                    c.pop(k) if v is None else c.__setitem__(k, v)
                sc, rows = real_assets.project(c)
                w = real_assets.warnings(c, sc, rows)
                self.assertTrue(any(x.startswith("CRITICAL") and msg in x for x in w), w)
                _, _, r = run(c, stress=False)
                gate = {n: ok for n, ok, _ in r["decision"]["gates"]}
                self.assertFalse(gate["no critical model warning"])
        c = json.loads(json.dumps(self.C))
        c["scenarios"]["Bad"]["price_to_affo_y3"] = 0
        sc, rows = real_assets.project(c)
        self.assertTrue(any("must be positive" in x for x in real_assets.warnings(c, sc, rows)))
        c = dict(self.C, net_debt_to_ebitda=7.5, leverage_note="90% fixed-rate, no maturity before 2030 (10-K)")
        sc, rows = real_assets.project(c)
        self.assertFalse([x for x in real_assets.warnings(c, sc, rows) if x.startswith("CRITICAL")])

    def test_stress_lowers_price_to_affo(self):
        _, _, r = run(self.C)
        self.assertLess(r["multiples_20pct_lower"]["buy_below"], r["buy_below"])

    def test_bad_affo_refused(self):
        with self.assertRaises(ValueError):
            real_assets.project(dict(self.C, affo_per_share0=0))


# ---------------------------------------------------------------------------------------------- sum of parts
class SumOfParts(unittest.TestCase):
    S = json.loads((EXAMPLES / "sotp-example.json").read_text())

    def test_bear_case_by_hand(self):
        r = sotp_check.analyze(self.S)["cases"]["bear"]
        after = (1200 - 800 * 0.21) + 300 + (80 - 20 * 0.21)
        self.assertAlmostEqual(r["after_tax_mn"], after)
        self.assertAlmostEqual(r["separable_mn"], after * 0.75 - 80)
        self.assertAlmostEqual(r["stub_mn"], 3000 - (after * 0.75 - 80))
        self.assertAlmostEqual(r["stub_multiple"], (3000 - (after * 0.75 - 80)) / 150)
        self.assertAlmostEqual(r["liquid_backing"], (1032 + 300) * 0.75 / 3000)

    def test_negative_stub(self):
        s = json.loads(json.dumps(self.S))
        s["price"] = 5.0
        text = sotp_check.render(s, sotp_check.analyze(s))
        self.assertIn("negative stub", text)
        self.assertIn("separable parts alone exceed", text)

    def test_validation(self):
        s = json.loads(json.dumps(self.S))
        s["assets"][0]["kind"] = "crypto"
        s["assets"][1]["tax_rate"] = 0.2
        del s["holdco_discount"]["bull"]
        probs = " ".join(sotp_check.validate(s))
        for m in ("kind 'crypto'", "net cash is not taxed", "holdco_discount.bull"):
            self.assertIn(m, probs)
        self.assertIn("MISSING price", sotp_check.validate({k: v for k, v in self.S.items() if k != "price"})[0])

    def test_check_report_traces_sotp_numbers(self):
        d = pathlib.Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, d)
        shutil.copy(EXAMPLES / "growth-example.json", d / "model.json")
        shutil.copy(EXAMPLES / "sotp-example.json", d / "sotp.json")
        (d / "sources.md").write_text("# sources\n")
        (d / "report-2026-11-28.md").write_text("# X\n\nSeparable value per share $13.99 (base); stub 10.7x EBIT.\n")
        _, missing = check_report.check(d)
        self.assertEqual(missing, [])
        (d / "report-2026-11-28.md").write_text("# X\n\nSeparable value per share $14.77.\n")
        self.assertTrue(check_report.check(d)[1])

    def test_cli_without_any_sotp_file(self):
        d = pathlib.Path(tempfile.mkdtemp())                 # an empty root: HCI has a real sotp.json since 2026-11-28
        self.addCleanup(shutil.rmtree, d)
        (d / "coverage").mkdir()
        out = io.StringIO()
        with mock.patch.object(sotp_check, "ROOT", d), contextlib.redirect_stdout(out):
            self.assertEqual(sotp_check.main(["x"]), 0)
        self.assertIn("nothing to analyze", out.getvalue())

    def test_repo_hci_sotp_runs_clean(self):
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            self.assertEqual(sotp_check.main(["x"]), 0)
        text = out.getvalue()
        self.assertIn("Sum of parts: HCI at $185.13 on 2026-11-27", text)
        self.assertIn("| Implied stub per share | $148.27 | $128.96 | $106.14 |", text)


# ---------------------------------------------------------------------------------------------- discrepancy
class DiscrepancyMatrix(unittest.TestCase):
    def test_required_asymmetry_law(self):
        self.assertAlmostEqual(discrepancy.required_asymmetry(-0.40), 1.15 ** 3 / 0.60)
        self.assertAlmostEqual(discrepancy.required_asymmetry(-0.15), 1.15 ** 3 / 0.85)
        self.assertIsNone(discrepancy.required_asymmetry(None))

    def test_repo_matrix_agrees_with_the_engine(self):
        with no_network():
            day, rf, rows = discrepancy.watchlist(ROOT / "watchlist" / "prices" / "2026-11-27.csv")
        self.assertEqual(len(rows), len(list((ROOT / "coverage").glob("*/model.json"))))
        gaps = [x["gap"] for x in rows]
        self.assertEqual(gaps, sorted(gaps, reverse=True))
        for x in rows:
            with self.subTest(x["ticker"]):
                if x["window"]["exists"]:                     # a window needs the asymmetry (Gate 3 can only cut it)
                    self.assertGreaterEqual(x["gap"], -1e-9)
                else:
                    self.assertIn("no buy window", x["blocker"])
        text = discrepancy.render_watchlist(day, rf, rows)
        self.assertEqual(text, discrepancy.render_watchlist(*discrepancy.watchlist(ROOT / "watchlist" / "prices" / "2026-11-27.csv")))


TRIAGE_FIELDS = ["ticker", "facet", "model_type", "market_cap_mn", "adv_20d_mn", "drawdown_5y", "ev_mn",
                 "fcf_after_sbc_ttm_mn", "fcf_after_sbc_5y_avg_mn", "ttm_revenue_growth", "ttm_margin",
                 "median_margin_5y", "roe_6y_avg", "roe_ttm", "payout_ratio", "price_to_tbv", "affo_yield",
                 "affo_growth", "nav_discount", "net_cash_mn", "runway_quarters", "catalyst_date",
                 "liquid_value_pct", "stub_discount", "sue_score", "positive_8k_tags", "insider_buyers_90d",
                 "insider_buy_value_90d_usd", "sbc_pct_revenue", "share_count_change_1y", "exclusion_flags",
                 "deceptive_practice_until", "source"]


class Triage(unittest.TestCase):
    ROWS = [
        {"ticker": "GRO", "facet": "A", "market_cap_mn": "5000", "adv_20d_mn": "40", "drawdown_5y": "-0.30",
         "ev_mn": "5000", "fcf_after_sbc_ttm_mn": "250", "ttm_revenue_growth": "0.30", "sue_score": "2",
         "positive_8k_tags": "guidance_issuance_or_update", "insider_buyers_90d": "3",
         "insider_buy_value_90d_usd": "600000", "sbc_pct_revenue": "0.02", "share_count_change_1y": "-0.02"},
        {"ticker": "BRK-B", "facet": "C", "market_cap_mn": "900000", "adv_20d_mn": "900", "drawdown_5y": "-0.2",
         "roe_6y_avg": "0.1", "price_to_tbv": "1.5", "payout_ratio": "0"},
        {"ticker": "SMOK", "facet": "B", "market_cap_mn": "3000", "adv_20d_mn": "20", "drawdown_5y": "-0.2",
         "fcf_after_sbc_ttm_mn": "300", "ttm_revenue_growth": "0.03", "exclusion_flags": "tobacco"},
        {"ticker": "FTCX", "facet": "B", "market_cap_mn": "3000", "adv_20d_mn": "20", "drawdown_5y": "-0.2",
         "fcf_after_sbc_ttm_mn": "300", "ttm_revenue_growth": "0.03", "deceptive_practice_until": "2027-01-22"},
        {"ticker": "TINY", "facet": "G", "market_cap_mn": "300", "adv_20d_mn": "2", "drawdown_5y": "-0.5",
         "liquid_value_pct": "0.9", "net_cash_mn": "150"},
        {"ticker": "DUST", "facet": "G", "market_cap_mn": "120", "adv_20d_mn": "0.5", "liquid_value_pct": "0.9"},
        {"ticker": "PEAK", "facet": "D", "market_cap_mn": "2000", "adv_20d_mn": "10", "drawdown_5y": "-0.35",
         "fcf_after_sbc_5y_avg_mn": "240", "ttm_margin": "0.30", "median_margin_5y": "0.15"},
        {"ticker": "HOLE", "facet": "C", "market_cap_mn": "2000", "adv_20d_mn": "10", "drawdown_5y": "-0.35"},
        {"ticker": "ANOM", "facet": "H", "market_cap_mn": "2000", "adv_20d_mn": "10"},
    ]

    def triage(self):
        d = pathlib.Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, d)
        p = d / "c.csv"
        with open(p, "w", newline="") as fh:
            w = csv.DictWriter(fh, fieldnames=TRIAGE_FIELDS)
            w.writeheader()
            w.writerows(self.ROWS)
        return discrepancy.triage(p, date(2026, 11, 27), 0.0485), p

    def test_tags_and_no_silent_drops(self):
        (_, _, out), _ = self.triage()
        by = {x["ticker"]: x for x in out}
        self.assertEqual(set(by), {r["ticker"] for r in self.ROWS})
        self.assertEqual(by["GRO"]["tag"], "CORE_PASS")
        self.assertEqual(by["TINY"]["tag"], "SMALL_CAP_PASS")
        for t, msg in (("BRK-B", "never_tickers"), ("SMOK", "tobacco"), ("FTCX", "deceptive practice"),
                       ("DUST", "illiquid"), ("PEAK", "peak-cycle"), ("HOLE", "missing metric"),
                       ("ANOM", "facet H needs model_type")):
            with self.subTest(t):
                self.assertEqual(by[t]["tag"], "FLAGGED")
                self.assertIn(msg, " ".join(by[t]["reasons"]))

    def test_scores_by_hand(self):
        (_, _, out), _ = self.triage()
        g = {x["ticker"]: x for x in out}["GRO"]
        from engine.growth import implied_growth
        imp = implied_growth(5000, 250, 0.15)
        e = 35 * discrepancy.ramp(0.30 - imp, -0.05, 0.10)
        self.assertAlmostEqual(g["parts"][0], e)
        self.assertAlmostEqual(g["parts"][1], 25.0)            # -30% drawdown: 1.84x needed, full points
        self.assertAlmostEqual(g["parts"][2], 8 + 6)           # SUE 2 and a positive 8-K; no catalyst
        self.assertAlmostEqual(g["parts"][3], 10 + 5 + 5)
        peak = {x["ticker"]: x for x in out}["PEAK"]
        self.assertAlmostEqual(peak["parts"][0], 35 * discrepancy.ramp(240 / 2000, 0.04, 0.12) * 0.5)
        tiny = {x["ticker"]: x for x in out}["TINY"]
        self.assertAlmostEqual(tiny["parts"][1], 25.0)         # -50% drawdown, but net cash is 50% of value
        scores = [x["score"] for x in out]
        self.assertEqual(scores, sorted(scores, reverse=True))

    def test_render_is_deterministic(self):
        (res, p) = self.triage()
        self.assertEqual(discrepancy.render_triage(*res, p), discrepancy.render_triage(*res, p))


# ---------------------------------------------------------------------------------------------- dislocation SQL
class DislocationSQL(unittest.TestCase):
    def test_selftest_finds_exactly_the_planted_names(self):
        out = ds.selftest()
        self.assertEqual([r[0] for r in out["air_pocket"][1]], ["AAA"])
        self.assertEqual([r[0] for r in out["breakout"][1]], ["CCC"])
        self.assertEqual([r[0] for r in out["washout"][1]], ["BBB"])
        self.assertEqual(out["breadth"][1][0][:3], (5, 1, 1))  # PENNY, the warrant and the lowercase symbol excluded
        self.assertEqual([r[0] for r in out["pulse_extreme"][1]], ["AAA"])

    def test_thin_baseline_is_not_an_air_pocket(self):
        # 2026-11-27: a symbol fell 28.9% on 113.65x a previous session that traded about $10k.
        con = sqlite3.connect(":memory:")
        ds.fixture(con, "prev", [("THIN", 48.13, 200.0, 48.13), ("LIQ", 50.0, 100_000.0, 50.0)])
        ds.fixture(con, "today", [("THIN", 34.23, 32_000.0, 34.23), ("LIQ", 39.0, 400_000.0, 39.0)])
        _, rows = ds.validate(ds.pulse("today", "prev")["extreme_air_pocket"], con)
        self.assertEqual([r[0] for r in rows], ["LIQ"])

    def test_validator_is_read_only_and_names_are_checked(self):
        for bad in ("DROP TABLE grouped", "SELECT 1; SELECT 2", "WITH x AS (SELECT 1) DELETE FROM grouped"):
            with self.subTest(bad), self.assertRaises(ValueError):
                ds.validate(bad)
        with self.assertRaises(ValueError):
            ds.pulse("grouped; DROP TABLE x", "p")

    def test_workspace_schema_and_budget(self):
        self.assertEqual(ds.COLUMNS, ("T", "v", "vw", "o", "c", "h", "l", "t_2", "n"))  # as stored 2026-11-28
        mb, ok = ds.budget(21, 12000)
        self.assertTrue(ok)
        self.assertLess(mb, ds.WORKSPACE_MB)

    def test_cli_prints_validated_sql(self):
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            self.assertEqual(ds.main(["x", "pulse"]), 0)
            self.assertEqual(ds.main(["x", "full", "--today", "g0", "--history", ",".join(f"g{i}" for i in range(1, 21))]), 0)
        self.assertIn("drop_table", out.getvalue())
        self.assertEqual(out.getvalue().count("-- washout"), 1)


# ---------------------------------------------------------------------------------------------- portfolio stress
class PortfolioStress(unittest.TestCase):
    def test_templates_from_the_archive(self):
        t = {x["name"]: x for x in portfolio_stress.template_stats(HIST)}
        g = t["2008 Credit Freeze"]
        self.assertEqual((g["peak"], g["trough"]), ("2007-10", "2009-03"))
        self.assertAlmostEqual(g["fall"], HIST.spx[mr.mkey("2009-03")] / HIST.spx[mr.mkey("2007-10")] - 1)
        for x in t.values():
            self.assertLess(x["fall"], 0)

    def test_positions_parse_and_beta(self):
        d = pathlib.Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, d)
        p = d / "positions.md"
        p.write_text("| Ticker | Bought | Size at cost |\n|---|---|---|\n| ABC | 2026-12-01, $10 | 3% |\n")
        self.assertEqual(portfolio_stress.positions(p), {"ABC": 0.03})
        self.assertEqual(portfolio_stress.positions(ROOT / "portfolio" / "positions.md"), {})
        m = {k: 0.01 * math.sin(k) for k in range(40)}
        s = {k: 2 * v for k, v in m.items()}
        b, n = portfolio_stress.beta(s, m)
        self.assertAlmostEqual(b, 2.0)
        self.assertIsNone(portfolio_stress.beta({k: s[k] for k in range(10)}, m)[0])
        self.assertAlmostEqual(portfolio_stress.corr(s, m)[0], 1.0)

    def test_repo_book_flags_the_shared_florida_risk(self):
        with no_network():
            b = portfolio_stress.build(ROOT / "watchlist" / "prices" / "2026-11-27.csv")
        self.assertTrue(b["hypothetical"])
        single = sum(n["weight"] for n in b["names"] if n["single"])
        self.assertLessEqual(single, load_config()["limits"]["max_all_single_event_companies"])
        text = portfolio_stress.render(b)
        self.assertIn("risk tag: florida_hurricane | AII, HCI, SLDE", text)
        self.assertIn("SHARED RISK", text)
        # Changed 2026-11-28: betas come from 2-year daily closes, so none is assumed any more.
        self.assertNotIn("ASSUMED", text)
        self.assertIn("Downside beta (down days)", text)
        self.assertTrue(all(n["basis"] == "daily" and not n["beta_assumed"] for n in b["names"]))
        self.assertEqual(b["clusters"], [["SEIC", "TROW"]])
        self.assertEqual(check_coverage.crlf_problems(ROOT / "portfolio" / "risk_tags.csv"), [])


# ---------------------------------------------------------------------------------------------- discovery A-H
class DiscoveryFacets(unittest.TestCase):
    GOOD = {"date": "2026-12-01", "lens": "A", "ticker": "BBB", "market_cap_mn": "", "status": "staged",
            "primary_signal": "x", "rejection_or_kill_reason": "", "screen_query": "q"}

    def test_a_to_h_valid_and_old_letters_still_valid(self):
        self.assertEqual(discovery.LENSES, tuple("ABCDEFGH"))
        for lens in "ABCDEFGH":
            with self.subTest(lens):
                self.assertEqual(discovery.validate_row(dict(self.GOOD, lens=lens)), [])
        self.assertTrue(discovery.validate_row(dict(self.GOOD, lens="I")))
        self.assertEqual(set(discovery.FACET_NAMES), set(discovery.LENSES))
        self.assertEqual(set(discovery.OLD_LENSES), set("ABCDE"))
        self.assertEqual(set(discrepancy.FACETS), set(discovery.LENSES))

    def test_calibration_lens_table_has_eight_rows(self):
        table, _ = calibration_audit.lens_metrics([])
        self.assertEqual(list(table), list("ABCDEFGH"))


# ---------------------------------------------------------------------------------------------- calibration
class CalibrationIntegration(unittest.TestCase):
    def test_repo_audit_has_the_new_sections(self):
        with no_network():
            text = calibration_audit.audit(as_of=date(2026, 11, 27))
        for n in range(1, 9):
            self.assertIn(f"## {n}. ", text)
        self.assertIn("MIAX (32.51-35.21)", text)
        self.assertEqual(text, calibration_audit.audit(as_of=date(2026, 11, 27)))

    def test_fixture_root_without_coverage_still_audits(self):
        d = pathlib.Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, d)
        (d / "watchlist").mkdir()
        (d / "watchlist" / "history.csv").write_text(
            "date,ticker,price,buy_below,trim_above,expected,compounded,worst,rating,gap_to_buy_below,model_price_date\n"
            "2026-11-24,AAA,1,1,1,0,0,0,WATCH,0.1,2026-11-24\n")
        text = calibration_audit.audit(d)
        self.assertIn("## 6. Asymmetry matrix", text)
        self.assertIn("none yet (no coverage models", text)


# ---------------------------------------------------------------------------------------------- legacy names
class LegacyReadmission(unittest.TestCase):
    def test_master_rows_and_crlf(self):
        self.assertEqual(check_coverage.crlf_problems(ROOT / "watchlist" / "master.csv"), [])
        with open(ROOT / "watchlist" / "master.csv", newline="") as fh:
            m = {r["ticker"]: r for r in csv.DictReader(fh)}
        for t in ("DECK", "DHR", "GRBK", "NFLX", "PCTY"):
            with self.subTest(t):
                self.assertEqual(m[t]["status"], "LEGACY_REVALUE")
        self.assertEqual(m["GNTX"]["status"], "RATED")              # valued 2026-11-28 (report-2026-11-28.md)
        self.assertEqual(m["INTU"]["status"], "EXCLUDED")           # FTC finding 2024-01-22: out until 2027-01-22
        self.assertIn("2027-01-22", m["INTU"]["next_step"])
        self.assertIn("Small-Cap Tier", m["EIKN"]["next_step"])
        # Promoted 2026-11-28: market value $296.4M and 20-day average trading $2.66M (Massive) clear the Small-Cap Tier.
        self.assertEqual(m["EIKN"]["status"], "CANDIDATE")

    def test_every_tracked_name_has_a_close_on_2026_11_27(self):
        with open(ROOT / "watchlist" / "prices" / "2026-11-27.csv", newline="") as fh:
            have = {r["ticker"] for r in csv.DictReader(fh)}
        for t in ("DECK", "DHR", "GNTX", "GRBK", "NFLX", "PCTY"):
            self.assertIn(t, have)


class DailyWatchIdempotent(unittest.TestCase):
    """A copy of framework-v2: two runs on 2026-11-27 leave the same bytes and no duplicate history rows."""

    def test_two_runs_same_bytes(self):
        d = pathlib.Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, d)
        fv = d / "framework-v2"
        shutil.copytree(ROOT, fv, ignore=shutil.ignore_patterns("__pycache__", "*.pdf"))
        shutil.copytree(ROOT.parent / "data" / "history", d / "data" / "history")
        # The newest committed close and its report (2026-12-01: pinned to 2026-11-27, it broke as soon as
        # master.csv moved on, although the run itself was idempotent).
        prices = max((fv / "watchlist" / "prices").glob("*.csv"))
        files = [fv / "watchlist" / "daily" / f"{prices.stem}.md", fv / "watchlist" / "history.csv",
                 fv / "watchlist" / "master.csv"]
        snap = [f.read_bytes() for f in files]
        for _ in range(2):
            r = subprocess.run([sys.executable, str(fv / "tools" / "daily_watch.py"), str(prices)],
                               capture_output=True, text=True, cwd=fv)
            self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
            self.assertIn("0 history row(s) added", r.stdout)
            self.assertEqual([f.read_bytes() for f in files], snap)   # the committed bytes, unchanged
        hist = (fv / "watchlist" / "history.csv").read_bytes().split(b"\r\n")
        keys = [tuple(ln.split(b",")[:2]) for ln in hist[1:] if ln]
        self.assertEqual(len(keys), len(set(keys)))
        for f in check_coverage.CRLF_FILES:
            if (fv / f).exists():
                self.assertEqual(check_coverage.crlf_problems(fv / f), [], f)


if __name__ == "__main__":
    unittest.main()
