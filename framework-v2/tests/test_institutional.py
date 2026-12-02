"""Tests for the 2026-11-28 engine upgrades: session guard, compounder scorecard, discovery log,
calibration audit, and their wiring into daily_watch.py and check_coverage.py."""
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
from datetime import date, datetime, timedelta, timezone
from unittest import mock

ROOT = pathlib.Path(__file__).resolve().parent.parent
TOOLS = ROOT / "tools"
if str(TOOLS) not in sys.path:
    sys.path.insert(0, str(TOOLS))

import calibration_audit  # noqa: E402
import check_coverage  # noqa: E402
import compounder  # noqa: E402
import daily_watch  # noqa: E402
import discovery  # noqa: E402
import session_guard  # noqa: E402


def write_csv(path, header, rows):
    """A CRLF CSV, as csvrow.py keeps them."""
    path = pathlib.Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\r\n")
    w.writerow(header)
    w.writerows(rows)
    path.write_bytes(buf.getvalue().encode())


MASTER = {"AAA": {"ticker": "AAA", "status": "RATED"}, "BBB": {"ticker": "BBB", "status": "CANDIDATE"},
          "XZO": {"ticker": "XZO", "status": "EXCLUDED"}}
SUBS = {"roiic_runway_30": 25, "fcf_quality_20": 16, "moat_trajectory_20": 15, "owner_alignment_15": 10,
        "variant_catalyst_15": 6}          # 72 -> T2-Compounder
KILLS = "NRR < 110% in a 10-Q; cash runway < 4 quarters"


