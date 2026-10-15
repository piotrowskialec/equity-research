"""Danaher (DHR): unlevered owner-FCF reverse DCF, 4-scenario 30-year YoY price path
(with multiple compression), total return incl. dividends, fair value and Kelly sizing.

Run: python3 models/dhr_model.py memos/dhr-30y-projection.csv
Inputs: SEC XBRL via MetricDuck (10-K FY2025 filed 2026-02-24; 10-Qs filed 2026-04-21 and
2026-07-21). Labelled (est.) where not from a filing. Calendar fiscal year; year 1 = FY2027,
year 0 = 2026 pro-forma run-rate including Masimo (closed 2026-06-10, ~$9.9B).
"""
import csv, math, sys
from math import log

# ---------- Inputs ($bn unless noted) ----------
P0 = 224.69                    # close 2026-10-14 (MetricDuck market-data feed)
SH = 0.7076                    # bn diluted shares, Q2 2026 (10-Q); basic period-end 0.7029
DEBT = 26.558                  # total debt 2026-06-26 (10-Q), after Masimo financing
CASH = 4.348
NET_DEBT = DEBT - CASH
MCAP = P0 * SH
EV = MCAP + NET_DEBT

FCF_TTM = 5.47                 # OCF 6.63 - capex 1.17, TTM to 2026-06-26 (MetricDuck)
SBC_TTM = 0.30                 # (est.) FY2025 $298M; Q4-25..Q2-26 = $214M for 3 quarters
INT_TTM = 0.29                 # (est.) FY2025 $265M; Q4-25 55 + Q1 63 + Q2 107 + Q3-25 ~65
TAX = 0.21
MASIMO_FCF = 0.28              # (est.) ~$1B cumulative OCF 2026-28 target less capex; ~2.5 wks in TTM
MASIMO_REV = 1.55              # (est.) 2025 prelim $1.523B (Masimo 8-K, Jan 2026) + growth, less TTM stub
REV_TTM = 25.11
UNLEV_OWNER = FCF_TTM - SBC_TTM + INT_TTM * (1 - TAX)   # unlevered: add back after-tax interest
FCF0 = UNLEV_OWNER + MASIMO_FCF                         # pro-forma run-rate
REV0 = REV_TTM + MASIMO_REV
M0 = FCF0 / REV0
DIV_PAYOUT = 0.964 / FCF0      # TTM dividends $964M as share of owner FCF (held constant)

print(f"Price ${P0}  MCAP {MCAP:.1f}  net debt {NET_DEBT:.2f}  EV {EV:.1f}")
print(f"TTM FCF {FCF_TTM} - SBC {SBC_TTM} + after-tax interest {INT_TTM*(1-TAX):.2f} = unlevered owner FCF {UNLEV_OWNER:.2f}")
print(f"Pro-forma incl. Masimo: owner FCF {FCF0:.2f} on revenue {REV0:.2f} (margin {M0:.1%})")
print(f"EV / owner FCF {EV/FCF0:.1f}x -> yield {FCF0/EV:.2%}; dividend yield {0.964/MCAP:.2%}; net debt/owner FCF {NET_DEBT/FCF0:.1f}x")

# ---------- Reverse DCF (10-yr explicit, 3% terminal) on EV ----------
def pv(g, base, r, tg=0.03, n=10):
    v, f = 0.0, base
    for t in range(1, n + 1):
        f *= 1 + g; v += f / (1 + r) ** t
    return v + f * (1 + tg) / (r - tg) / (1 + r) ** n
def solve(base, r):
    lo, hi = -0.5, 1.0
    for _ in range(200):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if pv(m, base, r) < EV else (lo, m)
    return m
print("\nReverse DCF: implied 10-yr unlevered owner-FCF CAGR (terminal 3%)")
for r in (0.08, 0.09, 0.10, 0.11):
    print(f"  r={r:.0%}: {solve(FCF0, r):.1%}")

# ---------- Scenarios ----------
X0 = EV / FCF0
SC = {
 "Severe bear": dict(p=0.10, g=(0.02, 0.01, 0.01), m10=0.18, m30=0.18, x10=14, x30=11, sh=0.000),
 "Bear":        dict(p=0.20, g=(0.04, 0.03, 0.025), m10=0.21, m30=0.21, x10=18, x30=14, sh=-0.010),
 "Base":        dict(p=0.50, g=(0.06, 0.05, 0.035), m10=0.24, m30=0.25, x10=23, x30=17, sh=-0.015),
 "Bull":        dict(p=0.20, g=(0.08, 0.07, 0.04), m10=0.27, m30=0.28, x10=27, x30=19, sh=-0.020),
}
def interp(a, b, t, t0, t1):
    return a + (b - a) * (t - t0) / (t1 - t0)
def irr(cfs):
    lo, hi = -0.99, 1.0
    for _ in range(200):
        m = (lo + hi) / 2
        npv = sum(c / (1 + m) ** i for i, c in enumerate(cfs))
        lo, hi = (m, hi) if npv > 0 else (lo, m)
    return m

