#!/usr/bin/env python3
"""Research terminal: one deterministic command center for framework-v2 (v2.1, added 2026-12-02).

    python3 terminal.py dashboard [--prices FILE] [--all]
    python3 terminal.py daily [--date YYYY-MM-DD]
    python3 terminal.py value TICKER [--mc] [--pdf]
    python3 terminal.py audit TICKER
    python3 terminal.py doctor [--no-tests]

Runs the same from framework-v2/ (`python3 terminal.py ...`) or the repo root (`python3 framework-v2/terminal.py ...`):
every path is anchored at this file, and a TICKER may also be written as coverage/<T> or a report path
(tools/_paths.py). Standard library plus the framework's own modules; no new dependency. Nothing here places an order:
research only, not advice.

dashboard  every valued name (master.csv RATED / FIRST_PASS) re-priced at the latest close: price, present-day FMV_0
           (Monte Carlo P50 when coverage/<T>/monte_carlo_summary.json has one, else the engine's deterministic base,
           marked "d"), margin of safety, buy-below, trim-above, buy window, status, size limit and failing gates.
           Status: BUY (every gate passes), CANDIDATE (inside the buy window, blocked only by a non-price gate),
           HOLD (an analyst hold_reason blocks it), WATCH (everything else).
daily      update_bars.py -> daily_watch.py -> sync_watchlist.py -> check_daily.py -> portfolio_stress.py, in that
           order, for the day's watchlist/prices/<date>.csv; the bars are verified against the day's closes and
           fingerprinted (sha256). A day with no saved closes is reported as "no live bars", never a traceback.
value      the engine on coverage/<T>/model.json (writes projection.csv), --mc the core Monte Carlo
           (monte_carlo_summary.json, monte_carlo_paths.csv), the base-rate audit, sync_watchlist.py, and --pdf:
           check_report.py (0 untraced numbers or no PDF) then report_pdf.py.
audit      check_coverage.py and check_report.py for the name, its base-rate findings, CRLF ledgers, and (legacy models)
           a preview of what the v2.1 trough floor would say.
doctor     check_coverage.py on every folder, pytest at the repo root and in framework-v2/, missed trading days and stale
           dates, CRLF ledgers, bars currency and calendar rows outside master.csv.
Exit code 0 when everything passed, 1 when something needs attention, 2 on a usage or target error.
"""
import argparse
import contextlib
import csv
import hashlib
import io
import json
import pathlib
import subprocess
import sys
from datetime import date, timedelta

FRAMEWORK_ROOT = pathlib.Path(__file__).resolve().parent
REPO_ROOT = FRAMEWORK_ROOT.parent
for p in (FRAMEWORK_ROOT / "tools", FRAMEWORK_ROOT):
    if str(p) not in sys.path:
        sys.path.insert(0, str(p))

from engine.__main__ import main as engine_main, run  # noqa: E402
from engine.common import trough_floor, uses_floor_gate, window_text, load_config  # noqa: E402
import _paths  # noqa: E402
import check_coverage  # noqa: E402
import check_daily  # noqa: E402
import check_report  # noqa: E402
import daily_watch  # noqa: E402
import drawdown  # noqa: E402
import implied_move  # noqa: E402
import market_date  # noqa: E402
import sync_watchlist  # noqa: E402
import update_bars  # noqa: E402

VALUED = ("RATED", "FIRST_PASS")
GATE_CODES = {
    "price fresh": "G1 stale price",
    "price at or below buy-below": "G2 buy-below",
    "compounded return high enough": "G3 compounded",
    "bad case at least as bad as history": "G4 bad case",
    "worst case within the loss budget": "G4b loss budget",
    "no analyst hold": "G6 hold",
    "implied move known before a near event": "G7 implied move",
    "no critical model warning": "G5 warning",
}
PRICE_GATES = {"price at or below buy-below", "compounded return high enough", "bad case at least as bad as history",
               "worst case within the loss budget"}
EXTRA_CRLF = ("watchlist/compounder_scores.csv", "watchlist/discovery_log.csv")


def say(*lines):
    for ln in lines:
        print(ln)


