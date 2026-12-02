"""Check every coverage folder against a fresh engine run.

    python3 tools/check_coverage.py [TICKER | coverage/<TICKER> ...]

For each coverage/<TICKER>/model.json:
  1. the engine runs;
  2. a model with no report is a first pass: it must say so ("_note" starting "FIRST PASS")
     and carry a hold_reason, so it can never read as a BUY;
  3. the latest report's title matches the engine's rating and buy-below, and its
     "Engine decision" section names every gate the engine fails today, and no gate it passes;
  4. if prices.csv exists, worst_drawdown_2y and drawdown_since match what tools/drawdown.py
     computes from it;
  5. the row in portfolio/watchlist.md matches the engine: price, buy-below and how far away,
     trim-above, expected and compounded return, worst case, rating;
  6. the row in watchlist/master.csv points at the latest report, is dated no earlier than it, and
     its next step doesn't ask for a 5-year drawdown the model already has (added 2026-11-26:
     eight rows still asked for finished drawdowns and four pointed at superseded reports);
  7. each events/calendar.csv row for the name that carries a rating quotes the engine's rating,
     buy-below and latest report (added 2026-11-26: six rows were stale);
  8. the latest report states the engine's buy window: its range, or that no price passes
     (added 2026-11-26: NMIH's report said "a buy at $32.89" when no price passed every gate);
  9. the MetricDuck windows in watchlist/drawdowns/<T>.csv ("start..end" in the source column)
     cover drawdown_since up to two years before the price date, with no gap over 5 days, whenever
     the history reaches back past Massive's 2 years (added 2026-11-26: NMIH skipped 17 months);
 10. the ethics check has a row for each required search (SEC, FTC, CFPB, state attorneys general,
     and FDA for biotech), or the model's hold_reason says the ethics check is incomplete
     (added 2026-11-26: eight reports had one combined search or none).
Once per run, not per folder (added 2026-11-28):
 11. watchlist/compounder_scores.csv: exact header, CRLF, a row for every master.csv ticker and none
     for a ticker not in it, valid tiers, total_score = the sum of the five subscores, the tier the
     total earns, at least 2 kill switches and a source for every scored row, blanks when Unscored;
 12. watchlist/discovery_log.csv: exact header, CRLF, lens A-H, a valid status, a reason for every
     rejected or pruned row, every promoted ticker in master.csv;
 13. the CRLF files (master.csv, history.csv, events/calendar.csv, events/scorecard.csv, and since 2026-11-28
     macro/snapshots.csv and portfolio/risk_tags.csv) end every line in CRLF (rule 30); the macro ledger's header,
     endpoints, dates, numeric values and sources are valid.
Prints each discrepancy; exit code 1 if any. Added 2026-11-25: watchlist rows, report titles and
drawdowns were typed by hand and nothing checked them against the engine.
"""
import csv
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))

from engine.__main__ import run  # noqa: E402
from engine.common import history_years, load_config, window_text  # noqa: E402
import compounder  # noqa: E402
import discovery  # noqa: E402
import drawdown  # noqa: E402
from _paths import TargetError, resolve_target  # noqa: E402

NUM = r"[−\-+]?\d+(?:\.\d+)?"


def num(s):
    return float(s.replace("−", "-").replace(",", ""))


def watchlist_rows(text):
    """Rated rows of the watchlist table: ticker -> list of cells."""
    rows = {}
    for line in text.splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) >= 8 and cells[1] in ("BUY", "WATCH", "PASS"):
            rows[cells[0]] = cells
    return rows


