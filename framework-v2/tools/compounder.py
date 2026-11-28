"""Generational Compounder scorecard: business quality, kept apart from valuation cheapness.

    python3 tools/compounder.py show [TICKER ...]
    python3 tools/compounder.py add TICKER --date YYYY-MM-DD --roiic N --fcf N --moat N --owner N \\
        --variant N --kill "switch 1; switch 2[; switch 3]" --source coverage/<T>/report-<date>.md

`watchlist/compounder_scores.csv` (CRLF) is an append-only ledger, like `events/scorecard.csv`:
a re-score adds a row and never edits one, and a ticker's current score is its last row. `add`
computes `total_score` and `tier` from the five subscores, so neither is ever typed by hand
(standing rule 27), validates the row and appends it with `tools/csvrow.py`.

The five subscores follow the North Star criteria in `watchlist/DAILY_ROUTINE.md`; the number in
each column name is its maximum:
  roiic_runway_30      North Star 1: incremental ROIC and a 5-10 year reinvestment runway
  fcf_quality_20       North Star 2: FCF per diluted share after stock pay, cash conversion
  moat_trajectory_20   is the advantage widening or narrowing (filings, peer comparison)
  owner_alignment_15   North Star 4 plus insider ownership: management audit, skin in the game
  variant_catalyst_15  North Star 3: a dated, testable variant perception

Tiers come from the total: T1-Generational >= 80, T2-Compounder 65-79, T3-Cyclical/Watch 50-64,
Prune < 50. A name not yet scored from primary data is `Unscored` with every number blank: a
blank is honest, a guessed number is not. A scored row needs at least two quantitative kill
switches (North Star 5), separated by ";", and a source (the report that justifies the score).
The score never changes the engine's decision; it ranks what is worth the engine's time.
Added 2026-11-28.
"""
import argparse
import csv
import io
import pathlib
import sys
from datetime import date

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))

import csvrow  # noqa: E402

PATH = ROOT / "watchlist" / "compounder_scores.csv"
SUBSCORES = {"roiic_runway_30": 30, "fcf_quality_20": 20, "moat_trajectory_20": 20,
             "owner_alignment_15": 15, "variant_catalyst_15": 15}
FIELDS = ["ticker", "scored_date", *SUBSCORES, "total_score", "tier", "kill_switches", "source_ref"]
UNSCORED = "Unscored"
TIERS = [(80, "T1-Generational"), (65, "T2-Compounder"), (50, "T3-Cyclical/Watch"), (0, "Prune")]
TIER_NAMES = [name for _, name in TIERS] + [UNSCORED]
# Statuses that can never be scored: the name is outside what we may own.
UNSCOREABLE = ("EXCLUDED", "OUT_OF_UNIVERSE")


def tier_for(total):
    """The tier a total earns (total in 0-100)."""
    for floor, name in TIERS:
        if total >= floor:
            return name
    return "Prune"


def parse_number(s):
    try:
        return float(s)
    except (TypeError, ValueError):
        return None


def kill_switch_list(text):
    return [k.strip() for k in (text or "").split(";") if k.strip()]


def read_rows(path=PATH):
    """All ledger rows in file order (list of dicts). Missing file: no rows."""
    path = pathlib.Path(path)
    if not path.exists():
        return []
    with open(path, newline="") as fh:
        return list(csv.DictReader(fh))


def latest(rows):
    """ticker -> the ticker's last row (the current score)."""
    out = {}
    for r in rows:
        out[r["ticker"]] = r
    return out


def validate_row(r, master=None, root=ROOT):
    """Problems with one ledger row (empty list if none)."""
    t = r.get("ticker", "")
    out = []
    tier = r.get("tier", "")
    nums = {k: r.get(k, "") for k in [*SUBSCORES, "total_score"]}
    if not t:
        return ["row with no ticker"]
    if master is not None and t not in master:
        out.append(f"{t}: not in watchlist/master.csv")
    if tier not in TIER_NAMES:
        out.append(f"{t}: tier '{tier}' is not one of {', '.join(TIER_NAMES)}")
        return out
    if tier == UNSCORED:
        filled = [k for k, v in nums.items() if v.strip()] + (["scored_date"] if r.get("scored_date", "").strip() else [])
        if filled:
            out.append(f"{t}: Unscored row has numbers or a date in {', '.join(filled)} (leave them blank until scored)")
        return out
    # A scored row.
    if master is not None and t in master and master[t].get("status") in UNSCOREABLE:
        out.append(f"{t}: scored but master.csv status is {master[t]['status']}")
    try:
        date.fromisoformat(r.get("scored_date", ""))
    except ValueError:
        out.append(f"{t}: scored_date '{r.get('scored_date', '')}' is not YYYY-MM-DD")
    values = {}
    for k, cap in SUBSCORES.items():
        v = parse_number(nums[k])
        if v is None:
            out.append(f"{t}: {k} '{nums[k]}' is not a number")
        elif not 0 <= v <= cap:
            out.append(f"{t}: {k} {v:g} is outside 0-{cap}")
        else:
            values[k] = v
    total = parse_number(nums["total_score"])
    if total is None:
        out.append(f"{t}: total_score '{nums['total_score']}' is not a number")
    elif len(values) == len(SUBSCORES):
        s = sum(values.values())
        if abs(total - s) > 0.005:
            out.append(f"{t}: total_score {total:g} is not the sum of the five subscores ({s:g})")
        elif tier != tier_for(total):
            out.append(f"{t}: tier {tier} but a total of {total:g} is {tier_for(total)}")
    if len(kill_switch_list(r.get("kill_switches"))) < 2:
        out.append(f"{t}: a scored row needs at least 2 kill switches separated by ';' (North Star 5)")
    src = r.get("source_ref", "").strip()
    if not src:
        out.append(f"{t}: a scored row needs a source_ref (the report behind the score)")
    elif src.startswith(("coverage/", "screens/", "watchlist/")) and not (root / src).exists():
        out.append(f"{t}: source_ref {src} does not exist")
    return out


