"""Live activation (2026-11-28): the 22-ETF tape and its pulse, the 2-year daily bars and update_bars.py, daily and
downside betas with return clusters, the catalyst radar, and the check_coverage wiring for the new files.

Every test is offline: fixtures live in temp folders, and the repo files are only read (update_bars on the repo's own
2026-11-27 closes is a no-op because every bar is already there)."""
import contextlib
import io
import math
import pathlib
import shutil
import socket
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

import calibration_audit  # noqa: E402
import csv  # noqa: E402
import json  # noqa: E402
import catalyst_radar  # noqa: E402
import check_coverage  # noqa: E402
import discrepancy  # noqa: E402
import macro_regime as mr  # noqa: E402
import portfolio_stress as ps  # noqa: E402
import update_bars  # noqa: E402
from engine.__main__ import run  # noqa: E402

DAY = date(2026, 11, 27)


def no_network():
    return mock.patch.object(socket, "socket", side_effect=AssertionError("network call"))


def tmp(test):
    d = pathlib.Path(tempfile.mkdtemp())
    test.addCleanup(shutil.rmtree, d)
    return d


def market_series(n=300):
    """Deterministic daily log returns with both up and down days of more than 1%."""
    return {f"d{i:04d}": 0.02 * math.sin(i * 0.7) + 0.004 * math.cos(i * 1.9) for i in range(n)}


# ------------------------------------------------------------------------------------------------ the tape
class MarketTape(unittest.TestCase):
    HEAD = "date,ticker,close,day_value_mn,source\r\n"

    def test_repo_tape_is_clean_and_complete(self):
        self.assertEqual(mr.tape_problems(mr.TAPE), [])
        self.assertEqual(check_coverage.crlf_problems(mr.TAPE), [])
        tape = mr.read_tape()
        # Dynamic (2026-12-02): every watchlist/prices/ day since the tape began (2026-11-25) has a tape day, and
        # nothing else does. The two original days stay pinned below by their values.
        days = sorted(f.stem for f in (ROOT / "watchlist" / "prices").glob("*.csv") if f.stem >= "2026-11-25")
        self.assertEqual(sorted(tape), days)
        self.assertLessEqual({"2026-11-25", "2026-11-27"}, set(tape))
        for d in tape:
            self.assertEqual(set(tape[d]), set(mr.TAPE_TICKERS))
        self.assertEqual(len(mr.TAPE_TICKERS), 22)
        self.assertEqual(tape["2026-11-27"]["SPY"], 728.32)

    def test_append_is_idempotent_and_refuses_conflicts(self):
        path = tmp(self) / "macro" / "market_tape.csv"
        rows = self.HEAD + "2026-12-01,SPY,700.5,1000.0,test\r\n2026-12-01,XLU,40.25,50.0,test\r\n"
        self.assertEqual(mr.append_tape(rows, path), (2, 0))
        before = path.read_bytes()
        self.assertEqual(mr.append_tape(rows, path), (0, 2))               # same rows again: nothing written
        self.assertEqual(path.read_bytes(), before)
        self.assertEqual(mr.tape_problems(path), [])
        for bad, why in ((self.HEAD + "2026-12-01,SPY,701,1000.0,test\r\n", "already recorded"),
                         (self.HEAD + "2026-11-30,XLK,150,10,test\r\n", "append-only"),
                         (self.HEAD + "2026-12-02,ARKK,50,10,test\r\n", "not one of the 22"),
                         (self.HEAD + "2026-12-02,XLK,150,10,test\r\n2026-12-02,XLK,151,10,test\r\n", "already recorded")):
            with self.subTest(why):
                with self.assertRaisesRegex(ValueError, why):
                    mr.append_tape(bad, path)
                self.assertEqual(path.read_bytes(), before)                 # a refused batch writes nothing

    def test_problems_catch_lf_duplicates_and_bad_values(self):
        path = tmp(self) / "t.csv"
        path.write_bytes(b"date,ticker,close,day_value_mn,source\n2026-12-01,SPY,1,1,x\n")
        self.assertTrue(any("CRLF" in p for p in mr.tape_problems(path)))
        path.write_bytes(self.HEAD.encode() + b"2026-12-01,SPY,1,1,x\r\n2026-12-01,SPY,1,1,x\r\n"
                         b"2026-12-01,QQQ,-1,1,x\r\n2026-12-01,ARKK,1,1,x\r\n2026-12-01,IWM,1,1,\r\n")
        text = " | ".join(mr.tape_problems(path))
        for want in ("duplicate", "positive number", "not one of the 22", "no source"):
            self.assertIn(want, text)

    def test_pulse_on_the_repo_tape(self):
        p = mr.tape_pulse(mr.read_tape(), DAY)
        self.assertEqual((p["from"], p["to"], p["sessions"]), ("2026-11-25", "2026-11-27", 1))
        self.assertAlmostEqual(p["change"]["SPY"], 728.32 / 716.7 - 1)
        self.assertAlmostEqual(p["credit"][0], 76.61 / 91.66)
        self.assertAlmostEqual(p["size"][0], 273.79 / 728.32)
        self.assertEqual(p["strongest"][0][1], "XLK")
        self.assertEqual({t for _, t in p["weakest"]}, {"XLU", "XLV", "XLP"})
        self.assertEqual(p["missing"], [])
        self.assertIsNone(mr.tape_pulse(mr.read_tape(), date(2026, 11, 25)))   # one date: no change to show

    def test_regime_report_prints_the_pulse_offline(self):
        args = mock.Mock(data_dir=str(mr.DATA), ledger=str(mr.LEDGER), as_of=DAY, min_episodes=5, gap_months=24,
                         tape=str(mr.TAPE))
        with no_network():
            a, b = mr.build(args, "regime"), mr.build(args, "regime")
        self.assertEqual(a, b)
        self.assertIn("## Live Cross-Asset & Sector Pulse", a)
        self.assertIn("NOT_ENTITLED", a)                                    # I:VIX is not on the plan: said, not guessed
        args.tape = str(tmp(self) / "none.csv")
        self.assertIn("## Live Cross-Asset & Sector Pulse", mr.build(args, "regime"))


