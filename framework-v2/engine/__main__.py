"""Run a company file: python3 -m engine <company.json> [out.csv]

The file's "type" picks the model: "growth", "financial" or "biotech".
"""
import csv
import json
import sys

from . import biotech, financials, growth
from .common import HORIZON, summarize

MODELS = {"growth": growth, "financial": financials, "biotech": biotech}


def run(c):
    model = MODELS[c["type"]]
    scenarios, detail = model.project(c)
    result = summarize(c["price"], scenarios, buy_return=c.get("buy_return", 0.15),
                       trim_return=c.get("trim_return", 0.05))
    if c["type"] == "growth":
        ev = c["price"] * c["shares_mn"] + c.get("net_debt_mn", 0.0)
        if c["fcf0_mn"] > 0:
            result["growth_price_assumes_10y"] = {
                r: growth.implied_growth(ev, c["fcf0_mn"], r) for r in (0.10, 0.12, 0.15)}
    return scenarios, detail, result


def main(argv):
    if len(argv) not in (2, 3):
        sys.exit("usage: python3 -m engine <company.json> [out.csv]")
    c = json.load(open(argv[1]))
    scenarios, detail, r = run(c)

    print(f"{c['ticker']} ({c['type']}) at {c['price']} on {c.get('price_date', 'DATE MISSING')}, horizon {HORIZON} years\n")
    print(f"{'Scenario':24s} {'Chance':>7s} {'Price yr 3':>11s} {'Return / yr':>12s}")
    for k, s in sorted(scenarios.items(), key=lambda kv: kv[1]["price"]):
        print(f"{k:24s} {s['prob']:7.0%} {s['price']:11.2f} {r['per_scenario_return_per_year'][k]:12.1%}")
    print(f"\nExpected return per year:   {r['expected_return_per_year']:.1%}")
    print(f"Compounded (loss-weighted): {r['compounded_return_per_year']:.1%}")
    print(f"Chance of losing money:     {r['chance_of_loss']:.0%}")
    print(f"Worst case:                 {r['worst_scenario']} ({r['worst_total_return']:+.0%} total)")
    print(f"Buy below:                  {r['buy_below']:.2f}")
    print(f"Trim above:                 {r['trim_above']:.2f}")
    if "growth_price_assumes_10y" in r:
        print("FCF growth the price assumes for 10 years: " +
              ", ".join(f"{g:.1%} at {k:.0%}" for k, g in r["growth_price_assumes_10y"].items()))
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