def master_rows(root=FRAMEWORK_ROOT):
    with open(root / "watchlist" / "master.csv", newline="") as fh:
        return list(csv.DictReader(fh))


def load_model(t, root=FRAMEWORK_ROOT):
    return json.loads((root / "coverage" / t / "model.json").read_text())


def latest_prices(root=FRAMEWORK_ROOT):
    files = sorted((root / "watchlist" / "prices").glob("*.csv"))
    return files[-1] if files else None


# ------------------------------------------------------------------------------------------------ dashboard
def status_of(c, r, price):
    d = r["decision"]
    if d["rating"] == "BUY":
        return "BUY"
    if c.get("hold_reason"):
        return "HOLD"
    w = d["buy_window"]
    failed = {n for n, ok, _ in d["gates"] if not ok}
    if w["exists"] and (w["low"] or 0) <= price <= w["high"] and not failed & PRICE_GATES:
        return "CANDIDATE"
    return "WATCH"


def fmv_p50(t, c, r, root=FRAMEWORK_ROOT):
    """(FMV_0, source): the Monte Carlo P50 for this model's price date, else the deterministic base, else None."""
    f = root / "coverage" / t / "monte_carlo_summary.json"
    if f.exists():
        try:
            s = json.loads(f.read_text())
        except json.JSONDecodeError:
            s = {}
        if (s.get("fmv0") or {}).get("p50") is not None and s.get("price_date") == c.get("price_date"):
            return s["fmv0"]["p50"], "mc"
    if "fmv" in r:
        return r["fmv"]["fmv0_base"], "d"
    return None, None


def dashboard_rows(prices_path=None, root=FRAMEWORK_ROOT):
    path = pathlib.Path(prices_path) if prices_path else latest_prices(root)
    prices, problems = daily_watch.load_prices_checked(path) if path else ({}, ["no watchlist/prices/ file"])
    day = date.fromisoformat(path.stem) if path else None
    rows = []
    for m in master_rows(root):
        t = m["ticker"]
        if m["status"] not in VALUED or not (root / "coverage" / t / "model.json").exists():
            continue
        c = load_model(t, root)
        if t in prices:
            px, pdate = prices[t], day
        else:
            px, pdate = c["price"], date.fromisoformat(c["price_date"])
            problems.append(f"{t}: no close in {path.name if path else 'any prices file'}; model price used")
        r = daily_watch.revalue(c, px, pdate)
        fv, src = fmv_p50(t, c, r, root)
        d = r["decision"]
        rows.append({"ticker": t, "price": px, "fmv0": fv, "fmv_src": src,
                     "mos": (1 - px / fv) if fv else None, "buy_below": r["buy_below"], "trim_above": r["trim_above"],
                     "window": window_text(d["buy_window"]), "status": status_of(c, r, px), "size": d["max_size"],
                     "gap": px / r["buy_below"] - 1,
                     "failing": [GATE_CODES.get(n, n) for n, ok, _ in d["gates"] if not ok]})
    rows.sort(key=lambda x: (x["gap"], x["ticker"]))
    return day, rows, problems


