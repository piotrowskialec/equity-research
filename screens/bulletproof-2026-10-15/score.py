#!/usr/bin/env python3
"""Deterministic 0-100 score for the bulletproof-balance-sheet screen (2026-10-15).

Every finalist from every sector cluster is re-scored here with one formula, so cluster
researchers' own scores cannot drift. Input CSV columns (one row per company):
ticker,cluster,price,price_date,mkt_cap_m,net_cash_incl_leases_m,current_ratio,de,
fcf_pos_years_of_5,intang_pct_equity,roic_ttm,roic_5y_median,gross_margin,top_customer_pct,
moat_quality(wide|narrow|none),ev_owner_fcf,pe,rev_growth_3y,rev_growth_ttm,driver(strong|moderate|weak),
red_flags
Usage: python3 score.py finalists.csv > ranking.txt
"""
import csv, sys

def band(x, cuts):              # cuts: [(threshold, points), ...] descending thresholds
    for t, p in cuts:
        if x >= t:
            return p
    return 0

def gates(r):
    g = {}
    g["A"] = 300 <= r["mkt_cap_m"] <= 15000
    g["B"] = (r["net_cash_incl_leases_m"] >= 0 and r["de"] <= 0.25 and r["current_ratio"] >= 1.5
              and r["fcf_pos_years_of_5"] >= 4 and r["intang_pct_equity"] < 0.50)
    g["C"] = r["roic_ttm"] >= 0.15 and r["roic_5y_median"] >= 0.12
    g["D"] = 0 < r["ev_owner_fcf"] <= 20 and 0 < r["pe"] <= 25
    g["E"] = max(r["rev_growth_3y"], r["rev_growth_ttm"]) >= 0.08 or r["rev_growth_ttm"] >= 0.10
    return g

def score(r):
    nc = r["net_cash_incl_leases_m"] / r["mkt_cap_m"]
    bs = (band(nc, [(0.20, 12), (0.10, 9), (0.0, 6)])
          + band(r["current_ratio"], [(3, 6), (2, 4), (1.5, 2)])
          + {5: 6, 4: 4}.get(int(r["fcf_pos_years_of_5"]), 0)
          + (6 if r["intang_pct_equity"] < 0.20 else 3 if r["intang_pct_equity"] < 0.50 else 0))
    moat = (band(r["roic_5y_median"], [(0.30, 12), (0.20, 9), (0.15, 6), (0.12, 3)])
            + band(r["gross_margin"], [(0.70, 8), (0.50, 6), (0.35, 4), (0.30, 2)])
            + {"wide": 5, "narrow": 3}.get(r["moat_quality"], 0)
            - (5 if r["top_customer_pct"] > 0.30 else 0))
    ev = r["ev_owner_fcf"]
    val = ((15 if 0 < ev <= 8 else 12 if ev <= 12 else 8 if ev <= 16 else 4 if ev <= 20 else 0)
           + (10 if 0 < r["pe"] <= 12 else 7 if r["pe"] <= 18 else 4 if r["pe"] <= 25 else 0))
    g = max(r["rev_growth_3y"], r["rev_growth_ttm"])
    run = band(g, [(0.20, 12), (0.15, 10), (0.10, 7), (0.08, 4)]) + {"strong": 8, "moderate": 5}.get(r["driver"], 2)
    return min(bs, 30), max(min(moat, 25), 0), min(val, 25), min(run, 20)

NUM = ["price", "mkt_cap_m", "net_cash_incl_leases_m", "current_ratio", "de", "fcf_pos_years_of_5",
       "intang_pct_equity", "roic_ttm", "roic_5y_median", "gross_margin", "top_customer_pct",
       "ev_owner_fcf", "pe", "rev_growth_3y", "rev_growth_ttm"]
rows = []
for r in csv.DictReader(open(sys.argv[1])):
    for k in NUM:
        r[k] = float(r[k])
    b, m, v, u = score(r); g = gates(r)
    rows.append((b + m + v + u, b, m, v, u, "".join(k for k, ok in g.items() if ok), r))
rows.sort(key=lambda x: (-len(x[5]), -x[0]))
print(f"{'#':>2} {'Ticker':7} {'Cluster':10} {'Gates':6} {'Score':>5} {'BS/30':>5} {'Moat/25':>7} {'Val/25':>6} {'Run/20':>6}  Red flags")
for i, (t, b, m, v, u, gp, r) in enumerate(rows, 1):
    tag = "PASS ALL" if gp == "ABCDE" else "near" if len(gp) == 4 else "fail"
    print(f"{i:2d} {r['ticker']:7} {r['cluster']:10} {gp:6} {t:5.0f} {b:5.0f} {m:7.0f} {v:6.0f} {u:6.0f}  [{tag}] {r['red_flags']}")
print("\nWeights: balance sheet 30 / moat 25 / valuation 25 / runway 20. Ranked by gates passed, then score.")
