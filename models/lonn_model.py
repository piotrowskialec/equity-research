"""Lonza Group (LONN.SW, CHF): unlevered owner-FCF reverse DCF, 4-scenario 30-year YoY price path
(multiple compression), total return incl. dividends, fair value, Kelly sizing, and the
H1-2026 vs H1-2025 sales / CORE EBITDA variance bridge.

Run: python3 models/lonn_model.py memos/lonn-30y-projection.csv
Inputs: Lonza releases/reports via search extracts (research_notes/Lonza 30 year projection/);
primary PDFs could not be opened -> every input should be re-checked. (est.) = analyst estimate.
Calendar fiscal year; year 0 = FY2026E (CDMO only, CHI treated as sold), year 1 = FY2027.
All figures CHF bn unless noted.
"""
import csv, math, sys
from math import log

# ---------- Market inputs ----------
P0 = 585.40                  # SIX close 2026-10-14 (ad-hoc-news; 580.6 Investing.com; 585.00 alt.)
SH0 = 0.06987                # bn shares (CHF 40.9bn mkt cap / 585.4; wtd avg ~69.7m) (est.)
MCAP = P0 * SH0

# ---------- Balance sheet bridge to pro-forma (CHI sale closes, CHF 500m buyback) ----------
ND_2025 = 3.258              # group net debt end-2025 (FY2025 release)
H1_FCF = 0.426               # H1-2026 CDMO FCF
DIV_PAID = 5.00 * SH0        # CHF 5.00 dividend paid ~May 2026
ND_JUN26 = ND_2025 - H1_FCF + DIV_PAID                 # (est.) June-2026 net debt not found
CHI_CASH = 1.70              # upfront for 60% of CHI (Lone Star; closing expected end-2026)
CHI_STAKE = 0.50             # (est.) value of retained 40% stake, conservative
BUYBACK = 0.50               # expedited buyback after close
ND_PF = ND_JUN26 - CHI_CASH + BUYBACK
SH = SH0 - BUYBACK / P0
EV = (MCAP - BUYBACK) + ND_PF - CHI_STAKE              # = MCAP + ND_JUN26 - CHI_CASH - CHI_STAKE

# ---------- FY2026E owner FCF (CDMO), built bottom-up ----------
SALES25 = 6.50               # FY2025 CDMO sales (~6.5bn)
REV0 = SALES25 * 1.115 * (1 - 0.025)   # guide +11-12% CER, ~2-3% FX headwind -> ~7.07
EBITDA_M = 0.335             # guide 33-34% CORE EBITDA margin
CAPEX_PCT = 0.17             # "middle of mid-to-high-teens" range
DA_PCT = 0.085               # (est.) D&A % sales
TAX = 0.175                  # 17-19% guided ETR
WC_PCT = 0.015               # (est.) working capital build % sales
SBC = 0.05                   # (est.) share-based payments not found
EBITDA0 = REV0 * EBITDA_M
FCF0 = EBITDA0 - REV0 * CAPEX_PCT - (EBITDA0 - REV0 * DA_PCT) * TAX - REV0 * WC_PCT - SBC
M0 = FCF0 / REV0
DIV_PAYOUT = DIV_PAID / FCF0           # dividend as share of owner FCF (held constant)

print(f"Price CHF {P0}  shares {SH0*1000:.2f}m  MCAP {MCAP:.2f}")
print(f"Net debt end-25 {ND_2025}  -> Jun-26 (est.) {ND_JUN26:.2f}  -> pro-forma after CHI + buyback {ND_PF:.2f}; shares {SH*1000:.2f}m")
print(f"Core EV {EV:.2f}")
print(f"FY26E CDMO: sales {REV0:.2f}, CORE EBITDA {EBITDA0:.2f}, capex {REV0*CAPEX_PCT:.2f}, owner FCF {FCF0:.2f} ({M0:.1%} of sales; {FCF0/EBITDA0:.0%} of EBITDA)")
print(f"EV/CORE EBITDA {EV/EBITDA0:.1f}x  EV/owner FCF {EV/FCF0:.1f}x -> yield {FCF0/EV:.2%}; dividend yield {5/P0:.2%}; payout of owner FCF {DIV_PAYOUT:.0%}")
print(f"Cross-check: FY2025 CDMO FCF 0.545 ({0.545/6.5:.1%} of sales); H1-26 FCF 0.426 (seasonally strong)")

