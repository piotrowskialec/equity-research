"""Write a dated update report when a model's inputs change after its full report.

    python3 tools/update_report.py TICKER "<what changed, one sentence>" ["<new Bad case text>"] [--section FILE]

Writes coverage/<TICKER>/report-<today>.md (or <today>b, c, ... if one exists; never overwrites)
from a fresh engine run:
  - title, summary table, failed gates and warnings straight from the engine;
  - the next-event rows and the Weak / Expected / Strong rows copied from the previous report
    (their numbers must not have changed: the script refuses if a copied row's price disagrees
    with the engine);
  - the Bad row rebuilt from the engine, with the new description if given; with no new description
    and an unchanged Bad price, the Bad row is copied too (for updates that change no scenario);
  - --section FILE: a markdown section (e.g. "## 6. Ethics check (updated)") added after Position.
The previous report stays as the record. Added 2026-11-26, when four Bad cases were rebuilt after
the 5-year drawdowns came in and their reports needed every changed number from the engine.
Extended 2026-11-26: the MSFT ethics decision changed a gate but no scenario, and the tool could only
mark the Bad case "New".
"""
import json
import pathlib
import re
import sys
from datetime import date

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))

from engine.__main__ import run  # noqa: E402
from engine.common import ny_today  # noqa: E402
import drawdown  # noqa: E402


def money(x):
    return f"${x:,.2f}"


def pct(x, d=1):
    return f"{x * 100:+.{d}f}%".replace("-", "−")