def render_dashboard(day, rows, problems, master=None, show_all=False):
    head = ["Ticker", "Price", "FMV_0 P50", "MoS", "Buy-below", "Trim-above", "Window", "Status", "Size", "Failing gates"]
    body = []
    for x in rows:
        fv = "—" if x["fmv0"] is None else f"{x['fmv0']:.2f}" + ("" if x["fmv_src"] == "mc" else " d")
        mos = "—" if x["mos"] is None else f"{x['mos'] * 100:+.1f}%"
        body.append([x["ticker"], f"{x['price']:.2f}", fv, mos, f"{x['buy_below']:.2f}", f"{x['trim_above']:.2f}",
                     x["window"], x["status"], f"{x['size'] * 100:.0f}%", ", ".join(x["failing"]) or "none"])
    widths = [max(len(str(r[i])) for r in [head] + body) for i in range(len(head))]
    num = {1, 2, 3, 4, 5, 8}
    fmt = lambda r: "  ".join(str(v).rjust(widths[i]) if i in num else str(v).ljust(widths[i])  # noqa: E731
                              for i, v in enumerate(r)).rstrip()
    L = [f"Research dashboard: closes from watchlist/prices/{day}.csv (research only, not advice)", "",
         fmt(head), fmt(["-" * w for w in widths])] + [fmt(r) for r in body]
    counts = {s: sum(1 for x in rows if x["status"] == s) for s in ("BUY", "CANDIDATE", "HOLD", "WATCH")}
    L += ["", f"{len(rows)} valued: " + ", ".join(f"{v} {k}" for k, v in counts.items()),
          "FMV_0: Monte Carlo P50 (engine/montecarlo.py); 'd' = deterministic base (engine/fmv.py); '—' = no "
          "fmv_config yet (legacy model). MoS = 1 - price / FMV_0. Window '≤ x' = v2.1 floor gate (no lower bound)."]
    if master is not None:
        other = {}
        for m in master:
            if m["status"] not in VALUED:
                other.setdefault(m["status"], []).append(m["ticker"])
        L.append("Not valued (master.csv): " + ", ".join(f"{len(v)} {k}" for k, v in sorted(other.items())))
        if show_all:
            for k, v in sorted(other.items()):
                L.append(f"  {k}: {', '.join(sorted(v))}")
    L += [f"DATA PROBLEM: {p}" for p in problems]
    return "\n".join(L)


def cmd_dashboard(a):
    day, rows, problems = dashboard_rows(a.prices)
    say(render_dashboard(day, rows, problems, master_rows(), a.all))
    return 1 if problems else 0


# ------------------------------------------------------------------------------------------------ daily
def bars_digest(root=FRAMEWORK_ROOT):
    h = hashlib.sha256()
    for f in sorted((root / "watchlist" / "bars_2y").glob("*.csv")):
        h.update(f.name.encode() + b"\0" + f.read_bytes())
    return h.hexdigest()


def verify_bars(day, root=FRAMEWORK_ROOT):
    """Each valued name's (and SPY's) bar for `day` equals the day's close as written. Returns problems."""
    closes = update_bars.closes_for(day, root)
    out = []
    for t in ["SPY"] + update_bars.valued_tickers(root):
        f = root / "watchlist" / "bars_2y" / f"{t}.csv"
        if not f.exists() or t not in closes:
            continue
        have = dict(update_bars.read_bars(f))
        if day not in have:
            out.append(f"{t}: no bar for {day} after update")
        elif abs(have[day] - closes[t][0]) > 1e-9:
            out.append(f"{t}: bar {have[day]} != close {closes[t][0]} for {day}")
    return out


def run_step(name, fn):
    say(f"\n== {name}")
    try:
        return fn()
    except SystemExit as e:   # a tool that exits with a message: report it, keep the order of the remaining steps
        say(f"STEP STOPPED: {e}")
        return 1


def cmd_daily(a, root=FRAMEWORK_ROOT):
    lp = latest_prices(root)
    day = a.date or (lp.stem if lp else None)
    if day is None:
        say("NO LIVE BARS: watchlist/prices/ is empty; save the day's closes first (DAILY_ROUTINE.md step 3)")
        return 1
    prices = root / "watchlist" / "prices" / f"{day}.csv"
    if not prices.exists():
        say(f"NO LIVE BARS for {day}: watchlist/prices/{day}.csv is missing (market holiday, bar not yet "
            "published, or a connector problem). Nothing was run or written.")
        return 1
    rc = 0
    tape_has_spy = day in {r[0] for r in _tape_spy(root)}
    if not tape_has_spy:
        say(f"WARNING: macro/market_tape.csv has no SPY close for {day} (step 2b); SPY's bar will be reported missing")

    def bars():
        before = bars_digest(root)
        app, skip, prob = update_bars.update(day, root)
        say(f"{day}: {len(app)} bar(s) appended ({', '.join(app) or 'none'}), {len(skip)} already there")
        prob += verify_bars(day, root) + update_bars.bars_problems(root)
        say(f"bars sha256 before {before[:16]}…  after {bars_digest(root)[:16]}…")
        for p in prob:
            say(f"DATA PROBLEM: {p}")
        return 1 if prob else 0

    rc |= run_step("1. update_bars.py", bars)
    rc |= run_step("2. daily_watch.py", lambda: daily_watch.main(["daily_watch.py", str(prices)]))

    def sync():
        say(f"{sync_watchlist.sync()} watchlist row(s) rewritten from the engine")
        say(f"{sync_watchlist.sync_calendar()} calendar row(s) rewritten from the engine")
        return 0

    rc |= run_step("3. sync_watchlist.py", sync)

    def check():
        problems = check_daily.check(day, root)
        for p in problems:
            say(f"OPEN: {p}")
        say(f"{day}: " + ("ready to commit" if not problems else f"{len(problems)} hand step(s) still open"))
        return 1 if problems else 0

    rc |= run_step("4. check_daily.py", check)

    def stress():
        import portfolio_stress
        say(portfolio_stress.render(portfolio_stress.build(prices, root)).rstrip())
        return 0

    rc |= run_step("5. portfolio_stress.py", stress)
    return 1 if rc else 0


