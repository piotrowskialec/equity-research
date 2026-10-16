"""Veeva Systems (VEEV): owner-FCF reverse DCF, 4-scenario 30-year YoY price path,
probability-weighted fair value and Kelly sizing.

Run: python3 models/veev_model.py memos/veev-30y-projection.csv
Inputs: SEC XBRL via MetricDuck (10-K FY2026 filed 2026-03-20; 10-Qs filed 2026-06-05 and
2026-08-27), Q2 FY27 release (2026-08-26). Labelled (est.) where not from a filing.
Fiscal year ends Jan 31; year 1 of the projection = FY2028 (ends Jan 2028), year 0 = FY2027 guide.
"""
import csv, math, sys
from math import log

# ---------- Inputs ($bn unless noted) ----------
P0 = 297.35                    # close 2026-10-14 (MetricDuck market-data feed)
SH = 0.165057                  # bn diluted weighted shares, Q2 FY27 (release); basic period-end 0.16183
CASH = 7.243                   # cash 1.812 + ST investments 5.431 at 2026-07-31 (10-Q)
DEBT = 0.0                     # no borrowings found (MetricDuck) -- verify leases in 10-Q
MCAP = P0 * SH
EV = MCAP - CASH + DEBT

q_ocf = [0.192787, 0.106847, 1.127116, 0.238709]   # Q3 FY26 .. Q2 FY27 (10-Q/10-K)
q_sbc = [0.120268, 0.118259, 0.119259, 0.136803]
OCF = sum(q_ocf); SBC = sum(q_sbc)
CAPEX = 0.015                  # (est.) capex not XBRL-tagged; ~$3-10M/yr historically (FY17-FY20)
INT_INC_AT = 0.267 * (1 - 0.21)  # (est.) FY26 "interest" line $267M treated as interest income
                                 # on the cash pile, after 21% tax; removed because cash is added separately
REV_TTM = 3.4599               # TTM revenue to 2026-07-31 (MetricDuck)
REV0 = 3.6845                  # FY27 guide midpoint ($3.682-3.687bn)
OWNER = OCF - CAPEX - SBC - INT_INC_AT
M0 = OWNER / REV_TTM           # owner-FCF margin today
FCF0 = REV0 * M0               # FY27 owner FCF run-rate (est.)

print(f"Price ${P0}  MCAP {MCAP:.2f}  cash {CASH:.2f}  EV {EV:.2f}")
print(f"TTM OCF {OCF:.3f}  SBC {SBC:.3f} ({SBC/REV_TTM:.1%} of rev)  capex(est) {CAPEX}  after-tax interest(est) {INT_INC_AT:.3f}")
print(f"Reported-style FCF {OCF-CAPEX:.3f} (EV/FCF {EV/(OCF-CAPEX):.1f}x)  Owner op-FCF {OWNER:.3f} margin {M0:.1%}")
print(f"EV / owner FCF: TTM {EV/OWNER:.1f}x, FY27 {EV/FCF0:.1f}x  -> owner FCF yield {FCF0/EV:.2%}")

# ---------- Reverse DCF (10-yr explicit, 3% terminal) ----------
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
print("\nReverse DCF: implied 10-yr owner-FCF CAGR (terminal 3%)")
for r in (0.08, 0.09, 0.10, 0.11):
    print(f"  r={r:.0%}: {solve(FCF0, r):.1%}")

# ---------- Scenarios ----------
# g: (yr1, yr10, yr30) revenue growth, linearly interpolated; m10/m30 owner-FCF margin;
# x10/x30 EV/owner-FCF exit multiple (compresses from today's); sh: annual share change.
X0 = EV / FCF0
SC = {
 "Severe bear": dict(p=0.10, g=(0.08, 0.02, 0.01), m10=0.20, m30=0.20, x10=14, x30=11, sh=0.005),
 "Bear":        dict(p=0.20, g=(0.11, 0.05, 0.03), m10=0.28, m30=0.28, x10=20, x30=14, sh=-0.005),
 "Base":        dict(p=0.50, g=(0.14, 0.09, 0.04), m10=0.34, m30=0.35, x10=26, x30=18, sh=-0.010),
 "Bull":        dict(p=0.20, g=(0.17, 0.12, 0.05), m10=0.38, m30=0.40, x10=31, x30=20, sh=-0.015),
}
def interp(a, b, t, t0, t1):
    return a + (b - a) * (t - t0) / (t1 - t0)