def build(t, what_changed, bad_text=None, today=None, section=None):
    today = today or ny_today()  # New York date, not UTC (fixed 2026-11-28, rule 45)
    if isinstance(today, str):
        today = date.fromisoformat(today)
    folder = ROOT / "coverage" / t
    c = json.loads((folder / "model.json").read_text())
    s, _, r = run(c, today=today)
    # The report being updated is the latest one, today's included. Never overwrite a report: a
    # second update on the same day is report-<today>b.md, then c, ... (fixed 2026-11-26: a second
    # same-day update overwrote five reports written earlier that day).
    reports = sorted(folder.glob("report-*.md"))
    if not reports:
        raise SystemExit(f"{t}: no earlier report to update; write a full report with the valuation-3y skill")
    prev = reports[-1]
    old = prev.read_text().splitlines()
    title = re.match(rf"# (.+?) \({re.escape(t)}\)", old[0]) if old else None
    if title is None:
        raise SystemExit(f"{t}: {prev.name} does not start with a '# Name ({t})' title; "
                         "fix the previous report's first line or write a full report")
    name = title.group(1)
    # Scenario rows only: "| Weak | 25% | ..." (the summary table's "| Expected return / yr" must not match)
    rows = {k: next((l for l in old if re.match(rf"\| {k} \| \d+% \|", l)), None) for k in ("Bad", "Weak", "Expected", "Strong")}
    old_bad = rows.pop("Bad")
    for k, row in rows.items():
        if row is None:
            raise SystemExit(f"{t}: no {k} row in {prev.name}")
        price = re.search(r"\| \$([\d,]+\.\d\d)", row)
        if not price or abs(float(price.group(1).replace(",", "")) - s[k]["price"]) > 0.005:
            raise SystemExit(f"{t}: {k} row in {prev.name} does not match the engine ({s[k]['price']:.2f}); "
                             "more than the Bad case changed, so write a full report")
    ev = next(i for i, l in enumerate(old) if l.startswith("## 1."))
    ev_rows = [l for l in old[ev + 1: ev + 6] if l.startswith("|")]
    d, m = r["decision"], r["multiples_20pct_lower"]
    failed = [(n, why) for n, ok, why in d["gates"] if not ok]
    bad = c["scenarios"]["Bad"]
    divs = s["Bad"].get("divs", 0)
    bad_price = money(s["Bad"]["price"]) + (f" + {money(divs)} div" if divs else "")
    bad_desc = bad_text or ", ".join(f"{k} {v}" for k, v in bad.items() if k != "prob")
    old_bad_price = re.search(r"\| \$([\d,]+\.\d\d)", old_bad or "")
    bad_same = (bad_text is None and old_bad_price is not None
                and abs(float(old_bad_price.group(1).replace(",", "")) - s["Bad"]["price"]) <= 0.005)
    # A copied, unchanged Bad row is not new in this update: drop an earlier update's "New:" label.
    bad_row = old_bad.replace("**New:** ", "") if bad_same else (f"| Bad | {bad['prob']:.0%} | **New:** {bad_desc} | {bad_price} | "
                                        f"{pct(r['per_scenario_return_per_year']['Bad'])} |")
    L = [f"# {name} ({t}): {d['rating']} (engine), buy below {money(r['buy_below'])}",
         f"*Update of [`{prev.name}`]({prev.name}), made {today}. Price {money(c['price'])} on {c['price_date']} (Massive). "
         + ("Everything not shown here is in the earlier report. " if section else
            "Everything not shown here (the numbers, ethics, gaps) is in the earlier report. ")
         + 
         f"Engine run: `python3 -m engine coverage/{t}/model.json`. Every change is logged in `sources.md`.*", "",
         f"**What changed:** {what_changed}", ""]
    if (folder / "prices.csv").exists():
        f, hd, hc, ld, lc = drawdown.worst_fall(drawdown.load(folder / "prices.csv"))
        span = f"since listing on {c['listed_on']}" if c.get("listed_on") else "over 5 years"
        L += [f"Real worst 2-year fall {span}: **{pct(f)}** ({money(hc)} on {hd} to {money(lc)} on {ld}).", ""]
    L += ["| Expected return / yr | Compounded / yr | Chance of loss | Worst case | Buy below | Trim above |",
          "|---|---|---|---|---|---|",
          f"| {pct(r['expected_return_per_year'])} | {pct(r['compounded_return_per_year'])} | {r['chance_of_loss']:.0%} | "
          f"{pct(r['worst_total_return'], 0)} ({r['worst_scenario']}) | **{money(r['buy_below'])}** | {money(r['trim_above'])} |", "",
          f"**Engine decision: {d['rating']}.**" + (" Gates that failed:" if failed else " Every gate passes.")]
    L += [f"- {n}: {why}" + (";" if i < len(failed) - 1 else ".") for i, (n, why) in enumerate(failed)]
    L += ["", f"Warnings: {'; '.join(r['warnings']) or 'none'}.", "",
          f"**Buy window:** {d['buy_window']['why']}.", "",
          "## 1. Next event (unchanged)"] + ev_rows + ["",
          "## 2. Scenarios (bad case first)", "",
          "| Scenario | Chance | What has to happen | Price in 3 years | Return / yr |", "|---|---|---|---|---|",
          bad_row,
          rows["Weak"], rows["Expected"], rows["Strong"], "",
          f"- **With year-3 multiples 20% lower:** expected {pct(m['expected_return_per_year'])}/yr, buy below "
          f"{money(m['buy_below'])}, worst case {pct(m['worst_total_return'], 0)}, rating {m['rating']}.",
          f"- **Bad case check:** {pct(r['worst_total_return'], 0)} against the real worst 2-year fall of "
          f"{pct(c['worst_drawdown_2y'])}.",
          "- Chances, returns and year-3 multiples are judgment; "
          + ("no scenario changed." if bad_same else "the Weak, Expected and Strong cases are unchanged."), ""]
    L += ["## 5. Position",
          f"No buy unless every gate passes. Size limit {d['max_size']:.0%}"
          f"{' (single-event company)' if d['single_event'] else ''}; at that size the worst case costs the portfolio "
          f"{pct(d['portfolio_loss_at_worst'])}.", ""]
    if section:
        L += [section.strip(), ""]
    L += ["*Research, not personal financial advice.*", ""]
    out = folder / f"report-{today}.md"
    for suffix in "bcdefghijklmnopqrstuvwxyz":
        if not out.exists():
            break
        out = folder / f"report-{today}{suffix}.md"
    else:
        raise SystemExit(f"{t}: too many reports dated {today}")
    out.write_text("\n".join(L))
    return out


if __name__ == "__main__":
    args, section = sys.argv[1:], None
    if "--section" in args:
        i = args.index("--section")
        section = pathlib.Path(args[i + 1]).read_text()
        del args[i:i + 2]
    if len(args) not in (2, 3):
        sys.exit(__doc__)
    print("Wrote", build(args[0], args[1], args[2] if len(args) == 3 else None, section=section).relative_to(ROOT))
