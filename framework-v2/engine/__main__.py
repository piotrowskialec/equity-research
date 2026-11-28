"""Run a company file: python3 -m engine <company.json> [out.csv]

The file's "type" picks the model: "growth", "financial", "biotech" or "real_asset" (REITs, infrastructure,
regulated utilities; added 2026-11-28).
"""
import csv
import json
import sys

from . import biotech, financials, growth, real_assets
from .common import HORIZON, decide, load_config, summarize

MODELS = {"growth": growth, "financial": financials, "biotech": biotech, "real_asset": real_assets}


STRESS_KEYS = {"growth": "multiple_y3", "financial": "price_to_book_y3", "real_asset": "price_to_affo_y3"}


def stressed(c, factor=0.8):
    """Copy of the model with every year-3 multiple scaled by `factor` (biotech: each drug's sales multiple)."""
    d = json.loads(json.dumps(c))
    if d["type"] == "biotech":
        for drug in d["drugs"]:
            drug["sales_multiple"] = drug.get("sales_multiple", biotech.DEFAULT_SALES_MULTIPLE) * factor
    else:
        for s in d["scenarios"].values():
            s[STRESS_KEYS[d["type"]]] *= factor
    return d


def run(c, cfg=None, today=None, stress=True):
    """Value one company and decide. Targets come from config/framework.yaml, never the model file."""
    cfg = cfg or load_config()
    for key in ("buy_return", "trim_return"):
        if key in c:
            raise ValueError(f"{key} in a model file is not allowed: targets live in config/framework.yaml")
    model = MODELS[c["type"]]
    scenarios, detail = model.project(c)
    t = cfg["targets"]
    result = summarize(c["price"], scenarios, buy_return=t["buy_return_per_year"],
                       trim_return=t["trim_return_per_year"])
    result["warnings"] = model.warnings(c, scenarios, detail)
    result["decision"] = decide(c, result, result["warnings"], cfg, today)
    if stress:
        _, _, r2 = run(stressed(c), cfg, today, stress=False)
        result["multiples_20pct_lower"] = {k: r2[k] for k in (
            "expected_return_per_year", "compounded_return_per_year", "buy_below", "worst_total_return")}
        result["multiples_20pct_lower"]["rating"] = r2["decision"]["rating"]
    if c["type"] == "growth":
        ev = c["price"] * c["shares_mn"] + c.get("net_debt_mn", 0.0)
        if c["fcf0_mn"] > 0:
            result["growth_price_assumes_10y"] = {
                r: growth.implied_growth(ev, c["fcf0_mn"], r) for r in (0.10, 0.12, 0.15)}
        if "Expected" in c["scenarios"]:
            b = t["buy_return_per_year"]
            result["expected_path_needs"] = {
                "target": b,
                "margin_y3": growth.needed_for_return(c, b, key="margin_y3", lo=0.0, hi=1.0),
                "multiple_y3": growth.needed_for_return(c, b, key="multiple_y3", lo=0.0, hi=200.0)}
    return scenarios, detail, result


