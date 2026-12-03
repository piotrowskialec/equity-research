"""terminal.py (board, value, check) and running from any directory."""
import contextlib
import io
import os
import pathlib
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent
REPO = ROOT.parent
for p in (ROOT / "tools", ROOT):
    if str(p) not in sys.path:
        sys.path.insert(0, str(p))

import _paths  # noqa: E402
import terminal  # noqa: E402
from engine.__main__ import model_path  # noqa: E402
from engine.common import load_config  # noqa: E402

CFG = load_config()


def fixture(test, tickers=("GNTX", "SBC")):
    """A small copy of framework-v2: two covered companies, master.csv and one prices file."""
    d = pathlib.Path(tempfile.mkdtemp())
    test.addCleanup(shutil.rmtree, d)
    (d / "watchlist" / "prices").mkdir(parents=True)
    for t in tickers:
        shutil.copytree(ROOT / "coverage" / t, d / "coverage" / t)
    (d / "watchlist" / "master.csv").write_bytes(
        b"ticker,status\r\n" + b"".join(f"{t},VALUED\r\n".encode() for t in tickers) + b"ZZZ,CANDIDATE\r\n")
    (d / "watchlist" / "prices" / "2026-12-01.csv").write_text(
        "ticker,close,day_value_mn,source\nGNTX,19.89,1,x\nSBC,5.95,1,x\n")
    return d


class Board(unittest.TestCase):
    def test_ranked_by_the_chance_of_being_undervalued(self):
        d = fixture(self)
        day, rows, problems = terminal.board(root=d, cfg=CFG)
        self.assertEqual((day, problems), ("2026-12-01", []))
        p = [s["p_undervalued"] for s in rows]
        self.assertEqual(p, sorted(p, reverse=True))
        self.assertEqual({s["ticker"]: s["price"] for s in rows}, {"GNTX": 19.89, "SBC": 5.95})   # the day's close
        text = terminal.render_board(day, rows, problems, CFG, terminal.master_rows(d))
        self.assertIn("ZZZ", text)                                          # candidates still to value
        self.assertNotIn("⚑", text)                                         # SBC's ethics question cleared 2026-12-03
        for r in rows:                                                      # an open question is still flagged
            if r["ticker"] == "SBC":
                r["hold_reason"] = "test question"
        self.assertIn("⚑", terminal.render_board(day, rows, problems, CFG, terminal.master_rows(d)))

    def test_a_verdict_that_rests_on_the_correlation_is_marked(self):
        d = fixture(self)
        day, rows, problems = terminal.board(root=d, cfg=CFG)
        for s in rows:
            s["correlation_check"] = dict(s["correlation_check"], verdict_holds=s["ticker"] != "GNTX")
        text = terminal.render_board(day, rows, problems, CFG)
        gntx = next(ln for ln in text.splitlines() if "| GNTX |" in ln)      # rows key on the ticker (board columns, 2026-12-02)
        sbc = next(ln for ln in text.splitlines() if "| SBC" in ln)
        self.assertTrue(gntx.rstrip(" |").endswith("*") and not sbc.rstrip(" |").endswith("*"))
        self.assertIn("The verdict changes if the scenario inputs move independently or fully together", text)
        self.assertIn(": GNTX.", text)

    def test_margin_of_safety_is_measured_against_the_median(self):
        d = fixture(self)
        day, rows, problems = terminal.board(root=d, cfg=CFG)
        for s in rows:
            self.assertAlmostEqual(s["margin_of_safety"], 1 - s["price"] / s["fair_value"]["p50"], places=9)
        text = terminal.render_board(day, rows, problems, CFG)
        self.assertIn("| Rank | Ticker | Price | FMV_0 (P50) | MoS % | P(Undervalued) | Downside (P10) | Mean | Verdict |", text)

    def test_history_is_crlf_and_a_rerun_changes_nothing(self):
        d = fixture(self)
        for i in range(2):
            day, rows, _problems = terminal.board(root=d, cfg=CFG)
            terminal.write_history(day, rows, d)
            if i == 0:
                first = (d / "watchlist" / "fair_value_history.csv").read_bytes()
        self.assertEqual((d / "watchlist" / "fair_value_history.csv").read_bytes(), first)
        self.assertEqual(terminal.crlf_problems(d / "watchlist" / "fair_value_history.csv"), [])
        self.assertEqual(first.count(b"\r\n"), 3)                         # header + two companies

    def test_a_missing_close_is_reported_not_fatal(self):
        d = fixture(self)
        (d / "watchlist" / "prices" / "2026-12-01.csv").write_text("ticker,close\nGNTX,19.89\nSBC,\n")
        _, rows, problems = terminal.board(root=d, cfg=CFG)
        self.assertEqual(len(rows), 2)
        self.assertTrue(any(p.startswith("SBC: no close") for p in problems))


