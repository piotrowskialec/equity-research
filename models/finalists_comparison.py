"""Uniform 10-year expected-return comparison of the 2026-10-12 finalists.

Method (same for every company):
  - Start from true FCF = free cash flow - stock comp, with one-offs removed.
  - Grow it on a path that fades linearly from g1 (year 1) to g10 (year 10).
  - Value year 10 at a common exit multiple per scenario: bear 12x, base 16.7x (1/(9%-3%)), bull 22x.
  - Buybacks show up as a yearly share-count change; a company that keeps its cash adds it to net cash.
  - Fair value = 10-year DCF of the base path + 3% Gordon terminal, minus net debt.

Usage: python3 models/finalists_comparison.py [output.csv]
Inputs are as of the 2026-10-09 close (SEC filings via MetricDuck).
"""
import csv, math, sys

X = {'Bear': 12.0, 'Base': 1 / (0.09 - 0.03), 'Bull': 22.0}
W = {'Bear': .25, 'Base': .5, 'Bull': .25}
# ticker: price, shares (B), net debt (B, positive = debt), true FCF (B), keeps cash?, scenarios {name: (g1, g10, share change/yr)}
C = {
    'INTU': (302.75, 0.26838, 0.47, 5.32, False, {'Bear': (0.01, 0.01, -0.015), 'Base': (0.10, 0.06, -0.03), 'Bull': (0.13, 0.08, -0.035)}),
    'DUOL': (149.92, 0.04672, -1.18, 0.23, True, {'Bear': (-0.03, 0.00, 0.02), 'Base': (0.15, 0.07, 0.01), 'Bull': (0.22, 0.10, 0.005)}),
    'ADSK': (235.35, 0.209, 2.35, 1.99, False, {'Bear': (0.04, 0.02, -0.005), 'Base': (0.13, 0.06, -0.015), 'Bull': (0.16, 0.08, -0.02)}),
    'PCTY': (153.96, 0.05327, -0.19, 0.358, False, {'Bear': (0.02, 0.02, -0.01), 'Base': (0.08, 0.05, -0.025), 'Bull': (0.11, 0.07, -0.03)}),
    'NFLX': (70.30, 4.164, 5.18, 9.30, False, {'Bear': (0.02, 0.01, -0.01), 'Base': (0.13, 0.06, -0.03), 'Bull': (0.16, 0.08, -0.035)}),
}


def path_value(F0, g1, g10, r=None):
    f, v, cum = F0, 0.0, 0.0
    for y in range(1, 11):
        f *= 1 + g1 + (g10 - g1) * (y - 1) / 9
        cum += f
        if r:
            v += f / (1 + r) ** y
    return f, cum, v


def implied_growth(EV, F, r=0.10, tg=0.03):
    def pv(g):
        v, f = 0.0, F
        for t in range(1, 11):
            f *= 1 + g
            v += f / (1 + r) ** t
        return v + f * (1 + tg) / (r - tg) / (1 + r) ** 10
    lo, hi = -0.5, 1.0
    for _ in range(200):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if pv(m) < EV else (lo, m)
    return m


rows = []
for t, (P, SH, ND, F0, keeps_cash, S) in C.items():
    px, irr = {}, {}
    for s, (g1, g10, sc) in S.items():
        f10, cum, _ = path_value(F0, g1, g10)
        nd = ND - (cum if keeps_cash else 0)
        px[s] = (f10 * X[s] - nd) / (SH * (1 + sc) ** 10)
        irr[s] = (px[s] / P) ** 0.1 - 1
    geo = math.exp(sum(W[s] * math.log(px[s] / P) for s in px)) ** 0.1 - 1
    g1, g10, _ = S['Base']
    fv = {}
    for r in (0.10, 0.09):
        f10, _, v = path_value(F0, g1, g10, r)
        fv[r] = (v + f10 * 1.03 / (r - 0.03) / (1 + r) ** 10 - ND) / SH
    EV = P * SH + ND
    rows.append([t, P, round(fv[0.10]), round(fv[0.09]), round(irr['Base'] * 100, 1), round(irr['Bull'] * 100, 1),
                 round(irr['Bear'] * 100, 1), round(geo * 100, 1), round((px['Bear'] / P - 1) * 100),
                 round(F0 / EV * 100, 2), round(implied_growth(EV, F0) * 100, 1)])

rows.sort(key=lambda r: -r[7])
hdr = ['ticker', 'price', 'fair_value_10pct', 'fair_value_9pct', 'base_irr_pct', 'bull_irr_pct', 'bear_irr_pct',
       'prob_weighted_geo_irr_pct', 'bear_10y_loss_pct', 'true_fcf_yield_pct', 'implied_fcf_growth_10pct']
out = sys.argv[1] if len(sys.argv) > 1 else None
w = csv.writer(open(out, 'w', newline='') if out else sys.stdout)
w.writerow(hdr)
w.writerows(rows)