# ------------------------------------------------------------------------------------------------
class SessionGuard(unittest.TestCase):
    """tools/session_guard.py against throwaway git repos with fixed commit dates."""
    NOW = datetime(2026, 11, 28, 3, 0, tzinfo=timezone.utc)      # New York: Friday 2026-11-27 22:00

    def setUp(self):
        self.tmp = pathlib.Path(tempfile.mkdtemp())
        self.env = mock.patch.dict(os.environ, {
            "GIT_CONFIG_GLOBAL": os.devnull, "GIT_CONFIG_NOSYSTEM": "1",
            "GIT_AUTHOR_NAME": "t", "GIT_AUTHOR_EMAIL": "t@example.invalid",
            "GIT_COMMITTER_NAME": "t", "GIT_COMMITTER_EMAIL": "t@example.invalid"})
        self.env.start()
        self.origin = self.tmp / "origin.git"
        self.sh(self.tmp, "init", "--bare", "-q", str(self.origin))
        self.work = self.clone("work")
        self.commit(self.work, "a.txt", hours_ago=100)
        self.sh(self.work, "push", "-q", "origin", "HEAD:refs/heads/main")
        self.sh(self.work, "checkout", "-q", "-b", "claude/expected")
        self.sh(self.work, "push", "-q", "-u", "origin", "claude/expected")
        self.sh(self.work, "fetch", "-q", "origin")

    def tearDown(self):
        self.env.stop()
        shutil.rmtree(self.tmp, ignore_errors=True)

    def sh(self, cwd, *args, when=None):
        env = dict(os.environ)
        if when:
            stamp = when.strftime("%Y-%m-%dT%H:%M:%S+0000")
            env.update(GIT_AUTHOR_DATE=stamp, GIT_COMMITTER_DATE=stamp)
        return subprocess.run(["git", *args], cwd=cwd, env=env, check=True, capture_output=True, text=True).stdout

    def clone(self, name):
        self.sh(self.tmp, "clone", "-q", str(self.origin), name)
        return self.tmp / name

    def commit(self, repo, fname, hours_ago):
        (repo / fname).write_text(fname)
        self.sh(repo, "add", fname)
        self.sh(repo, "commit", "-q", "-m", f"add {fname}", when=self.NOW - timedelta(hours=hours_ago))

    def other_run_pushes(self, branch, hours_ago):
        other = self.clone(f"other-{branch.replace('/', '-')}-{hours_ago}")
        self.sh(other, "checkout", "-q", "-b", branch, "origin/claude/expected")
        self.commit(other, f"{branch.replace('/', '-')}.txt", hours_ago)
        self.sh(other, "push", "-q", "origin", branch)
        self.sh(self.work, "fetch", "-q", "origin")

    def test_clean_pass(self):
        code, lines = session_guard.run("claude/expected", self.work, now=self.NOW)
        text = "\n".join(lines)
        self.assertEqual(code, 0, text)
        self.assertIn("Branch OK: claude/expected", text)
        self.assertIn("Market date (the close to query): 2026-11-27 Friday", text)
        self.assertIn("No unmerged", text)

    def test_branch_mismatch_prints_the_fix(self):
        self.sh(self.work, "checkout", "-q", "-b", "claude/lucid-stray")
        code, lines = session_guard.run("claude/expected", self.work, now=self.NOW)
        self.assertEqual(code, 2)
        self.assertIn("BRANCH MISMATCH: on 'claude/lucid-stray'", lines[0])
        self.assertIn("git checkout claude/expected && git merge --no-edit origin/claude/expected", lines[1])
        # no local copy of the expected branch: the fix creates it from origin
        self.sh(self.work, "branch", "-q", "-D", "claude/expected")
        _, lines = session_guard.run("claude/expected", self.work, now=self.NOW)
        self.assertIn("git checkout -b claude/expected origin/claude/expected", lines[1])

    def test_detached_head_is_a_mismatch(self):
        self.sh(self.work, "checkout", "-q", "--detach")
        self.assertEqual(session_guard.run("claude/expected", self.work, now=self.NOW)[0], 2)

    def test_recent_unmerged_branch_is_listed(self):
        self.other_run_pushes("claude/compassionate-x", hours_ago=2)
        code, lines = session_guard.run("claude/expected", self.work, now=self.NOW)
        text = "\n".join(lines)
        self.assertEqual(code, 1, text)
        self.assertIn("origin/claude/compassionate-x: 1 commit(s)", text)
        self.assertIn("git merge --no-edit origin/claude/compassionate-x", text)

    def test_old_or_merged_branches_are_not_listed(self):
        self.other_run_pushes("claude/old-run", hours_ago=72)        # outside 48 hours
        self.assertEqual(session_guard.run("claude/expected", self.work, now=self.NOW)[0], 0)
        self.other_run_pushes("claude/merged-run", hours_ago=1)
        self.sh(self.work, "merge", "-q", "--no-edit", "origin/claude/merged-run")
        code, lines = session_guard.run("claude/expected", self.work, now=self.NOW)
        self.assertEqual(code, 0, "\n".join(lines))
        # a wider window finds the old one
        self.assertEqual(session_guard.run("claude/expected", self.work, now=self.NOW, hours=96)[0], 1)

    def test_market_lines(self):
        fri = session_guard.market_lines(self.NOW)
        self.assertIn("2026-11-27 22:00 Friday: a US trading weekday", fri[0])
        self.assertIn("session has finished", fri[0])
        sat = session_guard.market_lines(datetime(2026, 11, 28, 18, 0, tzinfo=timezone.utc))
        self.assertIn("not a trading day (weekend)", sat[0])
        self.assertIn("2026-11-27 Friday", sat[1])
        mon_morning = session_guard.market_lines(datetime(2026, 11, 30, 14, 0, tzinfo=timezone.utc))  # 09:00 NY
        self.assertIn("has not finished", mon_morning[0])
        self.assertIn("2026-11-27 Friday", mon_morning[1])


