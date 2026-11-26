"""Check every coverage folder against a fresh engine run.

    python3 tools/check_coverage.py [TICKER ...]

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
     buy-below and latest report (added 2026-11-26: six rows were stale).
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
from engine.common import history_years, load_config  # noqa: E402
import drawdown  # noqa: E402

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
        if row["last_researched"] < reports[-1].stem.removeprefix("report-"):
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


def main(argv):
    tickers = argv[1:] or sorted(p.name for p in (ROOT / "coverage").iterdir() if (p / "model.json").exists())
    watch = watchlist_rows((ROOT / "portfolio" / "watchlist.md").read_text())
    master = master_rows()
    calendar = calendar_rows()
    total = 0
    for t in tickers:
        problems = check(t, watch, master, calendar)
        total += len(problems)
        for p in problems:
            print(f"{t}: {p}")
    print(f"{total} discrepancy(ies) in {len(tickers)} coverage folder(s)")
    return 1 if total else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