# ------------------------------------------------------------------------------------------------ daily bars
class UpdateBars(unittest.TestCase):
    def fixture(self):
        r = tmp(self)
        (r / "watchlist" / "prices").mkdir(parents=True)
        (r / "watchlist" / "bars_2y").mkdir()
        (r / "macro").mkdir()
        (r / "coverage" / "AAA").mkdir(parents=True)
        (r / "coverage" / "AAA" / "model.json").write_text("{}")
        (r / "watchlist" / "master.csv").write_bytes(b"ticker,status\r\nAAA,RATED\r\nBBB,CANDIDATE\r\n")
        (r / "watchlist" / "prices" / "2026-12-01.csv").write_text("ticker,close,source\nAAA,12.340,feed\nBBB,3,feed\n")
        (r / "macro" / "market_tape.csv").write_bytes(b"date,ticker,close,day_value_mn,source\r\n"
                                                     b"2026-12-01,SPY,700.10,1,tape\r\n")
        for t, c in (("SPY", "699"), ("AAA", "12")):
            (r / "watchlist" / "bars_2y" / f"{t}.csv").write_text(f"date,close,source\n2026-11-30,{c},backfill\n")
        return r

    def test_appends_once_and_keeps_the_close_as_written(self):
        r = self.fixture()
        app, skip, prob = update_bars.update("2026-12-01", r)
        self.assertEqual((app, skip, prob), (["SPY", "AAA"], [], []))
        self.assertTrue((r / "watchlist" / "bars_2y" / "AAA.csv").read_text().endswith("2026-12-01,12.340,feed\n"))
        self.assertIn("2026-12-01,700.10,tape\n", (r / "watchlist" / "bars_2y" / "SPY.csv").read_text())
        snap = {p.name: p.read_bytes() for p in (r / "watchlist" / "bars_2y").glob("*.csv")}
        self.assertEqual(update_bars.update("2026-12-01", r), ([], ["SPY", "AAA"], []))
        self.assertEqual({p.name: p.read_bytes() for p in (r / "watchlist" / "bars_2y").glob("*.csv")}, snap)
        self.assertEqual(update_bars.bars_problems(r), [])
        self.assertFalse((r / "watchlist" / "bars_2y" / "BBB.csv").exists())    # unvalued names get no file

    def test_conflict_order_and_missing_backfill_are_problems(self):
        r = self.fixture()
        update_bars.update("2026-12-01", r)
        (r / "watchlist" / "prices" / "2026-12-01.csv").write_text("ticker,close,source\nAAA,12.5,feed\n")
        before = (r / "watchlist" / "bars_2y" / "AAA.csv").read_bytes()
        _, _, prob = update_bars.update("2026-12-01", r)
        self.assertTrue(any("already has close" in p for p in prob))
        self.assertEqual((r / "watchlist" / "bars_2y" / "AAA.csv").read_bytes(), before)
        (r / "watchlist" / "prices" / "2026-11-29.csv").write_text("ticker,close,source\nAAA,11,feed\n")
        self.assertTrue(any("append-only" in p for p in update_bars.update("2026-11-29", r)[2]))
        (r / "watchlist" / "bars_2y" / "AAA.csv").unlink()
        prob = update_bars.update("2026-12-01", r)[2]
        self.assertTrue(any("backfill" in p for p in prob))
        self.assertTrue(any("AAA.csv: missing" in p for p in update_bars.bars_problems(r)))

    def test_bars_problems_catch_bad_files(self):
        r = self.fixture()
        (r / "watchlist" / "bars_2y" / "AAA.csv").write_text("date,close,source\n2026-11-30,12,x\n2026-11-30,12,x\n"
                                                             "2026-12-01,-1,x\n2026-12-02,1,\n")
        (r / "watchlist" / "bars_2y" / "SPY.csv").write_bytes(b"date,close,source\r\n2026-11-30,1,x\r\n")
        text = " | ".join(update_bars.bars_problems(r))
        for want in ("not after", "positive number", "no source", "CR characters"):
            self.assertIn(want, text)

    def test_repo_bars_are_clean_and_current(self):
        self.assertEqual(update_bars.bars_problems(ROOT), [])
        # Dynamic (2026-12-02): every coverage model is a valued master.csv row, whatever their number.
        valued = update_bars.valued_tickers()
        self.assertEqual(set(valued), {p.parent.name for p in (ROOT / "coverage").glob("*/model.json")})
        app, skip, prob = update_bars.update(DAY.isoformat())             # a no-op: every 2026-11-27 bar is there
        self.assertEqual((app, len(skip), prob), ([], len(valued) + 1, []))   # every valued name + SPY
        rows = update_bars.read_bars(ROOT / "watchlist" / "bars_2y" / "SPY.csv")
        later = sorted(f.stem for f in (ROOT / "watchlist" / "prices").glob("*.csv") if f.stem > DAY.isoformat())
        # 501 rows from the 2026-11-28 backfill (2024-11-27..2026-11-27), then one row per later prices file
        self.assertEqual((rows[0][0], rows[-1][0], len(rows)),
                         ("2024-11-27", (later or [DAY.isoformat()])[-1], 501 + len(later)))
        for t in ("ACGL", "HCI", "MSFT"):                                  # bars are never the drawdown anchors file
            self.assertNotEqual((ROOT / "coverage" / t / "prices.csv").read_bytes()[:40],
                                (ROOT / "watchlist" / "bars_2y" / f"{t}.csv").read_bytes()[:40])


