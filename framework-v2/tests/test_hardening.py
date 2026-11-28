"""Tests for the 2026-11-28 hardening pass: Gate 7 on a past event, New York default dates,
tools/implied_move.py, and the sync_watchlist / csvrow / update_report edge cases.
Each regression test here fails on the code before the fix."""
import contextlib
import csv
import io
import json
import math
import pathlib
import shutil
import subprocess
import sys
import tempfile
import unittest
from datetime import date, datetime, timezone
from unittest import mock

ROOT = pathlib.Path(__file__).resolve().parent.parent
TOOLS = ROOT / "tools"
for p in (str(ROOT), str(TOOLS)):
    if p not in sys.path:
        sys.path.insert(0, p)

import csvrow  # noqa: E402
import implied_move as im  # noqa: E402
import sync_watchlist  # noqa: E402
import update_report  # noqa: E402
from engine import common  # noqa: E402
from engine.common import decide, load_config, summarize  # noqa: E402

SCREEN = ROOT / "screens" / "2026-11-24-finviz-implied-move"
CFG = load_config()
SCEN = {"bad": {"prob": 0.2, "price": 6}, "good": {"prob": 0.8, "price": 20}}


def model(**kw):
    c = {"type": "growth", "price": 10.0, "price_date": "2026-11-24", "worst_drawdown_2y": -0.35,
         "drawdown_since": "2021-11-24", "next_event_date": "2027-02-20"}
    c.update(kw)
    return c


def gate(d, name):
    return next((ok, why) for n, ok, why in d["gates"] if n == name)


G7 = "implied move known before a near event"


class FakeUTCDate(date):
    """The container clock: UTC Saturday 2026-11-28."""
    @classmethod
    def today(cls):
        return date(2026, 11, 28)


class FakeNYClock(datetime):
    """2026-11-28 02:45 UTC, which is Friday 2026-11-27 21:45 in New York."""
    @classmethod
    def now(cls, tz=None):
        t = datetime(2026, 11, 28, 2, 45, tzinfo=timezone.utc)
        return t.astimezone(tz) if tz else t.replace(tzinfo=None)


@contextlib.contextmanager
def after_utc_midnight():
    with mock.patch.object(common, "date", FakeUTCDate), mock.patch.object(common, "datetime", FakeNYClock):
        yield


class Gate7PastEvent(unittest.TestCase):
    def test_past_event_with_stale_implied_move_fails(self):
        """Old code: an event 5 days before the price date with an old implied_move passed Gate 7."""
        r = summarize(10, SCEN)
        c = model(next_event_date="2026-11-19", implied_move=0.08)
        d = decide(c, r, [], CFG, date(2026, 11, 25))
        ok, why = gate(d, G7)
        self.assertFalse(ok)
        self.assertEqual(d["rating"], "WATCH")
        self.assertIn("event 2026-11-19 already passed (5 days before price_date)", why)
        self.assertIn("record outcome and update next_event_date", why)

    def test_past_event_without_implied_move_fails_with_same_message(self):
        d = decide(model(next_event_date="2026-11-23"), summarize(10, SCEN), [], CFG, date(2026, 11, 25))
        self.assertIn("already passed (1 days before price_date)", gate(d, G7)[1])

    def test_event_on_price_date_with_implied_move_still_passes(self):
        d = decide(model(next_event_date="2026-11-24", implied_move=0.05), summarize(10, SCEN), [], CFG,
                   date(2026, 11, 25))
        self.assertTrue(gate(d, G7)[0])
        self.assertEqual(d["rating"], "BUY")

    def test_no_coverage_model_has_a_past_event(self):
        for f in sorted((ROOT / "coverage").glob("*/model.json")):
            c = json.loads(f.read_text())
            with self.subTest(f.parent.name):
                self.assertGreaterEqual(date.fromisoformat(c["next_event_date"]),
                                        date.fromisoformat(c["price_date"]))


