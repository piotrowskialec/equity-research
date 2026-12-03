#!/usr/bin/env python3
"""Fair value vs market price, for every company we cover. Three commands, from framework-v2/ or the repo root:

    python3 terminal.py board [--prices watchlist/prices/<date>.csv]
        Every covered company valued at the latest close: median fair value, its 80% range, the upside, the chance it
        is worth more than its price and the verdict, ranked from most to least undervalued. Writes watchlist/board.md
        and that day's rows in watchlist/fair_value_history.csv.
    python3 terminal.py value <TICKER> [--pdf]
        One company at its model price: writes coverage/<T>/fair_value.md and fair_value.json (and a PDF of the card).
    python3 terminal.py check [--no-tests]
        Every model runs; every fair value card matches a fresh run (so a card can never drift from its model);
        master.csv marks every covered company VALUED; CRLF ledgers; then the tests at the repo root and in framework-v2/.

Exit code 0 when everything passed, 1 when something needs attention, 2 on a usage error. Research only, not advice.
"""
import argparse
import csv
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

from engine import value  # noqa: E402
from engine.__main__ import load  # noqa: E402
from engine.common import load_config  # noqa: E402
import _paths  # noqa: E402

HISTORY_FIELDS = ["date", "ticker", "price", "fair_value_p10", "fair_value_p50", "fair_value_p90", "p_undervalued",
                  "verdict"]
CRLF_LEDGERS = ("watchlist/master.csv", "watchlist/fair_value_history.csv")
# master.csv status: VALUED (has a model and a card), CANDIDATE (to value), NOT_ENOUGH_EVIDENCE, EXCLUDED (ethics or data),
# OUT_OF_UNIVERSE (not US-listed).
STATUSES = ("VALUED", "CANDIDATE", "NOT_ENOUGH_EVIDENCE", "EXCLUDED", "OUT_OF_UNIVERSE")


def covered(root=FRAMEWORK_ROOT):
    return sorted(p.parent.name for p in (root / "coverage").glob("*/model.json"))


def master_rows(root=FRAMEWORK_ROOT):
    with open(root / "watchlist" / "master.csv", newline="") as fh:
        return list(csv.DictReader(fh))


def latest_prices(root=FRAMEWORK_ROOT):
    files = sorted((root / "watchlist" / "prices").glob("*.csv"))
    return files[-1] if files else None


def read_prices(path):
    """ticker -> close; a blank or bad close is skipped (reported by the caller as a missing price)."""
    out = {}
    with open(path, newline="") as fh:
        for r in csv.DictReader(fh):
            try:
                v = float(r["close"])
            except (TypeError, ValueError):
                continue
            if v > 0:
                out[r["ticker"]] = v
    return out


# ------------------------------------------------------------------------------------------------ board
def board(prices_path=None, root=FRAMEWORK_ROOT, cfg=None):
    """(day, rows, problems) with every covered company valued at the day's close."""
    cfg = cfg or load_config()
    path = pathlib.Path(prices_path) if prices_path else latest_prices(root)
    if path is None:
        raise SystemExit("no watchlist/prices/ file: save the day's closes first (DAILY_ROUTINE.md)")
    day = path.stem
    prices, rows, problems = read_prices(path), [], []
    for t in covered(root):
        c = load(root / "coverage" / t / "model.json")
        if t in prices:
            c = value.at_price(c, prices[t], day)
        else:
            problems.append(f"{t}: no close in {path.name}; valued at its model price ({c['price_date']})")
        s = value.simulate(c, cfg)
        rows.append(s)
    rows.sort(key=lambda s: (-s["p_undervalued"], -s["upside_to_median"], s["ticker"]))
    return day, rows, problems