# ------------------------------------------------------------------------------------------------ betas
class DailyBetas(unittest.TestCase):
    def test_daily_and_downside_beta_on_a_known_series(self):
        m = market_series()
        s = {k: 2 * v for k, v in m.items()}
        b, n = ps.beta(s, m, min_n=ps.MIN_DAYS)
        self.assertAlmostEqual(b, 2.0)
        self.assertEqual(n, 300)
        bd, nd = ps.downside_beta(s, m)
        self.assertAlmostEqual(bd, 2.0)
        self.assertGreaterEqual(nd, ps.MIN_DOWN_DAYS)
        asym = {k: (v if v > 0 else 3 * v) for k, v in m.items()}          # falls 3x on down days, 1x on up days
        self.assertGreater(ps.downside_beta(asym, m)[0], ps.beta(asym, m, min_n=ps.MIN_DAYS)[0])
        self.assertIsNone(ps.beta({k: s[k] for k in list(s)[:30]}, m, min_n=ps.MIN_DAYS)[0])

    def test_downside_beta_needs_enough_down_days(self):
        m = {f"d{i:03d}": 0.001 * math.sin(i) for i in range(200)}         # no day falls 1%
        self.assertEqual(ps.downside_beta(m, m), (None, 0))

    def test_daily_returns_and_clusters(self):
        r = ps.daily_returns([("a", 100.0), ("b", 110.0), ("c", 99.0)])
        self.assertAlmostEqual(r["b"], math.log(1.1))
        self.assertAlmostEqual(r["c"], math.log(0.9))
        pairs = [("A", "B", 0.70, 100), ("B", "C", 0.65, 100), ("D", "E", 0.30, 100), ("F", "G", -0.61, 100),
                 ("H", "I", None, 5), ("J", "K", 0.5999, 100)]
        self.assertEqual(ps.clusters(pairs), [["A", "B", "C"], ["F", "G"]])
        self.assertEqual(ps.CORR_FLAG, 0.60)                                 # user-approved threshold, 2026-11-28

    def test_repo_betas_come_from_daily_bars(self):
        with no_network():
            b = ps.build(ROOT / "watchlist" / "prices" / "2026-11-27.csv")
        names = {n["ticker"]: n for n in b["names"]}
        self.assertEqual(b["spy_days"], 500)
        self.assertEqual(set(names), set(update_bars.valued_tickers()))     # dynamic (2026-12-02)
        for t, n in names.items():
            with self.subTest(t):
                self.assertEqual(n["basis"], "daily")
                self.assertFalse(n["beta_assumed"])
                self.assertGreaterEqual(n["beta_n"], ps.MIN_DAYS)
                self.assertIsNotNone(n["beta_down"])
        self.assertEqual(names["AII"]["beta_n"], 391)                        # listed 2025-05-08
        self.assertEqual(b["clusters"], [["SEIC", "TROW"]])
        flagged = [(a, c) for a, c, r, _ in b["pairs"] if r is not None and abs(r) >= ps.CORR_FLAG]
        self.assertEqual(flagged, [("SEIC", "TROW")])
        text = ps.render(b)
        self.assertIn("SEIC/TROW 0.64 (500 days)", text)
        self.assertIn("Risk tag florida_hurricane (AII, HCI, SLDE): average pairwise rho", text)