class NewYorkDefaultDate(unittest.TestCase):
    def test_ny_today_is_friday_when_utc_is_saturday(self):
        with after_utc_midnight():
            self.assertEqual(common.ny_today(), date(2026, 11, 27))

    def test_decide_defaults_to_new_york_date(self):
        """Price 30 days old in New York passes the 30-day gate; old code used UTC (31 days) and failed."""
        r = summarize(10, SCEN)
        c = model(price_date="2026-10-28", next_event_date="2027-02-20")
        with after_utc_midnight():
            ok, why = gate(decide(c, r, [], CFG), "price fresh")
        self.assertTrue(ok, why)
        self.assertIn("30 days old", why)

    def test_update_report_defaults_to_new_york_date(self):
        with tempfile.TemporaryDirectory() as d:
            root = pathlib.Path(d)
            shutil.copytree(ROOT / "coverage" / "MIAX", root / "coverage" / "MIAX")
            with mock.patch.object(update_report, "ROOT", root), after_utc_midnight():
                out = update_report.build("MIAX", "Test update: nothing changed.")
            self.assertTrue(out.name.startswith("report-2026-11-27"), out.name)
            self.assertIn("made 2026-11-27", out.read_text())


class UpdateReportTitle(unittest.TestCase):
    def test_bad_title_is_a_clear_error(self):
        """Old code: AttributeError on re.match(...).group(1) when the H1 wasn't '# Name (TICKER)'."""
        with tempfile.TemporaryDirectory() as d:
            root = pathlib.Path(d)
            folder = root / "coverage" / "MIAX"
            shutil.copytree(ROOT / "coverage" / "MIAX", folder)
            latest = sorted(folder.glob("report-*.md"))[-1]
            lines = latest.read_text().splitlines()
            latest.write_text("\n".join(["# Untitled report"] + lines[1:]))
            with mock.patch.object(update_report, "ROOT", root):
                with self.assertRaises(SystemExit) as cm:
                    update_report.build("MIAX", "x", today=date(2026, 11, 27))
            self.assertIn("'# Name (MIAX)'", str(cm.exception))


class SyncWatchlistFirstPass(unittest.TestCase):
    def test_report_less_folder_is_skipped(self):
        """Old code: IndexError on sorted(folder.glob('report-*.md'))[-1] for a FIRST_PASS folder."""
        with tempfile.TemporaryDirectory() as d:
            root = pathlib.Path(d)
            (root / "coverage" / "ACGL").mkdir(parents=True)
            shutil.copy(ROOT / "coverage" / "ACGL" / "model.json", root / "coverage" / "ACGL" / "model.json")
            row = "| ACGL | WATCH | $1.00 (2026-11-24) | $1.00 (at the level) | $1.00 | 1% / 1% | −1% | x | [report](none) |"
            wl = root / "watchlist.md"
            wl.write_text("| Ticker | Rating |\n" + row + "\n")
            cal = root / "calendar.csv"
            cal.write_bytes(b"date,ticker,event,market_expects,our_view,source,added\r\n"
                            b"2027-02-08,ACGL,Q4,x,\"WATCH, buy below 1.00 (coverage/ACGL/none)\",y,2026-11-25\r\n")
            before = cal.read_bytes()
            with mock.patch.object(sync_watchlist, "ROOT", root):
                self.assertIsNone(sync_watchlist.row_for("ACGL", [x.strip() for x in row.strip("|").split("|")]))
                self.assertIsNone(sync_watchlist.calendar_view("ACGL"))
                self.assertEqual(sync_watchlist.sync(wl), 0)
                self.assertEqual(sync_watchlist.sync_calendar(cal), 0)
            self.assertIn(row, wl.read_text())
            self.assertEqual(cal.read_bytes(), before)


class CsvRowNewlines(unittest.TestCase):
    def test_raw_newline_or_carriage_return_is_rejected(self):
        with tempfile.TemporaryDirectory() as d:
            p = pathlib.Path(d) / "x.csv"
            p.write_bytes(b"a,b,c\r\n1,2,3\r\n")
            for bad in ("4,5,6\n7,8,9", "4,5\r,6", '4,"line\nbreak",6'):
                with self.subTest(repr(bad)):
                    with self.assertRaises(ValueError):
                        csvrow.append(p, bad)
            self.assertEqual(p.read_bytes(), b"a,b,c\r\n1,2,3\r\n")
            csvrow.append(p, "4,5,6")
            self.assertEqual(p.read_bytes(), b"a,b,c\r\n1,2,3\r\n4,5,6\r\n")