def render_board(day, rows, problems, cfg, master=None):
    v = cfg["verdict"]
    L = [f"# Fair value board: {day}", "",
         f"*Closes from `watchlist/prices/{day}.csv`. Fair value = each model's 3-year value discounted at its cost of "
         f"equity ({cfg['valuation']['risk_free_rate']:.2%} risk-free + beta x {cfg['valuation']['equity_risk_premium']:.1%} ERP), {cfg['monte_carlo']['paths']:,} simulations each (`engine/value.py`). MoS = (FMV_0 P50 - price) / FMV_0 P50. UNDERVALUED when at least "
         f"{v['undervalued_probability']:.0%} of simulated fair values exceed the price, OVERVALUED at "
         f"{v['overvalued_probability']:.0%} or less. Research only, not advice.*", "",
         "| Rank | Ticker | Price | FMV_0 (P50) | MoS % | P(Undervalued) | Downside (P10) | Mean | Verdict |",
         "|---|---|---|---|---|---|---|---|---|"]
    for i, s in enumerate(rows, 1):
        f = s["fair_value"]
        flag = " ⚑" if s.get("hold_reason") else ""
        shaky = "*" if s.get("correlation_check") and not s["correlation_check"]["verdict_holds"] else ""
        L.append(f"| {i} | {s['ticker']}{flag} | ${s['price']:.2f} | ${f['p50']:.2f} | "
                 f"{s['margin_of_safety'] * 100:+.1f}% | {s['p_undervalued']:.0%} | ${f['p10']:.2f} | ${f['mean']:.2f} | "
                 f"{s['verdict']}{shaky} |")
    counts = {k: sum(1 for s in rows if s["verdict"] == k) for k in ("UNDERVALUED", "FAIRLY VALUED", "OVERVALUED")}
    L += ["", ", ".join(f"{n} {k}" for k, n in counts.items()) + "."]
    shaky = [s["ticker"] for s in rows if s.get("correlation_check") and not s["correlation_check"]["verdict_holds"]]
    if shaky:
        L += ["", "\\* The verdict changes if the scenario inputs move independently or fully together (input correlation 0 "
              "or 1 instead of " + f"{cfg['monte_carlo']['input_correlation'] - cfg['monte_carlo'].get('input_correlation_spread', 0):.1f}-{cfg['monte_carlo']['input_correlation'] + cfg['monte_carlo'].get('input_correlation_spread', 0):.1f}): " + ", ".join(shaky) + ". See each card."]
    held = [s for s in rows if s.get("hold_reason")]
    if held:
        L += ["", "⚑ Open eligibility question (ethics): " + "; ".join(f"{s['ticker']}: {s['hold_reason']}" for s in held)]
    if master is not None:
        waiting = sorted(r["ticker"] for r in master if r["status"] == "CANDIDATE")
        if waiting:
            L += ["", f"Not valued yet ({len(waiting)} candidates in `watchlist/master.csv`): {', '.join(waiting)}."]
    L += [f"", *[f"DATA PROBLEM: {p}" for p in problems]] if problems else []
    return "\n".join(L).rstrip() + "\n"


def write_history(day, rows, root=FRAMEWORK_ROOT):
    """Replace the day's rows in watchlist/fair_value_history.csv (CRLF); other days stay as they are."""
    path = root / "watchlist" / "fair_value_history.csv"
    keep = []
    if path.exists():
        with open(path, newline="") as fh:
            keep = [r for r in csv.DictReader(fh) if r["date"] != day]
    new = [{"date": day, "ticker": s["ticker"], "price": f"{s['price']:.2f}",
            "fair_value_p10": f"{s['fair_value']['p10']:.2f}", "fair_value_p50": f"{s['fair_value']['p50']:.2f}",
            "fair_value_p90": f"{s['fair_value']['p90']:.2f}", "p_undervalued": f"{s['p_undervalued']:.4f}",
            "verdict": s["verdict"]} for s in rows]
    out = io.StringIO()
    w = csv.DictWriter(out, fieldnames=HISTORY_FIELDS, lineterminator="\r\n")
    w.writeheader()
    w.writerows(sorted(keep + new, key=lambda r: (r["date"], r["ticker"])))
    path.write_bytes(out.getvalue().encode())


def cmd_board(a):
    cfg = load_config()
    day, rows, problems = board(a.prices, cfg=cfg)
    text = render_board(day, rows, problems, cfg, master_rows())
    (FRAMEWORK_ROOT / "watchlist" / "board.md").write_text(text)
    write_history(day, rows)
    print(text, end="")
    return 1 if problems else 0


# ------------------------------------------------------------------------------------------------ value
def cmd_value(a):
    try:
        t = _paths.resolve_target(a.ticker)
    except _paths.TargetError as e:
        print(f"terminal: {e}")
        return 2
    c = load(t.model)
    s = value.simulate(c, load_config())
    value.write(t.folder, s, c)
    print(value.card(s, c), end="")
    print(f"Wrote coverage/{t.ticker}/fair_value.md and fair_value.json")
    if a.pdf:
        import report_pdf
        print(f"Wrote {_paths.rel(report_pdf.render(t.folder / 'fair_value.md'))}")
    return 0