def check_watchlist_row(t, cells, c, r):
    out = []
    d = r["decision"]
    if cells[1] != d["rating"]:
        out.append(f"watchlist rating {cells[1]} vs engine {d['rating']}")
    m = re.match(r"\$(" + NUM + r")", cells[2])
    if not m or abs(num(m.group(1)) - c["price"]) > 0.005:
        out.append(f"watchlist price '{cells[2]}' vs model {c['price']}")
    m = re.match(r"\$(" + NUM + r")", cells[3])
    if not m or abs(num(m.group(1)) - r["buy_below"]) > 0.005:
        out.append(f"watchlist buy-below '{cells[3]}' vs engine {r['buy_below']:.2f}")
    away = re.search(r"\(([+−\-]\d+)% away\)", cells[3])
    if away:
        want = round((c["price"] / r["buy_below"] - 1) * 100)
        if num(away.group(1)) != want:
            out.append(f"watchlist '{away.group(0)}' vs computed {want:+d}%")
    m = re.match(r"\$(" + NUM + r")", cells[4])
    if not m or abs(num(m.group(1)) - r["trim_above"]) > 0.005:
        out.append(f"watchlist trim-above '{cells[4]}' vs engine {r['trim_above']:.2f}")
    m = re.match(r"(" + NUM + r")% / (" + NUM + r")%", cells[5])
    if not m or abs(num(m.group(1)) - round(r["expected_return_per_year"] * 100, 1)) > 0.051 \
            or abs(num(m.group(2)) - round(r["compounded_return_per_year"] * 100, 1)) > 0.051:
        out.append(f"watchlist returns '{cells[5]}' vs engine {r['expected_return_per_year']:.1%} / "
                   f"{r['compounded_return_per_year']:.1%}")
    m = re.match(r"(" + NUM + r")%", cells[6])
    if not m or num(m.group(1)) != round(r["worst_total_return"] * 100):
        out.append(f"watchlist worst case '{cells[6]}' vs engine {r['worst_total_return']:.0%}")
    return out


def master_rows(path=ROOT / "watchlist" / "master.csv"):
    with open(path, newline="") as fh:
        return {r["ticker"]: r for r in csv.DictReader(fh)}


def check_master_row(t, row, c, reports, need_years):
    out = []
    if reports:
        want = f"coverage/{t}/{reports[-1].name}"
        if row["research"] != want:
            out.append(f"master.csv research '{row['research']}' vs latest report {want}")
        if row["last_researched"] < reports[-1].stem.removeprefix("report-")[:10]:
            out.append(f"master.csv last_researched {row['last_researched']} is before {reports[-1].name}")
    elif not row["research"].startswith(f"coverage/{t}/"):
        out.append(f"master.csv research '{row['research']}' is outside coverage/{t}/")
    yrs = history_years(c)
    enough = c.get("listed_on") or (yrs is not None and yrs >= need_years - 0.02)
    if enough and "5-year drawdown" in row["next_step"].lower():
        out.append(f"master.csv next step asks for a 5-year drawdown the model already has: '{row['next_step']}'")
    return out


def calendar_rows(path=ROOT / "events" / "calendar.csv"):
    with open(path, newline="") as fh:
        return list(csv.DictReader(fh))


def check_calendar(t, rows, r, reports):
    out = []
    for row in rows:
        if row["ticker"] != t or not row["our_view"].startswith(("BUY", "WATCH")):
            continue
        view = row["our_view"]
        if not view.startswith(r["decision"]["rating"]):
            out.append(f"calendar {row['date']}: '{view}' vs engine rating {r['decision']['rating']}")
        m = re.search(r"buy below \$?(" + NUM + ")", view)
        if not m or abs(num(m.group(1)) - r["buy_below"]) > 0.005:
            out.append(f"calendar {row['date']}: '{view}' vs engine buy-below {r['buy_below']:.2f}")
        if reports and f"coverage/{t}/{reports[-1].name}" not in view:
            out.append(f"calendar {row['date']}: '{view}' does not cite the latest report {reports[-1].name}")
    return out


def check_buy_window_stated(name, text, bw):
    """Rule 8: the latest report says what the engine's buy window is."""
    low = text.lower()
    if "buy window" not in low:
        return [f"{name}: does not state the engine's buy window"]
    if bw["exists"]:
        lows = [] if bw.get("low") is None else [f"{bw['low']:.2f}"]          # v2.1 windows have no floor
        if any(x not in text for x in lows + [f"{bw['high']:.2f}"]):
            return [f"{name}: buy window {window_text(bw, '-')} not quoted"]
    elif not re.search(r"no price (passes|at which)|buy window:? ?(\*\*)? ?none|no buy window", low):
        return [f"{name}: the engine has no buy window but the report doesn't say so"]
    return []


WINDOW = re.compile(r"(\d{4}-\d{2}-\d{2})\.\.(\d{4}-\d{2}-\d{2})")