class Check(unittest.TestCase):
    def test_repo_is_consistent(self):
        self.assertEqual(terminal.check(cfg=CFG), [])

    def test_a_changed_model_makes_its_card_stale(self):
        d = fixture(self, ("GNTX",))
        self.assertEqual(terminal.check(d, CFG), [])
        m = d / "coverage" / "GNTX" / "model.json"
        m.write_text(m.read_text().replace('"price": 19.89', '"price": 18.89'))
        problems = terminal.check(d, CFG)
        self.assertTrue(any("stale" in p for p in problems), problems)

    def test_master_status_follows_coverage(self):
        d = fixture(self, ("GNTX",))
        (d / "watchlist" / "master.csv").write_bytes(b"ticker,status\r\nGNTX,CANDIDATE\r\nZZZ,VALUED\r\nYYY,RATED\r\n")
        problems = " | ".join(terminal.check(d, CFG))
        for want in ("GNTX: covered, so its", "ZZZ: VALUED", "YYY: status 'RATED'"):
            self.assertIn(want, problems)

    def test_csvrow_set_marks_a_candidate_valued_and_keeps_crlf(self):
        import csvrow
        d = fixture(self, ("GNTX",))
        m = d / "watchlist" / "master.csv"
        m.write_bytes(b"ticker,status,next_step\r\nGNTX,VALUED,x\r\nZZZ,CANDIDATE,\"value it, soon\"\r\n")
        csvrow.set_fields(m, "ZZZ", {"status": "VALUED", "next_step": "re-value at Q4, 2027"})
        self.assertEqual(m.read_bytes(),
                         b"ticker,status,next_step\r\nGNTX,VALUED,x\r\nZZZ,VALUED,\"re-value at Q4, 2027\"\r\n")
        for bad in (("NOPE", {"status": "VALUED"}), ("ZZZ", {"colour": "red"}), ("ZZZ", {"status": "a\nb"})):
            with self.assertRaises(ValueError):
                csvrow.set_fields(m, *bad)

    def test_cli_same_from_the_repo_root_and_framework(self):
        a = subprocess.run([sys.executable, "framework-v2/terminal.py", "check", "--no-tests"], cwd=REPO,
                           capture_output=True, text=True)
        b = subprocess.run([sys.executable, "terminal.py", "check", "--no-tests"], cwd=ROOT, capture_output=True,
                           text=True)
        self.assertEqual((a.returncode, a.stdout), (b.returncode, b.stdout))
        self.assertIn("all consistent", a.stdout)


class Paths(unittest.TestCase):
    def test_a_ticker_folder_or_file_from_any_directory(self):
        want = (ROOT / "coverage" / "GNTX").resolve()
        for arg, cwd in (("GNTX", REPO), ("gntx", ROOT), ("coverage/GNTX", ROOT), ("framework-v2/coverage/GNTX", REPO),
                         ("coverage/GNTX/fair_value.md", ROOT)):
            with self.subTest(arg=arg):
                self.assertEqual(_paths.resolve_target(arg, cwd).folder, want)
        with self.assertRaises(_paths.TargetError):
            _paths.resolve_target("NOPE", ROOT)

    def test_engine_finds_a_model_from_anywhere(self):
        here = os.getcwd()
        self.addCleanup(os.chdir, here)
        for cwd in (REPO, ROOT):
            os.chdir(cwd)
            self.assertEqual(model_path("GNTX").resolve(), (ROOT / "coverage" / "GNTX" / "model.json").resolve())

    def test_engine_cli_prints_the_card(self):
        buf = io.StringIO()
        from engine.__main__ import main
        with contextlib.redirect_stdout(buf):
            main(["engine", "GNTX"])
        self.assertIn("Gentex Corporation (GNTX):", buf.getvalue())


if __name__ == "__main__":
    unittest.main()