# ---------------------------------------------------------------- tools/implied_move.py
def leg(close, bar="2026-11-27", volume=50, strike=100.0):
    return {"close": close, "bar_date": bar, "volume": volume, "strike": strike}


def inp(**kw):
    x = {"ticker": "T", "spot": 100.0, "as_of": "2026-11-27", "event_date": "2026-12-14",
         "event_date_basis": "company release", "rate": 0.04,
         "pre": {"expiry": "2026-12-11", "call": leg(3.0), "put": leg(3.0)},
         "post": {"expiry": "2026-12-18", "call": leg(6.0), "put": leg(6.0)}}
    x.update(kw)
    return x


class ImpliedMoveCalendar(unittest.TestCase):
    def test_2026_and_2027_holidays(self):
        self.assertEqual(sorted(im.us_market_holidays(2026)), [date(2026, *md) for md in (
            (1, 1), (1, 19), (2, 16), (4, 3), (5, 25), (6, 19), (7, 3), (9, 7), (11, 26), (12, 25))])
        self.assertEqual(sorted(im.us_market_holidays(2027)), [date(2027, *md) for md in (
            (1, 1), (1, 18), (2, 15), (3, 26), (5, 31), (6, 18), (7, 5), (9, 6), (11, 25), (12, 24))])

    def test_saturday_new_year_is_not_moved(self):
        self.assertNotIn(date(2027, 12, 31), im.us_market_holidays(2028))   # 2028-01-01 is a Saturday

    def test_screen_holiday_set_is_reproduced(self):
        # the 2026-11-24 screen's hard-coded set, over its date range
        screen = {date(2026, 11, 26), date(2026, 12, 25), date(2027, 1, 1), date(2027, 1, 18), date(2027, 2, 15)}
        computed = {d for y in (2026, 2027) for d in im.us_market_holidays(y)
                    if date(2026, 11, 24) <= d <= date(2027, 3, 19)}
        self.assertEqual(computed, screen)

    def test_trading_days(self):
        self.assertEqual(im.trading_days(date(2026, 11, 24), date(2026, 11, 27)), 2)   # Wed, (Thu holiday), Fri
        self.assertEqual(im.trading_days(date(2026, 11, 27), date(2026, 12, 11)), 10)
        self.assertEqual(im.trading_days(date(2026, 11, 27), date(2026, 12, 11), [date(2026, 12, 1)]), 9)


