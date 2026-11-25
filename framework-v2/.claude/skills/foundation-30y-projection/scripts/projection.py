#!/usr/bin/env python3
"""Generic foundation-memo engine: owner-FCF reverse DCF, 4-scenario 30-year YoY price path with
multiple compression, total return incl. dividends, fair value, Kelly, exit-multiple sensitivity.

Usage: python3 projection.py <config.json> <out.csv>
Standard library only. See ../references/config-schema.md for every field.
"""
import csv, json, math, sys
from math import log


def interp(a, b, t, t0, t1):
    return a + (b - a) * (t - t0) / (t1 - t0)


def irr(cfs):
    lo, hi = -0.99, 1.0
    for _ in range(200):
        m = (lo + hi) / 2
        npv = sum(c / (1 + m) ** i for i, c in enumerate(cfs))
        lo, hi = (m, hi) if npv > 0 else (lo, m)
    return m


def main(cfg_path, out_path):
    c = json.load(open(cfg_path))
    cur = c.get("currency", "USD")
    P0, SH = c["price"], c["shares_bn"]
    ND = c.get("net_debt_bn", 0.0)           # negative = net cash
    NONOP = c.get("non_operating_assets_bn", 0.0)
    FCF0, REV0 = c["owner_fcf0_bn"], c["revenue0_bn"]
    M0 = FCF0 / REV0
    MCAP = P0 * SH
    EV = MCAP + ND - NONOP
    payout = c.get("dividend_payout_of_fcf", 0.0)
    tg = c.get("terminal_growth", 0.03)
    y0 = c["first_projection_year"]
    X0 = EV / FCF0

    print(f"{c['ticker']} ({cur}) price {P0}  mcap {MCAP:.2f}bn  net debt {ND:.2f}  non-op {NONOP:.2f}  EV {EV:.2f}")
    print(f"Owner FCF0 {FCF0:.3f} on revenue {REV0:.3f} (margin {M0:.1%}); EV/owner FCF {X0:.1f}x, yield {FCF0/EV:.2%}")

    def pv(g, r, n=10):
        v, f = 0.0, FCF0
        for t in range(1, n + 1):
            f *= 1 + g; v += f / (1 + r) ** t
        return v + f * (1 + tg) / (r - tg) / (1 + r) ** n

    def solve(r):
        lo, hi = -0.5, 1.5
        for _ in range(200):
            m = (lo + hi) / 2
            lo, hi = (m, hi) if pv(m, r) < EV else (lo, m)
        return m

    print(f"\nReverse DCF (implied 10-yr owner-FCF CAGR, terminal {tg:.1%}):")
    for r in c.get("discount_rates", [0.08, 0.09, 0.10, 0.11]):
        print(f"  r={r:.0%}: {solve(r):.1%}")

    rows, res, paths = [], {}, {}
    for k, s in c["scenarios"].items():
        rev, px, dps = REV0, [], []
        g1, g10, g30 = s["growth"]
        for t in range(1, 31):
            g = interp(g1, g10, t, 1, 10) if t <= 10 else interp(g10, g30, t, 10, 30)
            rev *= 1 + g
            m = interp(M0, s["margin10"], t, 0, 10) if t <= 10 else interp(s["margin10"], s["margin30"], t, 10, 30)
            x = interp(X0, s["mult10"], t, 0, 10) if t <= 10 else interp(s["mult10"], s["mult30"], t, 10, 30)
            fcf = rev * m
            sh = SH * (1 + s["share_change"]) ** t
            price = (fcf * x - ND + NONOP) / sh
            d = fcf * payout / sh
            px.append(price); dps.append(d)
            rows.append((k, t, y0 + t - 1, round(g, 4), round(rev, 3), round(m, 4), round(fcf, 3),
                         round(x, 2), round(sh * 1000, 2), round(d, 2), round(price, 2)))
        paths[k] = px
        res[k] = dict(p=s["prob"], p10=px[9], p30=px[29], rev10=rows[-21][4], rev30=rows[-1][4],
                      tr10=irr([-P0] + dps[:9] + [dps[9] + px[9]]),
                      tr30=irr([-P0] + dps[:29] + [dps[29] + px[29]]),
                      w10=(px[9] + sum(dps[:10])) / P0, divs10=sum(dps[:10]))
    assert abs(sum(v["p"] for v in res.values()) - 1) < 1e-6, "scenario probabilities must sum to 1"

    print(f"\n{'Scenario':12s} {'p':>4s} {'Rev10':>7s} {'P10':>8s} {'TR10':>6s} {'Rev30':>7s} {'P30':>9s} {'TR30':>6s}")
    for k, v in res.items():
        print(f"{k:12s} {v['p']:4.0%} {v['rev10']:7.1f} {v['p10']:8.0f} {v['tr10']:6.1%} {v['rev30']:7.1f} {v['p30']:9.0f} {v['tr30']:6.1%}")
    E10 = sum(v["p"] * v["p10"] for v in res.values())
    E30 = sum(v["p"] * v["p30"] for v in res.values())
    G10 = math.exp(sum(v["p"] * log(max(v["p10"], 1e-9) / P0) for v in res.values()))
    ETR10 = sum(v["p"] * v["tr10"] for v in res.values())
    ETR30 = sum(v["p"] * v["tr30"] for v in res.values())
    print(f"\nProb-weighted 10-yr price {E10:.0f} (price arith {(E10/P0)**0.1-1:.1%}/yr, geometric {G10**0.1-1:.1%}/yr); "
          f"mean of scenario total-return IRRs incl. dividends {ETR10:.1%}/yr")
    print(f"Prob-weighted 30-yr price {E30:.0f} (price {(E30/P0)**(1/30)-1:.1%}/yr); mean of scenario total-return IRRs {ETR30:.1%}/yr")
    EW10 = sum(v["p"] * v["w10"] for v in res.values()) * P0
    for r in c.get("fair_value_hurdles", [0.09, 0.10]):
        print(f"Fair value at {r:.0%} hurdle: {EW10/(1+r)**10:.0f} {cur}")

    RF = (1 + c.get("risk_free", 0.04)) ** 10
    def growth(f):
        return sum(v["p"] * log(max(1 + f * (v["w10"] - RF) / RF, 1e-12)) for v in res.values())
    fstar = max(range(0, 1001), key=lambda i: growth(i / 1000)) / 1000
    note = " (hit cap: not meaningful)" if fstar >= 1 else ""
    print(f"Kelly fraction (10-yr vs risk-free): {fstar:.1%}{note}")

    base = c.get("base_scenario", "Base")
    b = [r for r in rows if r[0] == base]
    f10, sh10 = b[9][6], b[9][8] / 1000
    print(f"\n{base} exit-multiple sensitivity (year 10):")
    for X in c.get("sensitivity_multiples", [20, 25, 30, 35]):
        p = (f10 * X - ND + NONOP) / sh10
        print(f"  {X}x: price {p:.0f}, price CAGR {(p/P0)**.1-1:.1%}, incl. divs ~{((p+res[base]['divs10'])/P0)**.1-1:.1%}")

    names = list(c["scenarios"])
    print("\nYear  FY    " + "  ".join(f"{n[:9]:>9s}" for n in names) + "   Prob-wtd")
    for t in range(30):
        pw = sum(c["scenarios"][k]["prob"] * paths[k][t] for k in names)
        if t in (0, 1, 2, 4, 9, 14, 19, 24, 29):
            print(f"{t+1:4d}  {y0+t}  " + "  ".join(f"{paths[k][t]:9.0f}" for k in names) + f"  {pw:9.0f}")

    with open(out_path, "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["scenario", "year", "fiscal_year", "revenue_growth", "revenue_bn", "owner_fcf_margin",
                    "owner_fcf_bn", "ev_owner_fcf_multiple", "shares_mn", "dividend_per_share", f"price_{cur.lower()}"])
        w.writerows(rows)
        for t in range(30):
            pw = sum(c["scenarios"][k]["prob"] * paths[k][t] for k in names)
            w.writerow(["Probability-weighted", t + 1, y0 + t, "", "", "", "", "", "", "", round(pw, 2)])
    print(f"\nWrote {out_path}")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit("usage: projection.py <config.json> <out.csv>")
    main(sys.argv[1], sys.argv[2])