def _tape_spy(root):
    tape = root / "macro" / "market_tape.csv"
    if not tape.exists():
        return []
    with open(tape, newline="") as fh:
        return [(r["date"], r["close"]) for r in csv.DictReader(fh) if r["ticker"] == "SPY"]


# ------------------------------------------------------------------------------------------------ value
def cmd_value(a):
    try:
        t = _paths.resolve_target(a.ticker)
    except _paths.TargetError as e:
        say(f"terminal: {e}")
        return 2
    rc = 0
    say(f"== engine: coverage/{t.ticker}/model.json -> projection.csv")
    engine_main(["engine", str(t.model), str(t.folder / "projection.csv")])
    model = json.loads(t.model.read_text())
    if a.mc:
        say(f"\n== core Monte Carlo (engine/montecarlo.py)")
        from engine import montecarlo
        if "mc_config" not in model:
            say(f"SKIPPED: coverage/{t.ticker}/model.json has no mc_config block (legacy model)")
            rc = 1
        else:
            summary, paths = montecarlo.simulate(model)
            montecarlo.write(t.folder, summary, paths)
            say(*montecarlo.render(summary))
            say(f"Wrote coverage/{t.ticker}/monte_carlo_summary.json and monte_carlo_paths.csv")
    say("\n== base rates (advisory)")
    import base_rates
    text, _ = base_rates.audit([t.ticker])
    say(text.rstrip())
    say("\n== sync_watchlist.py")
    say(f"{sync_watchlist.sync()} watchlist row(s) rewritten from the engine",
        f"{sync_watchlist.sync_calendar()} calendar row(s) rewritten from the engine")
    if a.pdf:
        report = t.report or t.latest_report()
        say(f"\n== check_report.py + report_pdf.py")
        if report is None:
            say(f"NO PDF: coverage/{t.ticker} has no report-*.md")
            return 1
        _, missing = check_report.check(t.folder, report)
        for n, raw in missing:
            say(f"UNTRACED {report.name}:{n}: {raw}")
        say(f"{len(missing)} untraced number(s) in {_paths.rel(report)}")
        if missing:
            say("NO PDF: fix every untraced number first")
            return 1
        import report_pdf
        say(f"Wrote {_paths.rel(report_pdf.render(report))}")
    return rc


# ------------------------------------------------------------------------------------------------ audit
def crlf_report(root=FRAMEWORK_ROOT):
    out = []
    for f in check_coverage.CRLF_FILES + EXTRA_CRLF:
        if (root / f).exists():
            out += [f"{f}: {p}" for p in check_coverage.crlf_problems(root / f)]
    return out