class ImpliedMoveMaths(unittest.TestCase):
    def test_clean_straddles_by_hand(self):
        r = im.compute(inp())
        # m_pre = 6/100, m_post = 12/100, N_pre = 10, N_post = 15
        v = 0.12 ** 2 - (0.06 ** 2 / 10) * 14
        self.assertEqual((r["n_pre"], r["n_post"]), (10, 15))
        self.assertAlmostEqual(r["near_term_move"], 0.06)
        self.assertAlmostEqual(r["event_variance"], v)
        self.assertAlmostEqual(r["implied_event_move"], math.sqrt(v))
        self.assertAlmostEqual(r["band_low"], 100 * (1 - math.sqrt(v)))
        self.assertEqual(r["grade"], "A")
        self.assertEqual(r["method"], "two_expiry")
        self.assertEqual(r["warnings"], [])

    def test_stale_leg_delta_adjustment(self):
        x = inp(spot_closes={"2026-11-25": 96.0})
        x["pre"]["call"] = leg(1.0, bar="2026-11-25")
        x["pre"]["put"] = leg(5.0, bar="2026-11-25")
        C, P, notes = im.straddle(100.0, date(2026, 11, 27), "2026-12-11", x["pre"]["call"], x["pre"]["put"],
                                  x["spot_closes"])
        self.assertAlmostEqual(C, 3.0)   # 1 + 0.5 x 4
        self.assertAlmostEqual(P, 3.0)   # 5 - 0.5 x 4
        self.assertEqual(notes, ["C stale 2026-11-25: delta-adjusted", "P stale 2026-11-25: delta-adjusted"])
        self.assertEqual(im.compute(x)["grade"], "B")

    def test_stale_leg_without_stock_close_is_flagged_unadjusted(self):
        C, _, notes = im.straddle(100.0, date(2026, 11, 27), "2026-12-11", leg(3.0, bar="2026-11-20"), leg(3.0))
        self.assertEqual(C, 3.0)
        self.assertIn("unadjusted", notes[0])

    def test_put_call_parity_fill(self):
        C, P, notes = im.straddle(100.0, date(2026, 11, 27), "2026-12-18", leg(6.0), None, rate=0.04)
        fwd = 100 - 100 * math.exp(-0.04 * 21 / 365)
        self.assertAlmostEqual(P, 6.0 - fwd)
        self.assertEqual(notes, ["P from put-call parity"])
        C2, P2, n2 = im.straddle(100.0, date(2026, 11, 27), "2026-12-18", None, leg(6.0), rate=0.04)
        self.assertAlmostEqual(C2, 6.0 + fwd)
        self.assertEqual(n2, ["C from put-call parity"])

    def test_negative_leg_after_parity_is_refused(self):
        with self.assertRaises(ValueError):
            im.straddle(100.0, date(2026, 11, 27), "2026-12-18", leg(0.1, strike=80.0), None)
        with self.assertRaises(ValueError):
            im.straddle(100.0, date(2026, 11, 27), "2026-12-18", None, None)

    def test_shock_regime_is_clamped_and_warned(self):
        x = inp()
        x["pre"]["call"], x["pre"]["put"] = leg(10.0), leg(10.0)   # elevated near expiry
        r = im.compute(x)
        self.assertLessEqual(r["event_variance"], 0)
        self.assertEqual(r["implied_event_move"], 0.0)
        self.assertIsNone(r["band_low"])
        self.assertTrue(any(w.startswith("shock regime") for w in r["warnings"]))
        self.assertIn("shock regime, clamped", im.calendar_cell(r))

    def test_single_expiry_fallback_is_an_upper_bound(self):
        r = im.compute(inp(pre=None))
        self.assertEqual(r["method"], "single_expiry_upper_bound")
        self.assertAlmostEqual(r["implied_event_move"], 0.12)
        self.assertEqual(r["grade"], "B")
        self.assertIn("upper bound", im.calendar_cell(r))

    def test_near_term_only(self):
        r = im.compute(inp(post=None))
        self.assertEqual(r["method"], "near_term_only")
        self.assertIsNone(r["implied_event_move"])
        self.assertIn("implied move n/a", im.calendar_cell(r))

    def test_grades(self):
        self.assertEqual(im.grade([]), "A")
        self.assertEqual(im.grade(["C thin (1 contracts)", "P stale x: delta-adjusted"]), "B")
        self.assertEqual(im.grade(["P from put-call parity"], "MISSING: date"), "C")
        self.assertEqual(im.grade(["a stale", "b thin", "c parity", "d stale"]), "C")
        self.assertEqual(im.grade(["a stale", "b thin", "c parity"], "MISSING"), "D")
        self.assertEqual(im.grade([], single_expiry=True), "B")

    def test_history_score(self):
        r = im.compute(inp(hist_moves_pct=[10, -10]))
        self.assertAlmostEqual(r["score_vs_hist"], 100 * r["implied_event_move"] / 10)
        self.assertAlmostEqual(r["hist_avg_abs_move"], 0.10)
        self.assertEqual(r["read"], "in line with history")          # 0.97
        self.assertEqual(im.compute(inp(hist_moves_pct=[20]))["read"], "options cheaper than history")
        self.assertEqual(im.compute(inp(hist_moves_pct=[5]))["read"], "options richer than history")

    def test_bad_inputs(self):
        for label, x in {"event already passed": inp(event_date="2026-11-20"),
                         "pre expiry after event": inp(event_date="2026-12-10"),
                         "leg traded after as_of": inp(post={"expiry": "2026-12-18", "call": leg(6.0, bar="2026-11-30"),
                                                             "put": leg(6.0)}),
                         "no expiry": inp(pre=None, post=None)}.items():
            with self.subTest(label), self.assertRaises(ValueError):
                im.compute(x)

    def test_cli_json_and_markdown(self):
        with tempfile.TemporaryDirectory() as d:
            p = pathlib.Path(d) / "in.json"
            p.write_text(json.dumps(inp()))
            out = subprocess.run([sys.executable, str(TOOLS / "implied_move.py"), str(p), "--json"],
                                 capture_output=True, text=True, check=True).stdout
            self.assertEqual(json.loads(out)["grade"], "A")
            md = subprocess.run([sys.executable, str(TOOLS / "implied_move.py"), str(p)],
                                capture_output=True, text=True, check=True).stdout
            self.assertIn("**Implied event move**", md)
            self.assertIn("market_expects", md)
            bad = subprocess.run([sys.executable, str(TOOLS / "implied_move.py"), str(pathlib.Path(d) / "none.json")],
                                 capture_output=True, text=True)
            self.assertEqual(bad.returncode, 1)