# ------------------------------------------------------------------------------------------------
class CompounderScores(unittest.TestCase):
    def row(self, **kw):
        r = compounder.make_row("AAA", "2026-12-01", dict(SUBS), KILLS, "report to come (test)")
        r.update(kw)
        return r

    def test_tier_boundaries(self):
        cases = [(100, "T1-Generational"), (80, "T1-Generational"), (79.5, "T2-Compounder"), (65, "T2-Compounder"),
                 (64.9, "T3-Cyclical/Watch"), (50, "T3-Cyclical/Watch"), (49.9, "Prune"), (0, "Prune")]
        for total, tier in cases:
            with self.subTest(total):
                self.assertEqual(compounder.tier_for(total), tier)

    def test_make_row_computes_total_and_tier(self):
        r = self.row()
        self.assertEqual((r["total_score"], r["tier"]), ("72", "T2-Compounder"))
        self.assertEqual(compounder.validate_row(r, MASTER, root=pathlib.Path("/nonexistent")), [])
        self.assertEqual(compounder.label(r), "T2-Compounder 72")
        self.assertEqual(compounder.label({"tier": "Unscored"}), "")

    def test_score_math_is_checked(self):
        bad = self.row(total_score="73")
        self.assertTrue(any("not the sum" in p for p in compounder.validate_row(bad, MASTER)))
        bad = self.row(tier="T1-Generational")
        self.assertTrue(any("is T2-Compounder" in p for p in compounder.validate_row(bad, MASTER)))
        bad = self.row(roiic_runway_30="31", total_score="78")
        self.assertTrue(any("outside 0-30" in p for p in compounder.validate_row(bad, MASTER)))
        bad = self.row(fcf_quality_20="")
        self.assertTrue(any("not a number" in p for p in compounder.validate_row(bad, MASTER)))
        bad = self.row(tier="T9")
        self.assertTrue(any("not one of" in p for p in compounder.validate_row(bad, MASTER)))

    def test_scored_row_needs_kill_switches_date_and_source(self):
        p = compounder.validate_row(self.row(kill_switches=""), MASTER)
        self.assertTrue(any("2 kill switches" in m for m in p))
        p = compounder.validate_row(self.row(kill_switches="only one"), MASTER)
        self.assertTrue(any("2 kill switches" in m for m in p))
        self.assertTrue(any("scored_date" in m for m in compounder.validate_row(self.row(scored_date="soon"), MASTER)))
        self.assertTrue(any("source_ref" in m for m in compounder.validate_row(self.row(source_ref=""), MASTER)))
        p = compounder.validate_row(self.row(source_ref="coverage/AAA/report-2099-01-01.md"), MASTER,
                                    root=pathlib.Path("/nonexistent"))
        self.assertTrue(any("does not exist" in m for m in p))

    def test_unscored_rows_carry_no_numbers(self):
        blank = {k: "" for k in compounder.FIELDS}
        blank.update(ticker="AAA", tier="Unscored")
        self.assertEqual(compounder.validate_row(blank, MASTER), [])
        blank["roiic_runway_30"] = "20"
        self.assertTrue(any("leave them blank" in p for p in compounder.validate_row(blank, MASTER)))

    def test_ticker_references(self):
        r = self.row(ticker="ZZZ")
        self.assertTrue(any("not in watchlist/master.csv" in p for p in compounder.validate_row(r, MASTER)))
        r = self.row(ticker="XZO")
        self.assertTrue(any("EXCLUDED" in p for p in compounder.validate_row(r, MASTER)))

    def test_ledger_file_checks_and_crlf_append(self):
        with tempfile.TemporaryDirectory() as t:
            root = pathlib.Path(t)
            (root / "coverage" / "AAA").mkdir(parents=True)
            (root / "coverage" / "AAA" / "report-2026-12-01.md").write_text("# r\n")
            path = root / "scores.csv"
            write_csv(path, compounder.FIELDS, [["AAA", *[""] * 7, "Unscored", "", ""],
                                                ["BBB", *[""] * 7, "Unscored", "", ""]])
            self.assertEqual(compounder.check(path, {k: MASTER[k] for k in ("AAA", "BBB")}, root), [])
            self.assertTrue(any("XZO: in master.csv but has no row" in p for p in compounder.check(path, MASTER, root)))
            before = path.read_bytes()
            with self.assertRaises(ValueError):                         # refused rows change nothing
                compounder.add(self.row(total_score="99"), path, MASTER, root)
            self.assertEqual(path.read_bytes(), before)
            good = self.row(source_ref="coverage/AAA/report-2026-12-01.md")
            compounder.add(good, path, MASTER, root)
            raw = path.read_bytes()
            self.assertTrue(raw.startswith(before))
            self.assertEqual(raw.count(b"\r\n"), raw.count(b"\n"))      # every line CRLF
            self.assertEqual(compounder.latest(compounder.read_rows(path))["AAA"]["tier"], "T2-Compounder")
            with self.assertRaises(ValueError):                          # append-only: no back-dated re-score
                compounder.add(dict(good, scored_date="2026-11-01"), path, MASTER, root)
            path.write_bytes(raw.replace(b"\r\n", b"\n"))               # read_text()/write_text() damage
            self.assertTrue(any("CRLF" in p for p in compounder.check(path, None, root)))
            write_csv(path, ["ticker", "tier"], [["AAA", "Unscored"]])
            self.assertTrue(any("header" in p for p in compounder.check(path, None, root)))

    def test_repo_ledger_is_valid_and_covers_master(self):
        master = check_coverage.master_rows()
        self.assertEqual(compounder.check(compounder.PATH, master), [])
        self.assertEqual(set(compounder.latest(compounder.read_rows()).keys()), set(master))