def floor_preview(t, c, root=FRAMEWORK_ROOT):
    """What the v2.1 trough floor would say for a legacy model, from its prices.csv (no model edit)."""
    prices = root / "coverage" / t / "prices.csv"
    if uses_floor_gate(c):
        return "on the v2.1 floor gate already"
    if not prices.exists() or c.get("type") == "biotech":
        return "no preview (no prices.csv, or a biotech model)"
    f, hd, hc, ld, lc = drawdown.worst_fall(drawdown.load(prices))
    _, _, r = run(c)
    ok, why, _ = trough_floor({**c, "historical_trough": {"price": lc, "date": ld.isoformat()}}, r,
                              load_config()["targets"])
    return (f"{'PASS' if ok else 'FAIL'} if migrated (trough of the worst 2-year fall, no net-cash or multiple "
            f"adjustment): {why}")


def cmd_audit(a):
    try:
        t = _paths.resolve_target(a.ticker)
    except _paths.TargetError as e:
        say(f"terminal: {e}")
        return 2
    rc = 0
    say(f"== check_coverage.py {t.ticker}")
    rc |= check_coverage.main(["check_coverage.py", t.ticker])
    say(f"\n== check_report.py {t.ticker}")
    rc |= check_report.cli(["check_report.py", str(t.folder)])
    say("\n== base rates (advisory: questions for the report, never a gate)")
    import base_rates
    text, findings = base_rates.audit([t.ticker])
    flags = [ln for ln in findings.get(t.ticker, []) if ln.startswith(("WARNING", "FLAG"))]
    say(*(flags or ["no WARNING or FLAG line"]))
    say("\n== CRLF ledgers")
    crlf = crlf_report()
    say(*(crlf or ["every CRLF ledger ends every line in CRLF"]))
    rc |= 1 if crlf else 0
    say("\n== v2.1 trough floor")
    say(floor_preview(t.ticker, json.loads(t.model.read_text())))
    say("", f"audit {t.ticker}: " + ("PASS" if rc == 0 else "NEEDS ATTENTION"))
    return 1 if rc else 0


# ------------------------------------------------------------------------------------------------ doctor
def trading_days(after, upto):
    """Weekdays after `after` up to and including `upto` that are not full NYSE holidays."""
    out, d = [], after + timedelta(days=1)
    hol = set()
    for y in range(after.year, upto.year + 1):
        hol |= implied_move.us_market_holidays(y)
    while d <= upto:
        if d.weekday() < 5 and d not in hol:
            out.append(d)
        d += timedelta(days=1)
    return out


def routine_gaps(root=FRAMEWORK_ROOT, today=None):
    """(errors, notes) on missed trading days, the latest daily report and handoff, and model freshness."""
    md = today or market_date.market_date()
    errors, notes = [], []
    lp = latest_prices(root)
    if lp is None:
        return [f"no prices file at all (market date {md})"], notes
    last = date.fromisoformat(lp.stem)
    missed = trading_days(last, md)
    if missed:
        errors.append(f"missed routine: no watchlist/prices/ file for {', '.join(map(str, missed))} "
                      f"(latest {last}, market date {md})")
    dailies = sorted((root / "watchlist" / "daily").glob("*.md"))
    if dailies and dailies[-1].stem < lp.stem:
        errors.append(f"latest daily report {dailies[-1].stem} is older than the latest prices file {lp.stem}")
    if dailies:
        probs = check_daily.check(dailies[-1].stem, root)
        if probs:
            errors.append(f"check_daily {dailies[-1].stem}: {len(probs)} problem(s): " + "; ".join(probs))
    handoffs = sorted((root / "logs").glob("*/handoff.md"))
    if handoffs and handoffs[-1].parent.name < lp.stem:
        errors.append(f"latest handoff logs/{handoffs[-1].parent.name}/handoff.md is older than {lp.stem}")
    out_of_date = load_config()["targets"]["out_of_date_days"]
    for m in master_rows(root):
        if m["status"] in VALUED and (root / "coverage" / m["ticker"] / "model.json").exists():
            c = load_model(m["ticker"], root)
            age = (md - date.fromisoformat(c["price_date"])).days
            if age > out_of_date:
                errors.append(f"{m['ticker']}: model price {c['price_date']} is {age} days old (Gate 1 fails)")
            elif age > out_of_date - 10:
                notes.append(f"{m['ticker']}: model price {c['price_date']} is {age} days old; refresh within "
                             f"{out_of_date - age} days")
    bars_last = {}
    for f in sorted((root / "watchlist" / "bars_2y").glob("*.csv")):
        rows = update_bars.read_bars(f)
        bars_last[f.stem] = rows[-1][0] if rows else None
    stale = sorted(t for t, d in bars_last.items() if d and d < lp.stem)
    if stale:
        errors.append(f"watchlist/bars_2y not extended to {lp.stem}: {', '.join(stale)} (run terminal.py daily)")
    tickers = {m["ticker"] for m in master_rows(root)}
    with open(root / "events" / "calendar.csv", newline="") as fh:
        outside = sorted({r["ticker"] for r in csv.DictReader(fh)} - tickers)
    if outside:
        notes.append(f"{len(outside)} events/calendar.csv ticker(s) outside master.csv (screen names, view "
                     f"'not enough evidence'; not refreshed by the engine): {', '.join(outside)}")
    return errors, notes