def check_history_windows(t, c, path=None):
    """Rule 9: MetricDuck windows cover drawdown_since up to Massive's 2 years, no gap over 5 days."""
    from datetime import date, timedelta
    try:
        since, pdate = date.fromisoformat(c["drawdown_since"]), date.fromisoformat(c["price_date"])
    except (KeyError, TypeError, ValueError):
        return []                          # the engine's own gate reports a missing drawdown_since
    massive_from = pdate - timedelta(days=730)
    if since >= massive_from - timedelta(days=5):
        return []                          # Massive's 2 years cover it (e.g. listed recently)
    path = path or ROOT / "watchlist" / "drawdowns" / f"{t}.csv"
    if not path.exists():
        return [f"history before {massive_from} needs MetricDuck windows in watchlist/drawdowns/{t}.csv"]
    spans = sorted((date.fromisoformat(a), date.fromisoformat(b))
                   for a, b in WINDOW.findall(path.read_text()))
    if not spans:
        return [f"watchlist/drawdowns/{t}.csv names no MetricDuck window (start..end)"]
    out, reach = [], spans[0][1]
    if spans[0][0] > since:
        out.append(f"MetricDuck windows start {spans[0][0]}, after drawdown_since {since}")
    for a, b in spans[1:]:
        if (a - reach).days > 5:
            out.append(f"gap in MetricDuck windows: {reach} to {a}")
        reach = max(reach, b)
    if (massive_from - reach).days > 5:
        out.append(f"MetricDuck windows end {reach}; Massive's 2 years start about {massive_from}")
    return out


ETHICS_ROWS = {"SEC": r"\bSEC\b", "FTC": r"\bFTC\b", "CFPB": r"\bCFPB\b", "state attorneys general": r"attorney"}


def check_ethics(c, reports):
    """Rule 10: every required search has a row, or hold_reason says ethics is incomplete."""
    if "ethic" in str(c.get("hold_reason", "")).lower():
        return []
    # Every ethics section counts: a later report may record only a decision and point back to the
    # search table (fixed 2026-11-26: the check read only the newest section and missed earlier rows).
    texts = [r.read_text() for r in reports]
    if reports and (reports[0].parent / "sources.md").exists():
        texts.append((reports[0].parent / "sources.md").read_text())
    section = "\n".join(m.group(0) for t in texts
                        for m in re.finditer(r"^## (?:\d\. )?Ethics.*?(?=\n## |\Z)", t, re.M | re.S))
    need = dict(ETHICS_ROWS, **({"FDA": r"\bFDA\b"} if c.get("type") == "biotech" else {}))
    missing = [k for k, pat in need.items() if not re.search(pat, section)]
    return [f"ethics check has no row for: {', '.join(missing)} (do the searches or set hold_reason)"] if missing else []


def check(ticker, watch, master=None, calendar=None):
    folder = ROOT / "coverage" / ticker
    c = json.loads((folder / "model.json").read_text())
    out = []
    try:
        _, _, r = run(c)
    except Exception as e:  # noqa: BLE001 - report any engine failure as a discrepancy
        return [f"engine error: {e}"]
    reports = sorted(folder.glob("report-*.md"))
    first_pass = str(c.get("_note", "")).startswith("FIRST PASS")
    if not reports:
        if not first_pass:
            out.append("no report and _note does not start with 'FIRST PASS'")
        if not c.get("hold_reason"):
            out.append("first-pass model without hold_reason could rate BUY")
    else:
        title = reports[-1].read_text().splitlines()[0]
        m = re.search(r":\s*(BUY|WATCH|PASS)\b.*buy below \$(" + NUM + ")", title)
        if not m:
            out.append(f"{reports[-1].name}: title has no rating and buy-below")
        else:
            if m.group(1) != "PASS" and m.group(1) != r["decision"]["rating"]:
                out.append(f"{reports[-1].name}: title says {m.group(1)}, engine says {r['decision']['rating']}")
            if abs(num(m.group(2)) - r["buy_below"]) > 0.005:
                out.append(f"{reports[-1].name}: title buy-below {m.group(2)} vs engine {r['buy_below']:.2f}")
        text = reports[-1].read_text()
        out += check_buy_window_stated(reports[-1].name, text, r["decision"]["buy_window"])
        out += check_ethics(c, reports)
        if "Engine decision" not in text:
            out.append(f"{reports[-1].name}: no 'Engine decision' section listing the gates")
        else:
            for name, ok, _ in r["decision"]["gates"]:
                if not ok and name.lower() not in text.lower():
                    out.append(f"{reports[-1].name}: engine fails gate '{name}' but the report doesn't say so")
            # The reverse: a gate the report still lists as failed but the engine now passes (stale text).
            section = text[text.index("Engine decision"):].split("\n\n## ")[0].split("\nWarnings")[0]
            listed = {name for name, _, _ in r["decision"]["gates"]
                      if re.search(r"^- " + re.escape(name) + r"\b", section, re.M | re.I)}
            passing = {name for name, ok, _ in r["decision"]["gates"] if ok}
            for name in sorted(listed & passing):
                out.append(f"{reports[-1].name}: lists gate '{name}' as failed but the engine passes it now")
    out += check_history_windows(ticker, c)
    prices = folder / "prices.csv"
    if prices.exists():
        rows = drawdown.load(prices)
        f = drawdown.worst_fall(rows)[0]
        if abs(f - c.get("worst_drawdown_2y", 0)) > 0.0005:
            out.append(f"worst_drawdown_2y {c.get('worst_drawdown_2y')} vs prices.csv {f:.4f}")
        if c.get("drawdown_since") != rows[0][0].isoformat():
            out.append(f"drawdown_since {c.get('drawdown_since')} vs prices.csv first date {rows[0][0]}")
    if master is not None:
        if ticker in master:
            need = load_config()["targets"].get("drawdown_history_years", 5)
            out += check_master_row(ticker, master[ticker], c, reports, need)
        else:
            out.append("coverage folder has no row in watchlist/master.csv")
    if calendar is not None:
        out += check_calendar(ticker, calendar, r, reports)
    if ticker in watch:
        out += check_watchlist_row(ticker, watch[ticker], c, r)
    elif reports:
        out.append("has a report but no rated row in portfolio/watchlist.md")
    return out