# ------------------------------------------------------------------------------------------------
class DiscoveryLog(unittest.TestCase):
    GOOD = {"date": "2026-12-01", "lens": "A", "ticker": "BBB", "market_cap_mn": "1250", "status": "rejected",
            "primary_signal": "segment revenue +40% (10-Q 0000000000-26-000001)",
            "rejection_or_kill_reason": "avg daily value $3.1M < $5M floor", "screen_query": "screen_companies(...)"}

    def test_row_rules(self):
        self.assertEqual(discovery.validate_row(dict(self.GOOD), MASTER), [])
        cases = [({"lens": "I"}, "lens"),   # A-H are facets since 2026-11-28; I is not
                  ({"status": "maybe"}, "status"), ({"date": "12/01/2026"}, "date"),
                 ({"rejection_or_kill_reason": ""}, "needs rejection"), ({"market_cap_mn": "big"}, "not a number"),
                 ({"screen_query": ""}, "screen_query"), ({"status": "promoted", "ticker": "NEW"}, "not in watchlist")]
        for change, msg in cases:
            with self.subTest(change):
                self.assertTrue(any(msg in p for p in discovery.validate_row(dict(self.GOOD, **change), MASTER)))
        staged = dict(self.GOOD, status="staged", rejection_or_kill_reason="", market_cap_mn="")
        self.assertEqual(discovery.validate_row(staged, MASTER), [])

    def test_seen_add_and_order(self):
        with tempfile.TemporaryDirectory() as t:
            path = pathlib.Path(t) / "log.csv"
            write_csv(path, discovery.FIELDS, [])
            self.assertEqual(discovery.check(path, MASTER), [])
            line = ",".join(f'"{self.GOOD[k]}"' for k in discovery.FIELDS)
            discovery.add(line, path, MASTER)
            raw = path.read_bytes()
            self.assertEqual(raw.count(b"\r\n"), 2)
            with self.assertRaises(ValueError):          # earlier date than the last row
                discovery.add(line.replace("2026-12-01", "2026-11-01"), path, MASTER)
            with self.assertRaises(ValueError):          # bad status
                discovery.add(line.replace('"rejected"', '"liked"'), path, MASTER)
            self.assertEqual(path.read_bytes(), raw)
            hist = discovery.seen(["bbb", "CCC"], discovery.read_rows(path))
            self.assertEqual([r["status"] for r in hist["BBB"]], ["rejected"])
            self.assertEqual(hist["CCC"], [])
            self.assertEqual(discovery.check(path, MASTER), [])

    def test_repo_log_is_valid(self):
        self.assertEqual(discovery.check(discovery.PATH, check_coverage.master_rows()), [])