# ------------------------------------------------------------------------------------------------ catalyst radar
class CatalystRadar(unittest.TestCase):
    MASTER = ("ticker,status,next_event_date,next_event,next_step\r\n"
              "AAA,CANDIDATE,2026-12-05,readout,measure implied move by 2026-12-01\r\n"
              "BBB,NOT_ENOUGH_EVIDENCE,2026-11-20,court ruling,record the ruling\r\n"
              "CCC,EXCLUDED,,,FTC finding 2024-03-01: excluded until 2027-03-01\r\n"
              "DDD,CANDIDATE,,,find a date\r\n"
              "EEE,OUT_OF_UNIVERSE,2026-12-02,ignored,ignored by 2026-12-03\r\n"
              "FFF,LEGACY_REVALUE,2027-03-01,too far,re-value\r\n")

    def fixture(self):
        r = tmp(self)
        (r / "watchlist" / "prices").mkdir(parents=True)
        (r / "events").mkdir()
        (r / "watchlist" / "master.csv").write_text(self.MASTER)
        (r / "watchlist" / "prices" / "2026-11-27.csv").write_text("ticker,close,source\nAAA,5,x\n")
        (r / "events" / "calendar.csv").write_text("date,ticker,event,market_expects,our_view,source,added\n"
                                                   "2026-12-10 (est.),GGG,earnings,move 5%,none,x,2026-11-27\n")
        return r

    def test_fixture_items_deadlines_passed_and_expiries(self):
        r = catalyst_radar.radar(self.fixture())
        self.assertEqual(r["as_of"], DAY)                                    # defaults to the latest prices file
        got = [(str(x["date"]), x["ticker"], x["kind"]) for x in r["items"]]
        self.assertEqual(got, [("2026-12-01", "AAA", "deadline"), ("2026-12-05", "AAA", "event"),
                               ("2026-12-10", "GGG", "event")])
        self.assertIn("(est.)", r["items"][2]["what"])
        self.assertEqual([(x["ticker"], x["days"]) for x in r["passed"]], [("BBB", -7)])
        self.assertEqual([(x["ticker"], str(x["date"]), x["days"]) for x in r["expiries"]],
                         [("CCC", "2027-03-01", 94)])
        self.assertEqual([x["ticker"] for x in r["queue"]], ["AAA"])
        self.assertEqual(r["undated"], 1)                                    # DDD only (CCC is EXCLUDED, FFF is dated)
        text = catalyst_radar.render(r)
        self.assertIn("PASSED 2026-11-20 (7 days ago): BBB", text)
        self.assertIn("| 2027-03-01 | 94 | CCC | EXCLUDED |", text)
        self.assertNotIn("EEE", text)                                        # out-of-universe names stay out

    def test_window_length_is_a_parameter(self):
        r = catalyst_radar.radar(self.fixture(), DAY, days=5)
        self.assertEqual([x["ticker"] for x in r["items"]], ["AAA"])         # only the 2026-12-01 deadline

    def test_empty_root(self):
        self.assertIn("none yet", catalyst_radar.render(catalyst_radar.radar(tmp(self))))

    def test_repo_radar_counts_down_intu_and_is_deterministic(self):
        with no_network():
            a = catalyst_radar.radar(ROOT, DAY)
            t1, t2 = catalyst_radar.render(a), catalyst_radar.render(catalyst_radar.radar(ROOT, DAY))
        self.assertEqual(t1, t2)
        intu = [x for x in a["expiries"] if x["ticker"] == "INTU"]
        self.assertEqual([(str(x["date"]), x["days"]) for x in intu], [("2027-01-22", 56)])
        self.assertEqual(catalyst_radar.radar(ROOT, date(2026, 11, 30))["expiries"][0]["days"], 53)
        days = {x["ticker"]: x["days"] for x in a["items"] if x["kind"] == "event"}
        # Dynamic (2026-12-02): each name's days-to-event comes from its master.csv date (HALO moved to its trial's end).
        with open(ROOT / "watchlist" / "master.csv", newline="") as fh:
            when = {r["ticker"]: r["next_event_date"] for r in csv.DictReader(fh)}
        for t in ("HALO", "KURA"):
            self.assertEqual(days[t], (date.fromisoformat(when[t]) - DAY).days, t)
        v = {x["ticker"]: x for x in a["velocity"]}
        self.assertEqual(set(v), set(update_bars.valued_tickers()))         # dynamic (2026-12-02)
        self.assertFalse(v["AII"]["model_changed"])                          # moved on price alone
        self.assertAlmostEqual(v["AII"]["change"], v["AII"]["price_only"], places=3)
        self.assertTrue(v["HCI"]["model_changed"])                           # buy-below 163.03 -> 149.97 (model rebuilt)
        # Regression (2026-11-28): MSFT's buy-below moved 232.19 -> 232.20 with the price (buybacks at market), which
        # the first draft called a rebuilt model.
        self.assertFalse(v["MSFT"]["model_changed"])
        ch = [x["change"] for x in a["velocity"] if x["change"] is not None]
        self.assertEqual(ch, sorted(ch))
        self.assertIsNone(a["velocity"][-1]["change"])                     # GNTX: one history date, sorted last
        self.assertTrue(all(x["flag"] == "ok" for x in a["freshness"]))
        self.assertIn("KURA", [x["ticker"] for x in a["queue"]])

    def test_cli_and_calibration_audit_section(self):
        out = io.StringIO()
        with contextlib.redirect_stdout(out), no_network():
            self.assertEqual(catalyst_radar.main(["x", "--as-of", "2026-11-27"]), 0)
        self.assertIn("# Catalyst, velocity and expiry radar as of 2026-11-27", out.getvalue())
        text = calibration_audit.audit(ROOT, DAY)
        self.assertIn("## 9. Catalyst, velocity and expiry radar", text)
        self.assertIn("INTU 2027-01-22 (56 days)", text)
        self.assertIn("14 of 14 from daily closes", text)  # SBC valued 2026-12-01
        self.assertIn("Return clusters (|rho| >= 0.60): SEIC + TROW.", text)


