"""Rewrite the numbers in portfolio/watchlist.md's rated rows from a fresh engine run.

    python3 tools/sync_watchlist.py

For each rated row (ticker, rating, price, buy-below, trim-above, returns, worst case, next event,
report), the rating, price, levels, returns and worst case come from the model's engine run, and the
report link points at the latest report. The next-event cell is kept. Prices are the model's research
price (the daily view in watchlist/daily/ re-prices them). Added 2026-11-26: four rows still quoted
old levels after their Bad cases were rebuilt.
"""
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from engine.__main__ import run  # noqa: E402


def away(price, buy_below):
    gap = round((price / buy_below - 1) * 100)
    return "at the level" if gap == 0 else f"{gap:+d}% away"


def row_for(t, cells):
    folder = ROOT / "coverage" / t
    c = json.loads((folder / "model.json").read_text())
    _, _, r = run(c)
    report = sorted(folder.glob("report-*.md"))[-1].name
    return ("| " + " | ".join([
        t, r["decision"]["rating"], f"${c['price']:.2f} ({c['price_date']})",
        f"${r['buy_below']:.2f} ({away(c['price'], r['buy_below'])})", f"${r['trim_above']:.2f}",
        f"{r['expected_return_per_year'] * 100:.1f}% / {r['compounded_return_per_year'] * 100:.1f}%",
        f"{r['worst_total_return'] * 100:.0f}%".replace("-", "−"), cells[7],
        f"[report](../coverage/{t}/{report})"]) + " |")


def sync(path=ROOT / "portfolio" / "watchlist.md"):
    lines, changed = path.read_text().splitlines(), 0
    for i, line in enumerate(lines):
        cells = [x.strip() for x in line.strip().strip("|").split("|")]
        if len(cells) >= 9 and cells[1] in ("BUY", "WATCH") and (ROOT / "coverage" / cells[0] / "model.json").exists():
            new = row_for(cells[0], cells)
            if new != line:
                lines[i], changed = new, changed + 1
    path.write_text("\n".join(lines) + "\n")
    return changed


if __name__ == "__main__":
    print(f"{sync()} watchlist row(s) rewritten from the engine")