# ------------------------------------------------------------------------------------------------
class CheckCoverageLedgers(unittest.TestCase):
    def test_repo_ledgers_and_crlf_files_pass(self):
        self.assertEqual(check_coverage.check_ledgers(check_coverage.master_rows()), [])

    def test_broken_ledgers_are_reported(self):
        with tempfile.TemporaryDirectory() as t:
            root = pathlib.Path(t)
            write_csv(root / "watchlist" / "compounder_scores.csv", compounder.FIELDS,
                      [["AAA", "2026-12-01", "25", "16", "15", "10", "6", "70", "T2-Compounder", KILLS, "x"]])
            write_csv(root / "watchlist" / "discovery_log.csv", discovery.FIELDS,
                      [["2026-12-01", "Z", "AAA", "", "staged", "", "", "q"]])
            (root / "events").mkdir()
            (root / "events" / "calendar.csv").write_bytes(b"date,ticker\n2026-12-01,AAA\n")
            out = "\n".join(check_coverage.check_ledgers({"AAA": MASTER["AAA"]}, root))
            self.assertIn("not the sum of the five subscores (72)", out)
            self.assertIn("lens 'Z'", out)
            self.assertIn("events/calendar.csv: not every line ends in CRLF", out)

    def test_crlf_problems(self):
        with tempfile.TemporaryDirectory() as t:
            p = pathlib.Path(t) / "x.csv"
            p.write_bytes(b"a\r\nb\r\n")
            self.assertEqual(check_coverage.crlf_problems(p), [])
            p.write_bytes(b"a\r\nb\n")
            self.assertTrue(check_coverage.crlf_problems(p))
            p.write_bytes(b"a\r\nb")
            self.assertTrue(check_coverage.crlf_problems(p))


# ------------------------------------------------------------------------------------------------
class DailyWatchScores(unittest.TestCase):
    PRICES = ROOT / "watchlist" / "prices" / "2026-11-27.csv"

    @classmethod
    def setUpClass(cls):
        cls.built = daily_watch.build(cls.PRICES)

    def test_window_distance(self):
        w = {"exists": True, "low": 19.58, "high": 20.57}
        self.assertEqual(daily_watch.window_distance(21.84, w), "+6.2% above top")
        self.assertEqual(daily_watch.window_distance(20.00, w), "in window")
        self.assertEqual(daily_watch.window_distance(18.00, w), "-8.1% below floor")
        self.assertEqual(daily_watch.window_distance(18.00, {"exists": False}), "none")

    def test_unscored_ledger_leaves_report_unchanged(self):
        plain = daily_watch.report(*self.built)
        unscored = {t: {"tier": "Unscored", "total_score": ""} for t in ("RELY", "MIAX", "AII")}
        self.assertEqual(daily_watch.report(*self.built, scores=unscored), plain)
        self.assertNotIn("| Quality |", plain)
        # Changed 2026-11-28: GNTX is the first valued name with a score, so the repo ledger now adds the column.
        scored = daily_watch.report(*self.built, scores=daily_watch.load_scores())
        self.assertIn("| Quality |", scored)
        gntx = next(ln for ln in scored.splitlines() if ln.startswith("| GNTX |"))
        self.assertIn("| T3-Cyclical/Watch 55 |", gntx)

    def test_scored_name_adds_quality_and_window_columns(self):
        text = daily_watch.report(*self.built, scores={"RELY": {"tier": "T2-Compounder", "total_score": "72"}})
        self.assertIn("| Buy window | To window | Quality |", text)
        rely = next(ln for ln in text.splitlines() if ln.startswith("| RELY |"))
        self.assertIn("| +6.2% above top | T2-Compounder 72 |", rely)
        aii = next(ln for ln in text.splitlines() if ln.startswith("| AII |"))
        self.assertIn("| none | none | Unscored |", aii)
        header = next(ln for ln in text.splitlines() if ln.startswith("| Ticker | Status | Price"))
        self.assertEqual(header.count("|"), rely.count("|"))          # every row has the header's width

    def test_rerun_is_byte_identical(self):
        gen = daily_watch.report(*self.built, scores=daily_watch.load_scores())
        first = daily_watch.merge_report(gen, None)
        second = daily_watch.merge_report(daily_watch.report(*daily_watch.build(self.PRICES),
                                                             scores=daily_watch.load_scores()), first)
        self.assertEqual(first, second)

    def test_history_append_is_idempotent_and_crlf(self):
        day, valued, _, _ = self.built
        rows = daily_watch.history_rows(day, valued)
        with tempfile.TemporaryDirectory() as t:
            shutil.copy(ROOT / "watchlist" / "history.csv", pathlib.Path(t) / "history.csv")
            before = (pathlib.Path(t) / "history.csv").read_bytes()
            with mock.patch.object(daily_watch, "WATCH", pathlib.Path(t)):
                self.assertEqual(daily_watch.append_history(rows), 0)      # 2026-11-27 already recorded
                self.assertEqual((pathlib.Path(t) / "history.csv").read_bytes(), before)
                later = [dict(r, date="2026-11-30") for r in rows]
                self.assertEqual(daily_watch.append_history(later), len(rows))
                self.assertEqual(daily_watch.append_history(later), 0)
            raw = (pathlib.Path(t) / "history.csv").read_bytes()
            self.assertEqual(raw.count(b"\r\n"), raw.count(b"\n"))
            keys = [(r["date"], r["ticker"]) for r in csv.DictReader(io.StringIO(raw.decode()))]
            self.assertEqual(len(keys), len(set(keys)))