# ---------- Variance bridge H1-2026 vs H1-2025 (CDMO restated) ----------
s25, s26, cer = 3.034, 3.374, 0.160
e25, e26 = 0.922, 1.175
fx = s26 - s25 * (1 + cer)
fxf = s26 / (s25 * (1 + cer))
div = {"Integrated Biologics": (1.870, 0.100), "Advanced Synthesis": (0.834, 0.277)}
div["Specialized Modalities (residual)"] = (s26 - 1.870 - 0.834, 0.226)
print(f"\nH1 sales bridge: {s25:.3f} -> {s26:.3f} (+{s26-s25:.3f}, {s26/s25-1:+.1%})")
tot = 0
for k, (cur, g) in div.items():
    prior = cur / fxf / (1 + g); c = cur / fxf - prior; tot += c
    print(f"  {k:34s} CER contribution {c:+.3f} (prior est. {prior:.3f}, {g:+.1%} CER)")
print(f"  {'Rounding / other':34s} {s25*cer - tot:+.3f}\n  {'FX translation':34s} {fx:+.3f}")
m25, m26 = e25 / s25, e26 / s26
print(f"H1 CORE EBITDA bridge: {e25:.3f} -> {e26:.3f} (+{e26-e25:.3f}); margin {m25:.1%} -> {m26:.1%} ({(m26-m25)*1e4:+.0f}bp)")
print(f"  volume at prior margin {(s26-s25)*m25:+.3f}; margin expansion on current sales {(m26-m25)*s26:+.3f}")

# ---------- Reverse DCF ----------
def pv(g, base, r, tg=0.025, n=10):
    v, f = 0.0, base
    for t in range(1, n + 1):
        f *= 1 + g; v += f / (1 + r) ** t
    return v + f * (1 + tg) / (r - tg) / (1 + r) ** n
def solve(base, r):
    lo, hi = -0.5, 1.5
    for _ in range(200):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if pv(m, base, r) < EV else (lo, m)
    return m
print("\nReverse DCF: implied 10-yr owner-FCF CAGR (terminal 2.5%, CHF)")
for r in (0.07, 0.08, 0.09, 0.10):
    print(f"  r={r:.0%}: {solve(FCF0, r):.1%}")