rows, res, paths = [], {}, {}
for k, s in SC.items():
    rev, px, dps = REV0, [], []
    for t in range(1, 31):
        g = interp(s["g"][0], s["g"][1], t, 1, 10) if t <= 10 else interp(s["g"][1], s["g"][2], t, 10, 30)
        rev *= 1 + g
        m = interp(M0, s["m10"], t, 0, 10) if t <= 10 else interp(s["m10"], s["m30"], t, 10, 30)
        x = interp(X0, s["x10"], t, 0, 10) if t <= 10 else interp(s["x10"], s["x30"], t, 10, 30)
        fcf = rev * m
        sh = SH * (1 + s["sh"]) ** t
        price = (fcf * x - NET_DEBT) / sh   # net debt held flat; FCF after dividends -> buybacks (in sh)
        d = fcf * DIV_PAYOUT / sh
        px.append(price); dps.append(d)
        rows.append((k, t, 2026 + t, round(g, 4), round(rev, 2), round(m, 4), round(fcf, 3),
                     round(x, 2), round(sh * 1000, 1), round(d, 2), round(price, 2)))
    paths[k] = px
    tr10 = irr([-P0] + dps[:9] + [dps[9] + px[9]])
    tr30 = irr([-P0] + dps[:29] + [dps[29] + px[29]])
    res[k] = dict(p=s["p"], p10=px[9], p30=px[29], irr10=(px[9] / P0) ** 0.1 - 1,
                  irr30=(px[29] / P0) ** (1 / 30) - 1, tr10=tr10, tr30=tr30,
                  w10=(px[9] + sum(dps[:10])) / P0)

print(f"\nStart EV/owner-FCF {X0:.1f}x (5-yr median EV/reported FCF 29.7x, p25 26.4x per MetricDuck)")
print(f"{'Scenario':12s} {'p':>4s} {'P10':>7s} {'px10':>6s} {'TR10':>6s} {'P30':>8s} {'px30':>6s} {'TR30':>6s}")
for k, v in res.items():
    print(f"{k:12s} {v['p']:4.0%} ${v['p10']:6.0f} {v['irr10']:6.1%} {v['tr10']:6.1%} ${v['p30']:7.0f} {v['irr30']:6.1%} {v['tr30']:6.1%}")

E10 = sum(v["p"] * v["p10"] for v in res.values())
E30 = sum(v["p"] * v["p30"] for v in res.values())
G10 = math.exp(sum(v["p"] * log(v["p10"] / P0) for v in res.values()))
ETR10 = sum(v["p"] * v["tr10"] for v in res.values())
ETR30 = sum(v["p"] * v["tr30"] for v in res.values())
print(f"\nProb-weighted 10-yr price ${E10:.0f} (price-only arith {(E10/P0)**0.1-1:.1%}/yr, geometric {G10**0.1-1:.1%}/yr); "
      f"prob-weighted total return incl. dividends {ETR10:.1%}/yr")
print(f"Prob-weighted 30-yr price ${E30:.0f} (price-only {(E30/P0)**(1/30)-1:.1%}/yr); total return incl. dividends {ETR30:.1%}/yr")
EW10 = sum(v["p"] * v["w10"] for v in res.values()) * P0   # price + undiscounted 10y dividends
for r in (0.09, 0.10):
    print(f"Fair value today at {r:.0%} hurdle (prob-weighted 10-yr price + dividends, discounted): ${EW10/(1+r)**10:.0f}")

RF = 1.04 ** 10
def growth(f):
    return sum(v["p"] * log(1 + f * (v["w10"] - RF) / RF) for v in res.values())
fstar = max(range(0, 1001), key=lambda i: growth(i / 1000)) / 1000
print(f"\nKelly fraction (10-yr, vs 4% rf): {fstar:.1%}")

print("\nYear  FY    Sev.bear   Bear    Base    Bull   Prob-wtd")
for t in range(30):
    pw = sum(SC[k]["p"] * paths[k][t] for k in SC)
    if t in (0, 1, 2, 4, 9, 14, 19, 24, 29):
        print(f"{t+1:4d}  {2027+t}  " + "  ".join(f"{paths[k][t]:7.0f}" for k in SC) + f"  {pw:7.0f}")

if len(sys.argv) > 1:
    with open(sys.argv[1], "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["scenario", "year", "fiscal_year", "revenue_growth", "revenue_bn", "owner_fcf_margin",
                    "owner_fcf_bn", "ev_owner_fcf_multiple", "shares_mn", "dividend_per_share", "price_usd"])
        w.writerows(rows)
        for t in range(30):
            pw = sum(SC[k]["p"] * paths[k][t] for k in SC)
            w.writerow(["Probability-weighted", t + 1, 2027 + t, "", "", "", "", "", "", "", round(pw, 2)])