# ------------------------------------------------------------------------------------------------
SC_FIELDS = ["event_date", "ticker", "event", "predicted_scenario", "predicted_chance", "price_before",
             "price_after_1d", "price_after_30d", "actual_outcome", "hit", "notes"]
CAL_FIELDS = ["date", "ticker", "event", "market_expects", "our_view", "source", "added"]
HIST_FIELDS = daily_watch.HISTORY_FIELDS
MASTER_FIELDS = ["ticker", "status", "sector", "research", "last_researched", "next_event_date", "next_event",
                 "next_step", "worst_drawdown_2y", "drawdown_since", "drawdown_note"]


class CalibrationAudit(unittest.TestCase):
    def fixture(self, root):
        w, e = root / "watchlist", root / "events"
        write_csv(e / "scorecard.csv", SC_FIELDS, [
            ["2026-11-02", "AAA", "Q3", "", "", "100", "110", "", "beat", "yes", ""],
            ["2026-11-03", "BBB", "Q3", "", "", "50", "45", "", "miss", "no", ""],
            ["2026-11-04 (est.)", "CCC", "Q3", "", "", "20", "", "", "mixed", "partial", ""],
            ["2026-11-02", "AAA", "Q3", "", "", "100", "130", "", "old", "no", "SUPERSEDED 2026-11-01: bug"],
            ["2026-11-20", "DDD", "Q3", "", "", "10", "", "", "", "", ""],            # passed, not scored
            ["2027-02-01 (est.)", "AAA", "Q4", "", "", "100", "", "", "", "", ""],    # upcoming
            ["2026-11-05", "EEE", "Q3", "", "", "", "", "", "", "maybe", ""],         # unreadable hit
        ])
        write_csv(e / "calendar.csv", CAL_FIELDS, [
            ["2026-11-02", "AAA", "earnings", "implied earnings move 8.0% (quality A)", "", "", ""],
            ["2026-11-03 (est.)", "BBB", "earnings", "implied move 12.5%", "", "", ""],
        ])
        hist = []
        for d, a, b in (("2026-11-20", 0.10, 0.30), ("2026-11-23", 0.05, 0.35), ("2026-11-24", 0.02, 0.40)):
            hist.append([d, "AAA", "", "50", "", "", "", "", "WATCH", a, "2026-11-20"])
            hist.append([d, "BBB", "", "40" if d < "2026-11-24" else "38", "", "", "", "", "WATCH", b, "2026-11-20"])
        write_csv(w / "history.csv", HIST_FIELDS, hist)
        write_csv(w / "master.csv", MASTER_FIELDS, [
            ["AAA", "RATED", "", "", "2026-11-20", "", "", "", "", "", ""],
            ["BBB", "RATED", "", "", "2026-07-01", "", "", "", "", "", ""],
        ])
        write_csv(w / "compounder_scores.csv", compounder.FIELDS, [
            ["AAA", "2026-11-20", "28", "18", "18", "10", "8", "82", "T1-Generational", KILLS, "x"],
            ["BBB", "2026-11-20", "10", "10", "10", "10", "5", "45", "Prune", KILLS, "x"],
        ])
        write_csv(w / "discovery_log.csv", discovery.FIELDS, [
            ["2026-11-20", "A", "NEW1", "900", "staged", "s", "", "q"],
            ["2026-11-20", "A", "NEW2", "900", "rejected", "s", "floor", "q"],
            ["2026-11-21", "B", "AAA", "", "promoted", "s", "", "q"],
            ["2026-11-21", "Q", "BAD", "", "staged", "s", "", "q"],
        ])

    def test_metrics(self):
        with tempfile.TemporaryDirectory() as t:
            root = pathlib.Path(t)
            self.fixture(root)
            text = calibration_audit.audit(root)
            self.assertIn("as of 2026-11-24", text)                      # latest history date, not the clock
            self.assertIn("6 live prediction(s), 1 superseded; 3 scored, 1 past their date and not scored, 1 upcoming", text)
            self.assertIn("Hit rate: 50.0% of 3 scored event(s)", text)   # (1 + 0 + 0.5) / 3
            # AAA moved 10% vs 8% implied (1.25x), BBB 10% vs 12.5% (0.80x): average 1.025 (binary float just above)
            self.assertIn("average ratio 1.03x over 2 event(s); 1 of 2 moved no more than implied", text)
            self.assertIn("OVERDUE: DDD", text)
            self.assertIn("UNREADABLE hit value 'maybe' for EEE", text)
            self.assertIn("| BBB | 2026-11-20 | 2026-11-24 | +30.0% | +40.0% | +10.0 pts | away from a buy | 40.00 → 38.00 |", text)
            self.assertIn("| AAA | 2026-11-20 | 2026-11-24 | +10.0% | +2.0% | -8.0 pts | toward a buy | no |", text)
            self.assertIn("| BBB | +40.0% | 146 | STALE |", text)
            self.assertIn("| A | 1 | 0 | 1 | 0 | 2 | 0.0% |", text)
            self.assertIn("| B | 0 | 1 | 0 | 0 | 1 | 100.0% |", text)
            self.assertIn("1 row(s) with an unknown lens or status", text)
            self.assertIn("| AAA | T1-Generational | 82 | +2.0% |", text)
            self.assertIn("Prune tier: BBB (45)", text)
            self.assertIn("BBB: research 146 days old", text)
            self.assertIn("Compounder scores: 2 of 2 ledger names scored", text)

    def test_redated_model_is_flagged_even_when_buy_below_holds(self):
        hist = [{"date": d, "ticker": "AAA", "buy_below": "50", "gap_to_buy_below": g, "model_price_date": m}
                for d, g, m in (("2026-11-20", "0.1", "2026-11-20"), ("2026-11-24", "0.05", "2026-11-24"))]
        m = calibration_audit.mover_metrics(hist, [], date(2026, 11, 24))
        self.assertEqual(m["movers"][0][-1], "re-dated")

    def test_chronic_watch_over_60_days(self):
        with tempfile.TemporaryDirectory() as t:
            root = pathlib.Path(t)
            write_csv(root / "watchlist" / "history.csv", HIST_FIELDS, [
                ["2026-09-01", "AAA", "", "50", "", "", "", "", "WATCH", "0.2", ""],
                ["2026-11-02", "AAA", "", "50", "", "", "", "", "WATCH", "0.2", ""],
                ["2026-09-01", "BBB", "", "50", "", "", "", "", "BUY", "-0.1", ""],
                ["2026-11-02", "BBB", "", "50", "", "", "", "", "WATCH", "0.1", ""]])
            text = calibration_audit.audit(root)
            self.assertIn("AAA: WATCH on every history date for 62 days", text)
            self.assertNotIn("BBB: WATCH", text)

    def test_empty_and_header_only_files(self):
        with tempfile.TemporaryDirectory() as t:
            root = pathlib.Path(t)
            self.assertIn("none yet", calibration_audit.audit(root))      # no files at all
            for p, f in ((root / "events" / "scorecard.csv", SC_FIELDS), (root / "events" / "calendar.csv", CAL_FIELDS),
                         (root / "watchlist" / "master.csv", MASTER_FIELDS),
                         (root / "watchlist" / "compounder_scores.csv", compounder.FIELDS),
                         (root / "watchlist" / "discovery_log.csv", discovery.FIELDS)):
                write_csv(p, f, [])
            write_csv(root / "watchlist" / "history.csv", HIST_FIELDS,
                      [["2026-11-24", "AAA", "", "1", "", "", "", "", "WATCH", "0.1", ""]])
            text = calibration_audit.audit(root)
            for phrase in ("Hit rate: none yet", "Movers: none yet", "no lens has run",
                           "Top T1/T2 near a buy: none yet", "Prune tier: none.", "Chronically stale: none."):
                self.assertIn(phrase, text)

    def test_read_only_and_deterministic(self):
        with tempfile.TemporaryDirectory() as t:
            root = pathlib.Path(t)
            self.fixture(root)
            snap = {p: (p.read_bytes(), p.stat().st_mtime_ns) for p in root.rglob("*") if p.is_file()}
            a = calibration_audit.audit(root)
            b = calibration_audit.audit(root)
            self.assertEqual(a, b)
            after = {p: (p.read_bytes(), p.stat().st_mtime_ns) for p in root.rglob("*") if p.is_file()}
            self.assertEqual(snap, after)
            self.assertIn("as of 2026-11-23", calibration_audit.audit(root, as_of=date(2026, 11, 23)))

    def test_no_network(self):
        import socket
        with mock.patch.object(socket, "socket", side_effect=AssertionError("network call")):
            calibration_audit.audit()

    def test_repo_audit_runs(self):
        text = calibration_audit.audit()
        self.assertTrue(text.startswith("# Calibration audit as of "))
        for n in range(1, 5):
            self.assertIn(f"## {n}. ", text)