# ------------------------------------------------------------------------------------------------ check
def crlf_problems(path):
    raw = pathlib.Path(path).read_bytes()
    lines = raw.split(b"\n")
    return [] if lines[-1] == b"" and all(ln.endswith(b"\r") for ln in lines[:-1]) else ["not every line ends in CRLF"]


def check(root=FRAMEWORK_ROOT, cfg=None):
    """Problems with the models, their cards and the ledgers (no tests)."""
    cfg = cfg or load_config()
    out = []
    master = {r["ticker"]: r["status"] for r in master_rows(root)}
    for t, status in master.items():
        if status not in STATUSES:
            out.append(f"{t}: status {status!r} in watchlist/master.csv is not one of {', '.join(STATUSES)}")
        elif status == "VALUED" and not (root / "coverage" / t / "model.json").exists():
            out.append(f"{t}: VALUED in watchlist/master.csv but has no coverage/{t}/model.json")
    for t in covered(root):
        folder = root / "coverage" / t
        try:
            c = load(folder / "model.json")
            s = value.simulate(c, cfg)
        except Exception as e:  # noqa: BLE001 - report any model failure by name
            out.append(f"{t}: model does not run: {type(e).__name__}: {e}")
            continue
        for name, want in (("fair_value.md", value.card(s, c)),
                           ("fair_value.json", json.dumps(value._r(s), indent=2) + "\n")):
            f = folder / name
            if not f.exists():
                out.append(f"{t}: no {name} (run python3 terminal.py value {t})")
            elif f.read_text() != want:
                out.append(f"{t}: {name} is stale against its model (run python3 terminal.py value {t})")
        if master.get(t) != "VALUED":
            out.append(f"{t}: covered, so its watchlist/master.csv status should be VALUED (is {master.get(t)})")
    for f in CRLF_LEDGERS:
        if (root / f).exists():
            out += [f"{f}: {p}" for p in crlf_problems(root / f)]
    return out


def missed_days(root=FRAMEWORK_ROOT, today=None):
    """Weekdays after the latest prices file up to the latest finished session (holidays not excluded)."""
    import market_date
    md = today or market_date.market_date()
    lp = latest_prices(root)
    if lp is None:
        return [md]
    d, out = date.fromisoformat(lp.stem) + timedelta(days=1), []
    while d <= md:
        if d.weekday() < 5:
            out.append(d)
        d += timedelta(days=1)
    return out


def cmd_check(a):
    problems = check()
    print(*(problems or ["models, cards and ledgers: all consistent"]), sep="\n")
    rc = 1 if problems else 0
    gap = missed_days()
    if gap:
        print(f"note: no prices file for {', '.join(map(str, gap))} (holidays excepted): the board is not current")
    if not a.no_tests:
        for label, where in (("repo root", REPO_ROOT), ("framework-v2", FRAMEWORK_ROOT)):
            r = subprocess.run([sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider", "tests"], cwd=where,
                               capture_output=True, text=True)
            tail = [ln for ln in r.stdout.strip().splitlines() if ln.strip()][-1:] or [r.stderr.strip()[-200:]]
            print(f"tests ({label}): {tail[0]}")
            rc |= 1 if r.returncode else 0
    print("check: " + ("PASS" if rc == 0 else "NEEDS ATTENTION"))
    return rc


def parser():
    ap = argparse.ArgumentParser(prog="terminal.py", description="fair value vs market price (research only)")
    sub = ap.add_subparsers(dest="command", required=True)
    d = sub.add_parser("board", help="every covered company valued at the latest close, ranked")
    d.add_argument("--prices", help="a watchlist/prices/<date>.csv (default: the latest)")
    d.set_defaults(fn=cmd_board)
    d = sub.add_parser("value", help="one company's fair value card")
    d.add_argument("ticker")
    d.add_argument("--pdf", action="store_true", help="also render the card to PDF")
    d.set_defaults(fn=cmd_value)
    d = sub.add_parser("check", help="models, cards, ledgers and tests")
    d.add_argument("--no-tests", action="store_true")
    d.set_defaults(fn=cmd_check)
    return ap


def main(argv=None):
    a = parser().parse_args(argv)
    return a.fn(a)


if __name__ == "__main__":
    sys.exit(main())