CRLF_FILES = ("watchlist/master.csv", "watchlist/history.csv", "events/calendar.csv", "events/scorecard.csv",
              "macro/snapshots.csv", "portfolio/risk_tags.csv",   # these two added 2026-11-28
              "macro/market_tape.csv")                           # added 2026-11-28 (live activation)


def crlf_problems(path):
    """Rule 30: a CRLF file whose lines don't all end in CRLF was rewritten by read_text()/write_text()."""
    raw = pathlib.Path(path).read_bytes()
    lines = raw.split(b"\n")
    if lines[-1] != b"" or any(not ln.endswith(b"\r") for ln in lines[:-1]):
        return ["not every line ends in CRLF (rule 30)"]
    return []


def check_ledgers(master, root=ROOT):
    """Rules 11-13: the two ledgers and the CRLF files, checked once per run."""
    out = [f"watchlist/compounder_scores.csv: {p}"
           for p in compounder.check(root / "watchlist" / "compounder_scores.csv", master, root)]
    out += [f"watchlist/discovery_log.csv: {p}"
            for p in discovery.check(root / "watchlist" / "discovery_log.csv", master)]
    for f in CRLF_FILES:
        if (root / f).exists():
            out += [f"{f}: {p}" for p in crlf_problems(root / f)]
    import macro_regime
    out += [f"macro/snapshots.csv: {p}" for p in macro_regime.ledger_problems(root / "macro" / "snapshots.csv")
            if "CRLF" not in p]                       # CRLF is reported once, above
    out += [f"macro/market_tape.csv: {p}" for p in macro_regime.tape_problems(root / "macro" / "market_tape.csv")
            if "CRLF" not in p]
    import update_bars
    out += update_bars.bars_problems(root)
    return out


def main(argv):
    # Targets may be tickers, coverage folders or files in them, from any working directory (2026-12-02).
    try:
        tickers = [resolve_target(a).ticker for a in argv[1:]]
    except TargetError as e:
        print(f"check_coverage: {e}")
        return 2
    tickers = tickers or sorted(p.name for p in (ROOT / "coverage").iterdir() if (p / "model.json").exists())
    watch = watchlist_rows((ROOT / "portfolio" / "watchlist.md").read_text())
    master = master_rows()
    calendar = calendar_rows()
    total = 0
    for t in tickers:
        problems = check(t, watch, master, calendar)
        total += len(problems)
        for p in problems:
            print(f"{t}: {p}")
    for p in check_ledgers(master):
        total += 1
        print(p)
    print(f"{total} discrepancy(ies) in {len(tickers)} coverage folder(s)")
    return 1 if total else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