# ---------- Scenarios ----------
X0 = EV / FCF0
SC = {
 "Severe bear": dict(p=0.10, g=(0.06, 0.02, 0.015), m10=0.10, m30=0.11, x10=15, x30=12, sh=0.000),
 "Bear":        dict(p=0.20, g=(0.08, 0.04, 0.025), m10=0.14, m30=0.15, x10=20, x30=15, sh=0.000),
 "Base":        dict(p=0.50, g=(0.11, 0.07, 0.035), m10=0.19, m30=0.20, x10=25, x30=18, sh=-0.005),
 "Bull":        dict(p=0.20, g=(0.13, 0.09, 0.04),  m10=0.23, m30=0.24, x10=29, x30=20, sh=-0.010),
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
        price = (fcf * x - ND_PF + CHI_STAKE) / sh
        d = fcf * DIV_PAYOUT / sh
        px.append(price); dps.append(d)
        rows.append((k, t, 2026 + t, round(g, 4), round(rev, 2), round(m, 4), round(fcf, 3),
                     round(x, 2), round(sh * 1000, 2), round(d, 2), round(price, 2)))
    paths[k] = px
    res[k] = dict(p=s["p"], p10=px[9], p30=px[29], irr10=(px[9] / P0) ** 0.1 - 1,
                  irr30=(px[29] / P0) ** (1 / 30) - 1,
                  tr10=irr([-P0] + dps[:9] + [dps[9] + px[9]]),
                  tr30=irr([-P0] + dps[:29] + [dps[29] + px[29]]),
                  w10=(px[9] + sum(dps[:10])) / P0, rev10=None)

print(f"\nStart EV/owner-FCF {X0:.1f}x (owner FCF depressed by growth capex ~17% of sales)")
print(f"{'Scenario':12s} {'p':>4s} {'P10':>7s} {'px10':>6s} {'TR10':>6s} {'P30':>8s} {'px30':>6s} {'TR30':>6s}")
for k, v in res.items():
    print(f"{k:12s} {v['p']:4.0%} {v['p10']:7.0f} {v['irr10']:6.1%} {v['tr10']:6.1%} {v['p30']:8.0f} {v['irr30']:6.1%} {v['tr30']:6.1%}")
E10 = sum(v["p"] * v["p10"] for v in res.values()); E30 = sum(v["p"] * v["p30"] for v in res.values())
G10 = math.exp(sum(v["p"] * log(v["p10"] / P0) for v in res.values()))
ETR10 = sum(v["p"] * v["tr10"] for v in res.values()); ETR30 = sum(v["p"] * v["tr30"] for v in res.values())
print(f"\nProb-weighted 10-yr price CHF {E10:.0f} (price arith {(E10/P0)**0.1-1:.1%}, geometric {G10**0.1-1:.1%}); total return incl. dividends {ETR10:.1%}/yr")
print(f"Prob-weighted 30-yr price CHF {E30:.0f} (price {(E30/P0)**(1/30)-1:.1%}/yr); total return incl. dividends {ETR30:.1%}/yr")
EW10 = sum(v["p"] * v["w10"] for v in res.values()) * P0
for r in (0.08, 0.09, 0.10):
    print(f"Fair value at {r:.0%} hurdle: CHF {EW10/(1+r)**10:.0f}")
RF = 1.006 ** 10   # Swiss 10-yr ~0.6%
fstar = max(range(0, 1001), key=lambda i: sum(v["p"] * log(1 + i/1000 * (v["w10"] - RF) / RF) for v in res.values())) / 1000
print(f"Kelly (10-yr vs CHF risk-free 0.6%): {fstar:.1%}")

# base-case sensitivity to exit multiple and to starting price
b = [r for r in rows if r[0] == "Base"]; f10, sh10 = b[9][6], b[9][8] / 1000
bd = sum(r[9] for r in b[:10])
for X in (20, 25, 30, 35, 40):
    p = (f10 * X - ND_PF + CHI_STAKE) / sh10
    print(f"  base exit {X}x: P10 CHF {p:.0f}, price CAGR {(p/P0)**.1-1:.1%}, incl. divs ~{((p+bd)/P0)**.1-1:.1%}")
print(f"  at CHF 600 entry, base 10-yr incl. divs ~{((res['Base']['p10']+bd)/600)**.1-1:.1%}")

print("\nYear  FY    Sev.bear   Bear    Base    Bull   Prob-wtd")
for t in range(30):
    pw = sum(SC[k]["p"] * paths[k][t] for k in SC)
    if t in (0, 1, 2, 4, 9, 14, 19, 24, 29):
        print(f"{t+1:4d}  {2027+t}  " + "  ".join(f"{paths[k][t]:7.0f}" for k in SC) + f"  {pw:7.0f}")
for k in SC:
    r10 = [r for r in rows if r[0] == k][9][4]; r30 = [r for r in rows if r[0] == k][29][4]
    print(f"{k}: revenue FY2036 {r10:.1f}bn, FY2056 {r30:.1f}bn")

if len(sys.argv) > 1:
    with open(sys.argv[1], "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["scenario", "year", "fiscal_year", "revenue_growth", "revenue_chf_bn", "owner_fcf_margin",
                    "owner_fcf_chf_bn", "ev_owner_fcf_multiple", "shares_mn", "dividend_per_share_chf", "price_chf"])
        w.writerows(rows)
        for t in range(30):
            pw = sum(SC[k]["p"] * paths[k][t] for k in SC)
            w.writerow(["Probability-weighted", t + 1, 2027 + t, "", "", "", "", "", "", "", round(pw, 2)])