def run_pytest(where):
    r = subprocess.run([sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider", "tests"], cwd=where,
                       capture_output=True, text=True)
    tail = [ln for ln in r.stdout.strip().splitlines() if ln.strip()][-1:] or [r.stderr.strip()[-200:]]
    return r.returncode, tail[0]


def cmd_doctor(a):
    rc = 0
    say("== check_coverage.py (every coverage folder)")
    rc |= check_coverage.main(["check_coverage.py"])
    if not a.no_tests:
        for label, where in (("repo root", REPO_ROOT), ("framework-v2", FRAMEWORK_ROOT)):
            code, line = run_pytest(where)
            say(f"\n== pytest ({label}): {line}")
            rc |= 1 if code else 0
    say("\n== routine and dates")
    errors, notes = routine_gaps()
    say(*(["ERROR: " + e for e in errors] or ["no missed trading day, stale model or stale bars"]))
    say(*["note: " + n for n in notes])
    rc |= 1 if errors else 0
    say("\n== CRLF ledgers")
    crlf = crlf_report()
    say(*(crlf or ["every CRLF ledger ends every line in CRLF"]))
    rc |= 1 if crlf else 0
    say("", "doctor: " + ("HEALTHY" if rc == 0 else "NEEDS ATTENTION"))
    return 1 if rc else 0


# ------------------------------------------------------------------------------------------------ cli
def parser():
    ap = argparse.ArgumentParser(prog="terminal.py", description="framework-v2 research terminal (research only)")
    sub = ap.add_subparsers(dest="command", required=True)
    d = sub.add_parser("dashboard", help="valued names: price, FMV_0, margin of safety, levels, status, gates")
    d.add_argument("--prices", help="a watchlist/prices/<date>.csv (default: the latest)")
    d.add_argument("--all", action="store_true", help="also list the names not valued yet")
    d.set_defaults(fn=cmd_dashboard)
    d = sub.add_parser("daily", help="bars -> daily watch -> sync -> check_daily -> portfolio stress")
    d.add_argument("--date", type=lambda s: date.fromisoformat(s).isoformat(), help="YYYY-MM-DD (default: latest)")
    d.set_defaults(fn=cmd_daily)
    d = sub.add_parser("value", help="engine (+ Monte Carlo, + PDF) for one name")
    d.add_argument("ticker")
    d.add_argument("--mc", action="store_true", help="run the core Monte Carlo (engine/montecarlo.py)")
    d.add_argument("--pdf", action="store_true", help="check the latest report and render its PDF")
    d.set_defaults(fn=cmd_value)
    d = sub.add_parser("audit", help="coverage, report tracing, base rates and ledgers for one name")
    d.add_argument("ticker")
    d.set_defaults(fn=cmd_audit)
    d = sub.add_parser("doctor", help="whole-repo health: coverage, tests, missed routines, ledgers")
    d.add_argument("--no-tests", action="store_true", help="skip the two pytest runs")
    d.set_defaults(fn=cmd_doctor)
    return ap


def main(argv=None):
    a = parser().parse_args(argv)
    return a.fn(a)


if __name__ == "__main__":
    sys.exit(main())