def check(path=PATH, master=None, root=ROOT):
    """Every problem in the ledger: header, line endings, each row, ordering, and master coverage."""
    path = pathlib.Path(path)
    if not path.exists():
        return [f"{path.name} is missing"]
    out = csv_shape_problems(path, FIELDS)
    if out:
        return out
    rows = read_rows(path)
    seen_dates = {}
    for r in rows:
        out += validate_row(r, master, root)
        d = r.get("scored_date", "")
        if d and r["tier"] != UNSCORED:
            if d < seen_dates.get(r["ticker"], ""):
                out.append(f"{r['ticker']}: scored_date {d} is before an earlier row's {seen_dates[r['ticker']]} "
                           "(the ledger is append-only, newest last)")
            seen_dates[r["ticker"]] = max(d, seen_dates.get(r["ticker"], ""))
    if master is not None:
        have = {r["ticker"] for r in rows}
        for t in master:
            if t not in have:
                out.append(f"{t}: in master.csv but has no row (add it as {UNSCORED})")
    return out


def csv_shape_problems(path, fields):
    """Header exactly `fields`, every line CRLF-terminated, every row the header's width."""
    raw = pathlib.Path(path).read_bytes()
    name = pathlib.Path(path).name
    if not raw:
        return [f"{name} is empty (it needs its header)"]
    out = []
    lines = raw.split(b"\n")
    if lines[-1] != b"":
        out.append(f"{name}: last line has no line ending")
    if any(not ln.endswith(b"\r") for ln in lines[:-1]):
        out.append(f"{name}: not every line ends in CRLF (edit it with tools/csvrow.py)")
    rows = list(csv.reader(io.StringIO(raw.decode("utf-8"), newline="")))
    if rows[0] != fields:
        out.append(f"{name}: header {rows[0]} is not {fields}")
        return out
    for n, row in enumerate(rows[1:], 2):
        if len(row) != len(fields):
            out.append(f"{name}: line {n} has {len(row)} columns, header has {len(fields)}")
    return out


def make_row(ticker, scored_date, subscores, kill_switches, source_ref):
    """A complete ledger row (dict) with total and tier computed."""
    total = round(sum(subscores[k] for k in SUBSCORES), 2)
    row = {"ticker": ticker, "scored_date": scored_date, "total_score": f"{total:g}",
           "tier": tier_for(total), "kill_switches": kill_switches, "source_ref": source_ref}
    row.update({k: f"{subscores[k]:g}" for k in SUBSCORES})
    return row


def to_csv_line(row):
    buf = io.StringIO()
    csv.writer(buf, lineterminator="").writerow([row[k] for k in FIELDS])
    return buf.getvalue()


def add(row, path=PATH, master=None, root=ROOT):
    """Validate one row and append it (CRLF) with csvrow. Raises ValueError on any problem."""
    problems = validate_row(row, master, root)
    prev = latest(read_rows(path)).get(row["ticker"])
    if prev and prev["tier"] != UNSCORED and row["scored_date"] < prev["scored_date"]:
        problems.append(f"{row['ticker']}: scored_date {row['scored_date']} is before the current row's {prev['scored_date']}")
    if problems:
        raise ValueError("; ".join(problems))
    csvrow.append(str(path), to_csv_line(row))


def label(row):
    """Short daily-report label: 'T2-Compounder 72', or '' when unscored or missing."""
    if not row or row.get("tier") in ("", UNSCORED):
        return ""
    return f"{row['tier']} {row['total_score']}"


def main(argv):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("show")
    s.add_argument("tickers", nargs="*")
    a = sub.add_parser("add")
    a.add_argument("ticker")
    a.add_argument("--date", required=True)
    for flag, key in (("--roiic", "roiic_runway_30"), ("--fcf", "fcf_quality_20"), ("--moat", "moat_trajectory_20"),
                      ("--owner", "owner_alignment_15"), ("--variant", "variant_catalyst_15")):
        a.add_argument(flag, dest=key, type=float, required=True)
    a.add_argument("--kill", required=True, help="2-3 kill switches separated by ';'")
    a.add_argument("--source", required=True)
    args = ap.parse_args(argv[1:])
    if args.cmd == "show":
        cur = latest(read_rows())
        for t in args.tickers or sorted(cur):
            r = cur.get(t)
            print(f"{t}: " + (label(r) or (UNSCORED if r else "no row")) +
                  (f" (scored {r['scored_date']}; kill switches: {r['kill_switches']}; source {r['source_ref']})"
                   if label(r) else ""))
        return 0
    with open(ROOT / "watchlist" / "master.csv", newline="") as fh:
        master = {r["ticker"]: r for r in csv.DictReader(fh)}
    row = make_row(args.ticker, args.date, {k: getattr(args, k) for k in SUBSCORES}, args.kill, args.source)
    try:
        add(row, master=master)
    except ValueError as e:
        print("REFUSED:", e)
        return 1
    print(f"Added {args.ticker}: {label(row)}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
