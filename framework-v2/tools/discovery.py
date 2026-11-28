"""Discovery log: every name a Discovery Hunt (Tier 2 lens) looked at, and what became of it.

    python3 tools/discovery.py seen TICKER [TICKER ...]     run BEFORE a lens screens anything
    python3 tools/discovery.py facets                         the eight facets A-H
    python3 tools/discovery.py add 'date,lens,ticker,market_cap_mn,status,primary_signal,reason,screen_query'

`watchlist/discovery_log.csv` (CRLF) is append-only: a name's history is every row for it, newest
last. Status is one of:
  staged     survived a lens; waits in the handoff for a hand session or the user
  promoted   accepted into watchlist/master.csv (the ticker must be there)
  rejected   failed a floor, the North Star or the exclusions; the reason is required
  pruned     was in master.csv and was nominated out; the reason is required
`seen` prints each ticker's earlier rows, so a lens never re-screens a rejected or pruned name
unless a new fundamental inflection (a filing, with its accession) is written in the new row's
primary_signal. `seen` exits 0 either way; it informs, it doesn't block.
market_cap_mn is the market value in $M from a dated source, or blank if not measured (never a
guess). Added 2026-11-28.
"""
import csv
import io
import pathlib
import sys
from datetime import date

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))

import csvrow  # noqa: E402
from compounder import csv_shape_problems  # noqa: E402

PATH = ROOT / "watchlist" / "discovery_log.csv"
FIELDS = ["date", "lens", "ticker", "market_cap_mn", "status", "primary_signal",
          "rejection_or_kill_reason", "screen_query"]
# Facets A-H since 2026-11-28 (watchlist/DAILY_ROUTINE.md step 5, Tier 2). A-E stay valid letters, so any row written
# under the old A-E lenses still validates; the old lens methods live on inside the facets (see FACET_NAMES).
LENSES = ("A", "B", "C", "D", "E", "F", "G", "H")
FACET_NAMES = {
    "A": "High-growth and hidden-segment compounders (>= 15% revenue growth)",
    "B": "Mature quality, GARP and buyback cannibals (< 15% growth; -20% to -40% drawdown sweet spot)",
    "C": "Financials (banks, insurers, exchanges, asset managers)",
    "D": "Trough-cycle industrials, materials, energy and homebuilders (5-year normalized owner FCF)",
    "E": "REITs, infrastructure and regulated utilities (engine/real_assets.py)",
    "F": "Clinical biotech and life-science catalysts (cash floor, 3-12 month readout)",
    "G": "Special situations, spin-offs, sum-of-parts (tools/sotp_check.py) and $200M-$500M small caps (2% cap)",
    "H": "Full-market anomaly intersection (dislocation_sql.py x Form 4 cluster buys x AI-tagged 8-Ks x filing signals)",
}
# The pre-2026-11-28 lenses and where their method now runs (no log rows used them).
OLD_LENSES = {"A": "Hidden Segment Inflection -> facet A", "B": "Filing signal plus cluster insider buying -> facet H",
              "C": "Ecosystem adjacency -> a method inside any facet", "D": "Dislocated quality compounders -> facets B and H",
              "E": "Secular bottleneck and pricing power -> facet B"}
STATUSES = ("staged", "promoted", "rejected", "pruned")
NEEDS_REASON = ("rejected", "pruned")


def read_rows(path=PATH):
    path = pathlib.Path(path)
    if not path.exists():
        return []
    with open(path, newline="") as fh:
        return list(csv.DictReader(fh))


def validate_row(r, master=None):
    t = r.get("ticker", "").strip()
    out = []
    where = t or "(no ticker)"
    if not t:
        out.append("row with no ticker")
    try:
        date.fromisoformat(r.get("date", ""))
    except ValueError:
        out.append(f"{where}: date '{r.get('date', '')}' is not YYYY-MM-DD")
    if r.get("lens") not in LENSES:
        out.append(f"{where}: lens '{r.get('lens')}' is not one of {', '.join(LENSES)}")
    if r.get("status") not in STATUSES:
        out.append(f"{where}: status '{r.get('status')}' is not one of {', '.join(STATUSES)}")
    cap = r.get("market_cap_mn", "").strip()
    if cap:
        try:
            if float(cap) < 0:
                out.append(f"{where}: market_cap_mn {cap} is negative")
        except ValueError:
            out.append(f"{where}: market_cap_mn '{cap}' is not a number (leave it blank if not measured)")
    if r.get("status") in NEEDS_REASON and not r.get("rejection_or_kill_reason", "").strip():
        out.append(f"{where}: a {r['status']} row needs rejection_or_kill_reason")
    if not r.get("screen_query", "").strip():
        out.append(f"{where}: screen_query is empty (record the screen so it can be re-run or avoided)")
    if r.get("status") == "promoted" and master is not None and t not in master:
        out.append(f"{where}: promoted but not in watchlist/master.csv")
    return out


def check(path=PATH, master=None):
    path = pathlib.Path(path)
    if not path.exists():
        return [f"{path.name} is missing"]
    out = csv_shape_problems(path, FIELDS)
    if out:
        return out
    rows = read_rows(path)
    for r in rows:
        out += validate_row(r, master)
    dates = [r["date"] for r in rows]
    if dates != sorted(dates):
        out.append(f"{path.name}: rows are not in date order (the log is append-only, newest last)")
    return out


def seen(tickers, rows):
    """ticker -> its earlier rows (file order)."""
    want = {t.upper() for t in tickers}
    out = {t: [] for t in sorted(want)}
    for r in rows:
        if r["ticker"].upper() in want:
            out[r["ticker"].upper()].append(r)
    return out


def add(line, path=PATH, master=None):
    cols = next(csv.reader(io.StringIO(line)))
    if len(cols) != len(FIELDS):
        raise ValueError(f"{len(cols)} columns, need {len(FIELDS)}: {FIELDS}")
    row = dict(zip(FIELDS, cols))
    problems = validate_row(row, master)
    rows = read_rows(path)
    if rows and row["date"] < rows[-1]["date"]:
        problems.append(f"date {row['date']} is before the last row's {rows[-1]['date']}")
    if problems:
        raise ValueError("; ".join(problems))
    csvrow.append(str(path), line)


def main(argv):
    if len(argv) == 2 and argv[1] == "facets":
        for k, v in FACET_NAMES.items():
            print(f"{k}: {v}")
        return 0
    if len(argv) < 3 or argv[1] not in ("seen", "add"):
        sys.exit(__doc__)
    if argv[1] == "seen":
        for t, rows in seen(argv[2:], read_rows()).items():
            if not rows:
                print(f"{t}: never screened")
            for r in rows:
                why = f": {r['rejection_or_kill_reason']}" if r["rejection_or_kill_reason"] else ""
                print(f"{t}: {r['date']} lens {r['lens']} {r['status']}{why} (signal: {r['primary_signal']})")
        return 0
    with open(ROOT / "watchlist" / "master.csv", newline="") as fh:
        master = {r["ticker"]: r for r in csv.DictReader(fh)}
    try:
        add(argv[2], master=master)
    except ValueError as e:
        print("REFUSED:", e)
        return 1
    print("Added:", argv[2])
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