# ------------------------------------------------------------------------------------------------ triage wording
class BlankIsNotZero(unittest.TestCase):
    def test_unmeasured_insider_buying_is_not_called_none(self):
        """Regression (2026-11-28): a blank insider field printed "no open-market insider buying" in the sweep."""
        pts, text = discrepancy.alignment({"insider_buyers_90d": ""})
        self.assertEqual((pts, text), (0.0, "insider buying not measured"))
        self.assertEqual(discrepancy.alignment({"insider_buyers_90d": "0"})[1], "no open-market insider buying")
        pts, text = discrepancy.alignment({"insider_buyers_90d": "9", "insider_buy_value_90d_usd": "1257800"})
        self.assertEqual(pts, 10)
        self.assertIn("cluster buying: 9 insiders", text)


# ------------------------------------------------------------------------------------------------ user decisions
class UserDecisions20261128(unittest.TestCase):
    def rows(self, name):
        with open(ROOT / "watchlist" / name, newline="") as fh:
            return list(csv.DictReader(fh))

    def test_jkhy_accepted_as_candidate(self):
        m = {r["ticker"]: r for r in self.rows("master.csv")}
        j = m["JKHY"]
        self.assertEqual((j["status"], j["sector"], j["worst_drawdown_2y"]), ("CANDIDATE", "compounder", "-0.3592"))
        self.assertIn("valuation-3y", j["next_step"])
        self.assertEqual(check_coverage.crlf_problems(ROOT / "watchlist" / "master.csv"), [])
        log = [r for r in self.rows("discovery_log.csv") if r["ticker"] == "JKHY"]
        self.assertEqual([r["status"] for r in log], ["staged", "promoted"])   # append-only: the staged row stays
        self.assertEqual([r["tier"] for r in self.rows("compounder_scores.csv") if r["ticker"] == "JKHY"], ["Unscored"])
        with open(ROOT / "watchlist" / "prices" / "2026-11-27.csv", newline="") as fh:
            self.assertEqual({r["ticker"]: r["close"] for r in csv.DictReader(fh)}["JKHY"], "182.035")

    def test_hci_hold_cleared_and_still_watch(self):
        c = json.loads((ROOT / "coverage" / "HCI" / "model.json").read_text())
        self.assertNotIn("hold_reason", c)
        _, _, r = run(c, today=date(2026, 11, 28))
        d = r["decision"]
        self.assertEqual(d["rating"], "WATCH")
        failed = [n for n, ok, _ in d["gates"] if not ok]
        self.assertEqual(failed, ["price at or below buy-below", "compounded return high enough"])
        self.assertFalse(d["buy_window"]["exists"])                           # strict Gate 4: no price opens one
        self.assertAlmostEqual(r["buy_below"], 149.76, places=2)                # no input changed
        latest = sorted((ROOT / "coverage" / "HCI").glob("report-*.md"))[-1]
        self.assertEqual(latest.name, "report-2026-11-28.md")
        self.assertIn("| Implied stub per share (the rest of HCI) | $148.27 | $128.96 | $106.14 |", latest.read_text())


