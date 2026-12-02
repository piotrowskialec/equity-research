"""Keep watchlist/bars_2y/ current at 0 extra Massive calls: read-only on its inputs, append-only on the bars.

    python3 tools/update_bars.py [YYYY-MM-DD]      (default: the latest watchlist/prices/ file)

watchlist/bars_2y/<TICKER>.csv (columns date,close,source; LF line endings) holds 2-year daily closes for SPY and
every valued name (backfilled 2026-11-28 from Massive /v2/aggs/ticker/{T}/range/1/day/2024-11-27/2026-11-27,
split-adjusted). It is kept apart from coverage/<T>/prices.csv, which holds only the 5-year drawdown anchors and is
checked against each model by tools/check_coverage.py: this tool never touches prices.csv.

For the day given, it appends:
  - SPY's close from macro/market_tape.csv (step 2b writes it from the grouped bar);
  - each valued name's close (master.csv RATED or FIRST_PASS with a coverage model) from watchlist/prices/<date>.csv.
A date already in a bars file with the same close is skipped (idempotent); the same date with a different close, or a
date older than the file's last date, is a data problem: reported and nothing written for that ticker. A valued name
with no bars file is reported ("backfill first"), never started from one close. Exit 1 on any data problem.
Added 2026-11-28.
"""
import csv
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
BARS = ROOT / "watchlist" / "bars_2y"
PRICES = ROOT / "watchlist" / "prices"
TAPE = ROOT / "macro" / "market_tape.csv"
MASTER = ROOT / "watchlist" / "master.csv"
VALUED = ("RATED", "FIRST_PASS")


def read_bars(path):
    """[(date, close)] in file order."""
    with open(path, newline="") as fh:
        return [(r["date"], float(r["close"])) for r in csv.DictReader(fh)]


def valued_tickers(root=ROOT):
    with open(root / "watchlist" / "master.csv", newline="") as fh:
        rows = list(csv.DictReader(fh))
    return sorted(r["ticker"] for r in rows if r["status"] in VALUED and (root / "coverage" / r["ticker"] / "model.json").exists())


def closes_for(day, root=ROOT):
    """ticker -> (close, source, close as written) for the day: watchlist prices file plus SPY from the tape.
    The close is copied as written in the source file, never reformatted."""
    out = {}
    pf = root / "watchlist" / "prices" / f"{day}.csv"
    if pf.exists():
        with open(pf, newline="") as fh:
            for r in csv.DictReader(fh):
                close = _close(r.get("close"))
                if close is not None:   # a blank or bad close reads as "no close", reported by update() (2026-12-02)
                    out[r["ticker"]] = (close, r.get("source", "") or f"watchlist/prices/{day}.csv",
                                        r["close"].strip())
    tape = root / "macro" / "market_tape.csv"
    if tape.exists():
        with open(tape, newline="") as fh:
            for r in csv.DictReader(fh):
                if r["date"] == day and r["ticker"] == "SPY" and _close(r.get("close")) is not None:
                    out["SPY"] = (_close(r["close"]), r["source"], r["close"].strip())
    return out


def _close(raw):
    """A positive float from a close cell, or None for a blank, non-numeric or non-positive cell."""
    try:
        v = float(str(raw).strip())
    except (TypeError, ValueError):
        return None
    return v if v > 0 else None


BARS_FIELDS = ["date", "close", "source"]


def bars_problems(root=ROOT):
    """Header, LF line endings, strictly rising dates, positive closes and a source on every row of each
    watchlist/bars_2y/ file, plus a file for SPY and for every valued name (check_coverage.py)."""
    root = pathlib.Path(root)
    d = root / "watchlist" / "bars_2y"
    if not d.exists():
        return []
    out = []
    for t in ["SPY"] + valued_tickers(root):
        if not (d / f"{t}.csv").exists():
            out.append(f"watchlist/bars_2y/{t}.csv: missing: backfill 2 years before the next stress run")
    for path in sorted(d.glob("*.csv")):
        name = f"watchlist/bars_2y/{path.name}"
        raw = path.read_bytes()
        if b"\r" in raw:
            out.append(f"{name}: has CR characters (bars files are LF)")
        if raw and not raw.endswith(b"\n"):
            out.append(f"{name}: last line has no newline")
        rows = list(csv.reader(raw.decode().splitlines()))
        if not rows or rows[0] != BARS_FIELDS:
            out.append(f"{name}: header must be {','.join(BARS_FIELDS)}")
            continue
        last = ""
        for i, r in enumerate(rows[1:], 2):
            if len(r) != 3:
                out.append(f"{name}: line {i}: {len(r)} columns")
                continue
            if r[0] <= last:
                out.append(f"{name}: line {i}: date {r[0]} not after {last} (append-only, no duplicates)")
            last = max(last, r[0])
            try:
                ok = float(r[1]) > 0
            except ValueError:
                ok = False
            if not ok:
                out.append(f"{name}: line {i}: close '{r[1]}' must be a positive number")
            if not r[2].strip():
                out.append(f"{name}: line {i}: no source")
    return out


def update(day, root=ROOT):
    """(appended, skipped, problems) for one day."""
    closes = closes_for(day, root)
    appended, skipped, problems = [], [], []
    if not (root / "watchlist" / "prices" / f"{day}.csv").exists():
        # No live bars for the day (holiday, not yet published, connector down): say so once, write nothing.
        problems.append(f"no watchlist/prices/{day}.csv: no closes saved for {day} (holiday, unpublished bar or "
                        "connector problem); nothing appended")
        return appended, skipped, problems
    for t in ["SPY"] + valued_tickers(root):
        path = root / "watchlist" / "bars_2y" / f"{t}.csv"
        if not path.exists():
            problems.append(f"{t}: no watchlist/bars_2y/{t}.csv: backfill 2 years first (one Massive call)")
            continue
        if t not in closes:
            problems.append(f"{t}: no close for {day} (" + ("macro/market_tape.csv" if t == "SPY" else
                                                           f"watchlist/prices/{day}.csv") + ")")
            continue
        close, src, raw_close = closes[t]
        rows = read_bars(path)
        have = dict(rows)
        if day in have:
            if abs(have[day] - close) > 1e-9:
                problems.append(f"{t}: {day} already has close {have[day]}, the day's file says {close}")
            else:
                skipped.append(t)
            continue
        if rows and day < rows[-1][0]:
            problems.append(f"{t}: {day} is older than the last bar {rows[-1][0]} (append-only)")
            continue
        raw = path.read_bytes()
        if raw and not raw.endswith(b"\n"):
            raw += b"\n"
        path.write_bytes(raw + f"{day},{raw_close},{src}\n".encode())
        appended.append(t)
    return appended, skipped, problems


def main(argv):
    if len(argv) > 1:
        day = argv[1]
    else:
        files = sorted(PRICES.glob("*.csv"))
        if not files:
            print("no watchlist/prices/ file")
            return 1
        day = files[-1].stem
    appended, skipped, problems = update(day)
    print(f"{day}: {len(appended)} bar(s) appended ({', '.join(appended) or 'none'}), {len(skipped)} already there")
    for p in problems:
        print("DATA PROBLEM:", p)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