class ImpliedMoveReproducesScreen(unittest.TestCase):
    """Every two-expiry name in the 2026-11-24 screen, rebuilt from its raw CSVs, gives the published row
    (move, near-term move, band and grade; SKHY and SNDK are real shock-regime cases, clamped to 0.0)."""
    PAIRS = {"MU": ("2026-12-11", "2026-12-18"), "PATH": ("2026-11-27", "2026-12-04"),
             "INFY": ("2026-12-18", "2027-01-15"), "SKHY": ("2027-01-15", "2027-02-19"),
             "NXT": ("2027-01-15", "2027-02-19"), "LOGI": ("2027-01-15", "2027-03-19"),
             "SNDK": ("2027-01-15", "2027-02-19"), "CTSH": ("2027-01-15", "2027-03-19"),
             "TROW": ("2027-01-15", "2027-03-19"), "FRSH": ("2027-01-15", "2027-02-19"),
             "ZM": ("2027-02-19", "2027-03-19"), "ETOR": ("2027-01-15", "2027-02-19")}

    def load(self, name):
        with open(SCREEN / name, newline="") as f:
            return list(csv.DictReader(f))

    def test_published_scores(self):
        stocks = {r["ticker"]: r for r in self.load("stocks.csv")}
        legs = {(r["underlying"], r["expiry"], r["type"]): r for r in self.load("option_closes.csv")}
        pub = {r["ticker"]: r for r in self.load("implied_move_scores.csv")}

        def side(tk, exp):
            def one(t):
                r = legs.get((tk, exp, t))
                if not r or not r["close"]:
                    return None
                return {"close": float(r["close"]), "bar_date": r["bar_date"], "volume": r["volume"], "strike": r["strike"]}
            return {"expiry": exp, "call": one("C"), "put": one("P")}

        for tk, (pre, post) in self.PAIRS.items():
            s = stocks[tk]
            closes = {k[6:].replace("_", "-"): float(v) for k, v in s.items() if k.startswith("close_") and v}
            x = {"ticker": tk, "spot": float(s["price_2026_11_24"]), "as_of": "2026-11-24",
                 "event_date": s["next_event_est"],
                 "event_date_basis": s["event_date_basis"], "spot_closes": closes, "rate": 0.04,
                 "pre": side(tk, pre), "post": side(tk, post)}
            with self.subTest(tk):
                r = im.compute(x)
                self.assertEqual(f"{100 * r['implied_event_move']:.1f}", pub[tk]["implied_event_move_pct"])
                self.assertEqual(f"{100 * r['near_term_move']:.1f} (to {pre})", pub[tk]["near_term_implied_move_pct"])
                self.assertEqual(r["grade"], pub[tk]["quality"])
                if r["band_low"] is not None:
                    self.assertEqual(f"{r['band_low']:.2f}", pub[tk]["move_band_low"])
                    self.assertEqual(f"{r['band_high']:.2f}", pub[tk]["move_band_high"])


if __name__ == "__main__":
    unittest.main()
