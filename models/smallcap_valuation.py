#!/usr/bin/env python3
"""Residual-income valuation of the small-cap screen finalists (2026-10-13).

Method (identical for every name, so no single company gets bespoke assumptions):
  value = BVPS + sum_{t=1..10} (ROE_t - r) * BV_{t-1} / (1+r)^t
  ROE fades linearly from the scenario starting ROE to r over 10 years; there is
  no excess return after year 10 (no terminal value). BV grows by ROE_t * (1 - payout).

Scenario starting ROE, all taken from SEC-filed history (MetricDuck):
  bear = 0.75 * min(5-yr minimum FY ROE, TTM ROE)
  base = min(TTM ROE, 5-yr median FY ROE)
  bull = max(TTM ROE, 5-yr median FY ROE)
Weights are 25 / 50 / 25. Cost of equity is 10%, with 9% and 11% shown as sensitivities.

Two variants bracket fair value:
  strict     - ROE fades fully to r by year 10, no terminal value (floor).
  persistent - ROE fades halfway to r by year 10, then that excess return is held
               with 3% growth in a terminal value (moat case).
"""
from statistics import median

# price = 2026-10-12 close. bvps = parent equity at 2026-06-30 / period-end shares.
# fy_roe = FY2021..FY2025. payout = (dividends + buybacks) / net income, capped at 1.
CO = {
    "GRBK": dict(price=61.83, bvps=1975.496 / 43.0109, ttm=0.1568,
                 fy_roe=[0.2511, 0.3015, 0.2409, 0.2608, 0.1798], payout=0.38),
    "SKWD": dict(price=59.88, bvps=1267.537 / 44.3965, ttm=0.1756,
                 fy_roe=[0.1051, 0.0929, 0.1588, 0.1633, 0.1885], payout=0.00),
    "ITIC": dict(price=289.21, bvps=286.57 / 1.89, ttm=0.1476,
                 fy_roe=[0.3121, 0.1017, 0.0881, 0.1235, 0.1353], payout=0.76),
    "AMSF": dict(price=24.96, bvps=249.99 / 18.54, ttm=0.1823,
                 fy_roe=[0.1569, 0.1551, 0.2037, 0.2017, 0.1853], payout=1.00),
    "TILE": dict(price=35.20, bvps=678.37 / 57.80, ttm=0.2308,
                 fy_roe=[0.1601, 0.0540, 0.1131, 0.1900, 0.2055], payout=0.33),
}
WEIGHTS = {"bear": 0.25, "base": 0.50, "bull": 0.25}
YEARS = 10


def ri_value(bvps, roe0, r, payout):
    bv, value = bvps, bvps
    for t in range(1, YEARS + 1):
        roe = roe0 + (r - roe0) * t / YEARS
        value += (roe - r) * bv / (1 + r) ** t
        bv *= 1 + roe * (1 - payout)
    return value


def ri_persistent(bvps, roe0, r, payout, g=0.03):
    end = roe0 + (r - roe0) * 0.5
    bv, value = bvps, bvps
    for t in range(1, YEARS + 1):
        roe = roe0 + (end - roe0) * t / YEARS
        value += (roe - r) * bv / (1 + r) ** t
        bv *= 1 + roe * (1 - payout)
    return value + (end - r) * bv / (r - g) / (1 + r) ** YEARS


def scenarios(c):
    med = median(c["fy_roe"])
    return {
        "bear": 0.75 * min(min(c["fy_roe"]), c["ttm"]),
        "base": min(c["ttm"], med),
        "bull": max(c["ttm"], med),
    }


def implied_roe(c, r):
    lo, hi = -0.5, 1.5
    for _ in range(100):
        mid = (lo + hi) / 2
        if ri_value(c["bvps"], mid, r, c["payout"]) < c["price"]:
            lo = mid
        else:
            hi = mid
    return mid


def main():
    hdr = f"{'Ticker':6} {'Price':>8} {'BVPS':>8} {'Bear':>8} {'Base':>8} {'Bull':>8} {'Wtd FV':>8} {'Upside':>7} {'@9%':>7} {'@11%':>7} {'ImplROE':>8}"
    print(hdr)
    rows = []
    for t, c in CO.items():
        sc = scenarios(c)
        vals = {k: ri_value(c["bvps"], v, 0.10, c["payout"]) for k, v in sc.items()}
        fv = sum(WEIGHTS[k] * vals[k] for k in vals)
        sens = {}
        for r in (0.09, 0.11):
            sens[r] = sum(WEIGHTS[k] * ri_value(c["bvps"], sc[k], r, c["payout"]) for k in sc)
        rows.append((fv / c["price"] - 1, t))
        print(f"{t:6} {c['price']:8.2f} {c['bvps']:8.2f} {vals['bear']:8.2f} {vals['base']:8.2f} "
              f"{vals['bull']:8.2f} {fv:8.2f} {fv / c['price'] - 1:7.1%} "
              f"{sens[0.09] / c['price'] - 1:7.1%} {sens[0.11] / c['price'] - 1:7.1%} {implied_roe(c, 0.10):8.1%}")
        print(f"{'':6} ROE start: bear {sc['bear']:.1%} / base {sc['base']:.1%} / bull {sc['bull']:.1%}")
    print("\nRanked by probability-weighted upside (strict):", ", ".join(f"{t} {u:+.1%}" for u, t in sorted(rows, reverse=True)))

    print("\nPersistent variant (r = 10%)")
    print(f"{'Ticker':6} {'Bear':>8} {'Base':>8} {'Bull':>8} {'Wtd FV':>8} {'Upside':>7}")
    prow = []
    for t, c in CO.items():
        sc = scenarios(c)
        vals = {k: ri_persistent(c["bvps"], v, 0.10, c["payout"]) for k, v in sc.items()}
        fv = sum(WEIGHTS[k] * vals[k] for k in vals)
        prow.append((fv / c["price"] - 1, t))
        print(f"{t:6} {vals['bear']:8.2f} {vals['base']:8.2f} {vals['bull']:8.2f} {fv:8.2f} {fv / c['price'] - 1:7.1%}")
    print("\nRanked by probability-weighted upside (persistent):", ", ".join(f"{t} {u:+.1%}" for u, t in sorted(prow, reverse=True)))


if __name__ == "__main__":
    main()
