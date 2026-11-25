"""Worst 2-year fall and price-history coverage from a prices.csv (columns date,close[,source]).

    python3 tools/drawdown.py coverage/<TICKER>/prices.csv

Prints the worst fall from a closing high to a later closing low within any 730-day window,
its dates, and the first and last dates in the file. Use the result for the model's
worst_drawdown_2y and drawdown_since. Added 2026-11-25 (drawdowns were computed by hand).
"""
import csv
import sys
from datetime import date


def load(path):
    rows = []
    with open(path, newline="") as fh:
        for r in csv.DictReader(fh):
            rows.append((date.fromisoformat(r["date"].strip()), float(r["close"])))
    rows.sort()
    if not rows:
        raise ValueError(f"{path}: no prices")
    return rows


def worst_fall(rows, window_days=730):
    """(fall, high_date, high, low_date, low): most negative low/high - 1 with low within window after high."""
    best = (0.0, None, None, None, None)
    for i, (hd, hc) in enumerate(rows):
        for ld, lc in rows[i + 1:]:
            if (ld - hd).days > window_days:
                break
            f = lc / hc - 1
            if f < best[0]:
                best = (f, hd, hc, ld, lc)
    return best


def main(argv):
    if len(argv) != 2:
        sys.exit(__doc__)
    rows = load(argv[1])
    f, hd, hc, ld, lc = worst_fall(rows)
    yrs = (rows[-1][0] - rows[0][0]).days / 365.25
    print(f"first {rows[0][0]}  last {rows[-1][0]}  ({yrs:.1f} years, {len(rows)} closes)")
    print(f"worst_drawdown_2y {f:.4f}: {hc} ({hd}) -> {lc} ({ld})")
    print(f"drawdown_since {rows[0][0]}")


if __name__ == "__main__":
    main(sys.argv)