# ------------------------------------------------------------------------------------------------ check_coverage
class CoverageWiring(unittest.TestCase):
    def test_new_files_are_checked(self):
        self.assertIn("macro/market_tape.csv", check_coverage.CRLF_FILES)
        self.assertEqual(check_coverage.check_ledgers(check_coverage.master_rows()), [])

    def test_a_broken_tape_or_bars_file_fails_the_check(self):
        r = tmp(self)
        shutil.copytree(ROOT / "watchlist", r / "watchlist", ignore=shutil.ignore_patterns("daily"))
        shutil.copytree(ROOT / "macro", r / "macro")
        shutil.copytree(ROOT / "coverage", r / "coverage", ignore=shutil.ignore_patterns("*.pdf"))
        master = check_coverage.master_rows()
        self.assertEqual(check_coverage.check_ledgers(master, r), [])
        tape = r / "macro" / "market_tape.csv"
        raw = tape.read_bytes()
        last = max(ln.split(b",")[0] for ln in raw.split(b"\r\n")[1:] if ln).decode()
        line = raw.count(b"\r\n") + 1                         # the appended row's line number (dynamic, 2026-12-02)
        tape.write_bytes(raw + f"{last},SPY,1,1,dup\r\n".encode())
        victim = sorted(update_bars.valued_tickers(r))[-1]
        (r / "watchlist" / "bars_2y" / f"{victim}.csv").unlink()
        text = " | ".join(check_coverage.check_ledgers(master, r))
        self.assertIn(f"macro/market_tape.csv: line {line}: duplicate", text)
        self.assertIn(f"watchlist/bars_2y/{victim}.csv: missing", text)


if __name__ == "__main__":
    unittest.main()
