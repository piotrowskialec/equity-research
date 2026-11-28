"""Rewrite the numbers in portfolio/watchlist.md's rated rows, and the "our view" cell of
events/calendar.csv, from a fresh engine run.

    python3 tools/sync_watchlist.py

For each rated row (ticker, rating, price, buy-below, trim-above, returns, worst case, next event,
report), the rating, price, levels, returns and worst case come from the model's engine run, and the
report link points at the latest report. The next-event cell is kept. Prices are the model's research
price (the daily view in watchlist/daily/ re-prices them). Added 2026-11-26: four rows still quoted
old levels after their Bad cases were rebuilt. Calendar added 2026-11-26: six calendar rows still
quoted superseded buy-below prices or reports.
"""
import csv
import io
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from engine.__main__ import run  # noqa: E402


def away(price, buy_below):
    gap = round((price / buy_below - 1) * 100)
    return "at the level" if gap == 0 else f"{gap:+d}% away"


def latest_report(folder):
    """Name of the folder's latest report, or None for a first pass with no report yet."""
    reports = sorted(folder.glob("report-*.md"))
    return reports[-1].name if reports else None


def row_for(t, cells):
    """The engine's row for a rated name, or None when the folder has no report yet (fixed
    2026-11-28: a report-less FIRST_PASS folder raised IndexError)."""
    folder = ROOT / "coverage" / t
    report = latest_report(folder)
    if report is None:
        return None
    c = json.loads((folder / "model.json").read_text())
    _, _, r = run(c)
    return ("| " + " | ".join([
        t, r["decision"]["rating"], f"${c['price']:.2f} ({c['price_date']})",
        f"${r['buy_below']:.2f} ({away(c['price'], r['buy_below'])})", f"${r['trim_above']:.2f}",
        f"{r['expected_return_per_year'] * 100:.1f}% / {r['compounded_return_per_year'] * 100:.1f}%",
        f"{r['worst_total_return'] * 100:.0f}%".replace("-", "−"), cells[7],
        f"[report](../coverage/{t}/{report})"]) + " |")


def calendar_view(t):
    """The calendar's "our view" for a covered name: rating, buy-below and latest report."""
    folder = ROOT / "coverage" / t
    report = latest_report(folder)
    if report is None:
        return None
    _, _, r = run(json.loads((folder / "model.json").read_text()))
    return f"{r['decision']['rating']}, buy below {r['buy_below']:.2f} (coverage/{t}/{report})"


def sync_calendar(path=ROOT / "events" / "calendar.csv"):
    """Rewrite "our view" on rows of covered names that carry a rating. Only changed rows are
    re-written; every other line stays byte for byte (quoting, line endings). Returns the count."""
    raw = path.read_bytes().decode()
    nl = "\r\n" if "\r\n" in raw else "\n"
    lines = raw.split(nl)
    head = next(csv.reader([lines[0]]))
    i_t, i_v, changed = head.index("ticker"), head.index("our_view"), 0
    for k, line in enumerate(lines[1:], 1):
        if not line:
            continue
        row = next(csv.reader([line]))
        t = row[i_t]
        folder = ROOT / "coverage" / t
        if (folder / "model.json").exists() and any(folder.glob("report-*.md")) \
                and row[i_v].startswith(("BUY", "WATCH")):
            new = calendar_view(t)
            if new is not None and new != row[i_v]:
                row[i_v] = new
                out = io.StringIO()
                csv.writer(out, lineterminator="").writerow(row)
                lines[k], changed = out.getvalue(), changed + 1
    path.write_bytes(nl.join(lines).encode())
    return changed


def sync(path=ROOT / "portfolio" / "watchlist.md"):
    lines, changed = path.read_text().splitlines(), 0
    for i, line in enumerate(lines):
        cells = [x.strip() for x in line.strip().strip("|").split("|")]
        if len(cells) >= 9 and cells[1] in ("BUY", "WATCH") and (ROOT / "coverage" / cells[0] / "model.json").exists():
            new = row_for(cells[0], cells)
            if new is not None and new != line:
                lines[i], changed = new, changed + 1
    path.write_text("\n".join(lines) + "\n")
    return changed


if __name__ == "__main__":
    print(f"{sync()} watchlist row(s) rewritten from the engine")
    print(f"{sync_calendar()} calendar row(s) rewritten from the engine")