def main(argv):
    if len(argv) not in (2, 3):
        sys.exit("usage: python3 -m engine <company.json> [out.csv]")
    c = json.load(open(argv[1]))
    scenarios, detail, r = run(c)

    print(f"{c['ticker']} ({c['type']}) at {c['price']} on {c.get('price_date', 'DATE MISSING')}, horizon {HORIZON} years\n")
    # Dividends paid over the 3 years are part of each scenario's return; print them when any are paid
    # so report figures like "$17.07 + $0.65 div" trace to the engine (added 2026-11-25).
    divs = any(v.get("divs", 0) for v in scenarios.values())
    print(f"{'Scenario':24s} {'Chance':>7s} {'Price yr 3':>11s}" + (f" {'Dividends':>10s}" if divs else "")
          + f" {'Return / yr':>12s}")
    for k, s in sorted(scenarios.items(), key=lambda kv: kv[1]["price"]):
        print(f"{k:24s} {s['prob']:7.0%} {s['price']:11.2f}" + (f" {s.get('divs', 0):10.2f}" if divs else "")
              + f" {r['per_scenario_return_per_year'][k]:12.1%}")
    print(f"\nExpected return per year:   {r['expected_return_per_year']:.1%}")
    print(f"Compounded (loss-weighted): {r['compounded_return_per_year']:.1%}")
    print(f"Chance of losing money:     {r['chance_of_loss']:.0%}")
    print(f"Worst case:                 {r['worst_scenario']} ({r['worst_total_return']:+.0%} total)")
    print(f"Buy below:                  {r['buy_below']:.2f}")
    print(f"Trim above:                 {r['trim_above']:.2f}")
    if "growth_price_assumes_10y" in r:
        print("FCF growth the price assumes for 10 years: " +
              ", ".join(f"{g:.1%} at {k:.0%}" for k, g in r["growth_price_assumes_10y"].items()))
    if "expected_path_needs" in r:
        n, e = r["expected_path_needs"], c["scenarios"]["Expected"]
        fmt = lambda v, f: "not reachable" if v is None else f(v)
        print(f"For the Expected path alone to return {n['target']:.0%}/yr it needs: "
              f"year-3 margin {fmt(n['margin_y3'], lambda v: f'{v:.1%}')} (now {e['margin_y3']:.1%}, at {e['multiple_y3']}x), "
              f"or year-3 multiple {fmt(n['multiple_y3'], lambda v: f'{v:.1f}x')} (now {e['multiple_y3']}x, at {e['margin_y3']:.1%} margin)")
    if r["warnings"]:
        print("\nWarnings:")
        for w in r["warnings"]:
            print(f"  - {w}")
    m = r["multiples_20pct_lower"]
    print(f"\nWith year-3 multiples 20% lower: expected {m['expected_return_per_year']:.1%}/yr, "
          f"compounded {m['compounded_return_per_year']:.1%}/yr, buy below {m['buy_below']:.2f}, "
          f"worst case {m['worst_total_return']:+.0%}, rating {m['rating']}")
    d = r["decision"]
    print(f"\nDecision: {d['rating']}")
    for name, ok, why in d["gates"]:
        print(f"  [{'pass' if ok else 'FAIL'}] {name}: {why}")
    print(f"  Buy window: {d['buy_window']['why']}")
    kind = "single-event" if d["single_event"] else "normal"
    if d.get("small_cap"):
        kind += ", small-cap tier"
    print(f"  Size limit {d['max_size']:.0%} ({kind}); "
          f"worst case at that size costs the portfolio {d['portfolio_loss_at_worst']:.1%}")
    if c["type"] == "real_asset":
        print(f"\nAFFO per share now {c['affo_per_share0']:.2f}; P/AFFO now {detail[0]['price_to_affo_start']:.1f}x; "
              f"net debt / EBITDA {c.get('net_debt_to_ebitda', 'MISSING')}"
              + (f"; price / NAV {c['price'] / c['nav_per_share']:.2f}" if c.get("nav_per_share") else ""))
    if c["type"] == "biotech":
        print(f"\nCatalyst success chance: {detail['catalyst_success_chance']:.0%}; "
              f"cash runway now: {detail['runway_quarters_now']:.1f} quarters; "
              f"cash at year 3: {detail['cash_at_horizon_mn']:.0f}M")
        if detail["needs_cash_before_horizon"]:
            print("WARNING: runs out of cash before year 3 unless it raises money (dilution).")

    if len(argv) == 3:
        # Growth and financial models give year-by-year rows; biotech gives one row per outcome.
        rows = detail if isinstance(detail, list) else [
            {"scenario": k, "chance": round(s["prob"], 4), "price_year_3": round(s["price"], 2)}
            for k, s in scenarios.items()]
        with open(argv[2], "w", newline="") as fh:
            w = csv.DictWriter(fh, fieldnames=list(rows[0]))
            w.writeheader()
            w.writerows(rows)
        print(f"\nWrote {argv[2]}")


if __name__ == "__main__":
    main(sys.argv)