if __name__ == "__main__":
    unittest.main()


class MissedSessionsTest(unittest.TestCase):
    """2026-12-01: the 2026-11-30 run never happened and nothing said so."""

    def test_lists_weekdays_without_a_prices_file(self):
        import tempfile
        from datetime import date
        sys.path.insert(0, str(ROOT / "tools"))
        import session_guard
        with tempfile.TemporaryDirectory() as d:
            for day in ("2026-11-25", "2026-11-27"):
                (pathlib.Path(d) / f"{day}.csv").write_text("ticker,close\n")
            # Friday 11-27 has a file; Monday 11-30 doesn't; the close queried is Tuesday 12-01.
            self.assertEqual(session_guard.missed_sessions(d, date(2026, 12, 1)), [date(2026, 11, 30)])
            # Nothing missed when the newest file is the previous weekday.
            (pathlib.Path(d) / "2026-11-30.csv").write_text("ticker,close\n")
            self.assertEqual(session_guard.missed_sessions(d, date(2026, 12, 1)), [])
            # Weekends are never "missed"; a file dated on the close itself is ignored.
            (pathlib.Path(d) / "2026-12-01.csv").write_text("ticker,close\n")
            self.assertEqual(session_guard.missed_sessions(d, date(2026, 12, 1)), [])
            self.assertEqual(session_guard.missed_sessions(d, date(2026, 12, 7)),
                             [date(2026, 12, 2), date(2026, 12, 3), date(2026, 12, 4)])