rows, res, paths = [], {}, {}
for k, s in SC.items():
    rev, px = REV0, []
    for t in range(1, 31):
        g = interp(s["g"][0], s["g"][1], t, 1, 10) if t <= 10 else interp(s["g"][1], s["g"][2], t, 10, 30)
        rev *= 1 + g
        m = interp(M0, s["m10"], t, 0, 10) if t <= 10 else interp(s["m10"], s["m30"], t, 10, 30)
        x = interp(X0, s["x10"], t, 0, 10) if t <= 10 else interp(s["x10"], s["x30"], t, 10, 30)
        fcf = rev * m
        sh = SH * (1 + s["sh"]) ** t
        price = (fcf * x + CASH) / sh   # cash held flat: later FCF assumed spent on buybacks (in sh)
        px.append(price)
        rows.append((k, t, 2027 + t, round(g, 4), round(rev, 3), round(m, 4), round(fcf, 3),
                     round(x, 2), round(sh * 1000, 1), round(price, 2)))
    paths[k] = px
    res[k] = dict(p=s["p"], p10=px[9], p30=px[29], rev10=None)
    res[k]["irr10"] = (px[9] / P0) ** 0.1 - 1
    res[k]["irr30"] = (px[29] / P0) ** (1 / 30) - 1
    res[k]["min"] = min(px[:10]); res[k]["min_yr"] = px[:10].index(res[k]["min"]) + 1

print(f"\nStart EV/owner-FCF {X0:.1f}x (5-yr median EV/reported FCF 44.2x, p25 38.7x per MetricDuck)")
print(f"{'Scenario':12s} {'p':>4s} {'P10':>8s} {'IRR10':>7s} {'P30':>9s} {'IRR30':>7s}  worst 10y price")
for k, v in res.items():
    print(f"{k:12s} {v['p']:4.0%} ${v['p10']:7.0f} {v['irr10']:7.1%} ${v['p30']:8.0f} {v['irr30']:7.1%}  ${v['min']:.0f} (yr {v['min_yr']})")

E10 = sum(v["p"] * v["p10"] for v in res.values())
E30 = sum(v["p"] * v["p30"] for v in res.values())
G10 = math.exp(sum(v["p"] * log(v["p10"] / P0) for v in res.values()))
G30 = math.exp(sum(v["p"] * log(v["p30"] / P0) for v in res.values()))
print(f"\nProb-weighted 10-yr price ${E10:.0f} (arith {(E10/P0)**0.1-1:.1%}/yr; geometric {G10**0.1-1:.1%}/yr)")
print(f"Prob-weighted 30-yr price ${E30:.0f} (arith {(E30/P0)**(1/30)-1:.1%}/yr; geometric {G30**(1/30)-1:.1%}/yr)")
for r in (0.09, 0.10):
    print(f"Fair value today at {r:.0%} hurdle (prob-weighted 10-yr price discounted): ${E10/(1+r)**10:.0f}")
for k, v in res.items():
    print(f"  entry for 10%/yr in {k}: ${v['p10']/1.1**10:.0f}")

# ---------- Kelly vs 4% risk-free over 10 years ----------
RF = 1.04 ** 10
def growth(f):
    return sum(v["p"] * log(1 + f * (v["p10"] / P0 - RF) / RF) for v in res.values())
fstar = max(range(0, 1001), key=lambda i: growth(i / 1000)) / 1000
print(f"\nKelly fraction (10-yr, vs 4% rf): {fstar:.1%}; quarter-Kelly {fstar/4:.1%}")

# Probability-weighted price path, every year (YoY)
print("\nYear  FY    Sev.bear   Bear    Base    Bull   Prob-wtd")
for t in range(30):
    pw = sum(SC[k]["p"] * paths[k][t] for k in SC)
    if t in (0, 1, 2, 4, 9, 14, 19, 24, 29):
        print(f"{t+1:4d}  {2028+t}  " + "  ".join(f"{paths[k][t]:7.0f}" for k in SC) + f"  {pw:7.0f}")

if len(sys.argv) > 1:
    with open(sys.argv[1], "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["scenario", "year", "fiscal_year_end_jan", "revenue_growth", "revenue_bn",
                    "owner_fcf_margin", "owner_fcf_bn", "ev_owner_fcf_multiple", "shares_mn", "price_usd"])
        w.writerows(rows)
        for t in range(30):
            pw = sum(SC[k]["p"] * paths[k][t] for k in SC)
            w.writerow(["Probability-weighted", t + 1, 2028 + t, "", "", "", "", "", "", round(pw, 2)])
