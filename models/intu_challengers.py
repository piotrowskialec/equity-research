"""Which stocks beat INTU inside the Foundation Buy zone? (pricing date 2026-10-15 close)

Every name runs through the exact engine of models/intu_model.py:
  - owner FCF = TTM FCF - TTM stock comp (one-offs removed where stated),
  - owner-FCF growth fades linearly g1 -> g10 over 10 years,
  - EV/owner-FCF multiple glides from today's to a common exit multiple
    (severe bear 10x, bear 12x, base 16.7x = 1/(9%-3%), bull 22x),
  - share count changes at a fixed yearly rate, net debt held constant,
  - fair value = base-path DCF at 9% / 10% with 3% terminal growth.

Two tests:
  Test 1 (valuation only): every company gets INTU's own four growth paths, share changes and
          probabilities. Only price, owner FCF and net debt differ, so this isolates how much
          cheaper (or dearer) each name is than INTU for the same fundamentals.
  Test 2 (company-specific): survivors get their own, evidence-anchored growth paths and,
          where AI or competitive risk is higher than INTU's, heavier bear probabilities.

Ranking (docs/methodology.md section 3.5): probability-weighted geometric 10-yr return, then
severe-bear loss. A challenger "tops INTU in the buy zone" only if it (a) is priced at or below
its 10%-hurdle base fair value (FOUNDATION BUY rule), (b) beats INTU's geometric return in both
tests, and (c) has a severe-bear 10-yr loss no worse than INTU's plus 2 points a year.

Inputs: MetricDuck SEC data and end-of-day closes, 2026-10-15 (see reports/INTU challengers screen.md).
Usage: python3 models/intu_challengers.py [output.csv]
"""
import csv, math, sys

X10 = {'Severe bear': 10.0, 'Bear': 12.0, 'Base': 1 / 0.06, 'Bull': 22.0}
X30 = {'Severe bear': 8.0, 'Bear': 10.0, 'Base': 15.0, 'Bull': 18.0}
# INTU's memo scenarios: (g1, g10, share change per yr, probability)
INTU_S = {'Severe bear': (-0.03, -0.03, -0.010, 0.10), 'Bear': (0.01, 0.01, -0.015, 0.20),
          'Base': (0.10, 0.06, -0.030, 0.45), 'Bull': (0.13, 0.08, -0.035, 0.25)}

# ticker: price, shares (bn), net debt (bn, + = debt), owner FCF (bn), note, company-specific scenarios
C = {
    'INTU': (330.17, 0.26838, 0.47, 8.66 - 1.28 - 2.06, 'FY26 FCF - deferred-tax one-off - SBC', INTU_S),
    'ADBE': (251.67, 0.391, 6.363 - 5.64, 10.592 - 2.071, 'TTM to 2026-08-28: FCF 10.592 - SBC 2.071',
             {'Severe bear': (-0.04, -0.04, -0.020, 0.15), 'Bear': (0.01, 0.01, -0.030, 0.25),
              'Base': (0.08, 0.05, -0.040, 0.40), 'Bull': (0.11, 0.07, -0.035, 0.20)}),
    'GDDY': (107.29, 0.12683, 3.77 - 1.16, 1.70 - 0.302 - 0.158,
             'TTM to 2026-06-30: FCF 1.70 - SBC 0.302 - FY25 deferred-tax benefit 0.158',
             {'Severe bear': (-0.04, -0.04, -0.020, 0.15), 'Bear': (0.00, 0.00, -0.030, 0.25),
              'Base': (0.06, 0.04, -0.040, 0.40), 'Bull': (0.09, 0.06, -0.040, 0.20)}),
    'TTD': (13.13, 0.46964, -1.49, 0.863 - 0.452, 'TTM to 2026-06-30: FCF 0.863 - SBC 0.452',
            {'Severe bear': (-0.08, -0.04, -0.010, 0.15), 'Bear': (-0.02, 0.00, -0.020, 0.25),
             'Base': (0.06, 0.05, -0.030, 0.40), 'Bull': (0.12, 0.08, -0.030, 0.20)}),
    'CART': (51.13, 0.23303, -0.85, 1.18 - 0.401, 'TTM to 2026-06-30: FCF 1.18 - SBC 0.401',
             {'Severe bear': (-0.04, -0.04, -0.010, 0.15), 'Bear': (0.02, 0.02, -0.020, 0.25),
              'Base': (0.10, 0.06, -0.030, 0.40), 'Bull': (0.14, 0.08, -0.030, 0.20)}),
    'CRM': (246.74, 0.823, 39.29 - 11.40, 15.15 - 3.665, 'TTM to 2026-07-31: FCF 15.15 - SBC 3.665',
            {'Severe bear': (-0.03, -0.03, -0.010, 0.10), 'Bear': (0.02, 0.02, -0.015, 0.20),
             'Base': (0.09, 0.06, -0.025, 0.45), 'Bull': (0.12, 0.08, -0.030, 0.25)}),
    'DOCU': (77.52, 0.18818, -0.778, 1.20 - 0.606, 'TTM to 2026-07-31: FCF 1.20 - SBC 0.606', None),
    'PAYC': (252.87, 0.0443, 0.90 - 0.198, 0.575 - 0.0897, 'TTM to 2026-06-30: FCF 0.575 - SBC 0.090', None),
    'IBM': (234.12, 0.94213, 67.76 - 8.13, 13.79 - 1.877, 'TTM to 2026-06-30: FCF 13.79 - SBC 1.877', None),
    'NTNX': (69.98, 0.27083, 1.35 - 2.36, 0.841 - 0.358, 'TTM to 2026-07-31: FCF 0.841 - SBC 0.358', None),
    'EBAY': (122.91, 0.445, 6.74 - 2.31, 2.43 - 0.644, 'TTM to 2026-06-30: FCF 2.43 - SBC 0.644', None),
}


def run(P, SH, ND, F0, S):
    EV = P * SH + ND
    res = {}
    for k, (g1, g10, sc, p) in S.items():
        f, sh, path = F0, SH, []
        for t in range(1, 31):
            if t <= 10:
                g = g1 + (g10 - g1) * (t - 1) / 9
            else:
                g = g10 + ((0.0 if k == 'Severe bear' else 0.03) - g10) * (t - 10) / 20
            f *= 1 + g
            sh *= 1 + (sc if t <= 10 else sc / 2)
            x = X10[k] * t / 10 + (EV / F0) * (1 - t / 10) if t <= 10 else X10[k] + (X30[k] - X10[k]) * (t - 10) / 20
            path.append((f * x - ND) / sh)
        res[k] = dict(p=p, p10=path[9], p30=path[29], path=path)
    geo = math.exp(sum(v['p'] * math.log(max(v['p10'], 1e-9) / P) for v in res.values())) ** 0.1 - 1
    e10 = sum(v['p'] * v['p10'] for v in res.values())
    g1, g10 = S['Base'][0], S['Base'][1]
    fv = {}
    for r in (0.09, 0.10):
        v, f = 0.0, F0
        for t in range(1, 11):
            f *= 1 + g1 + (g10 - g1) * (t - 1) / 9
            v += f / (1 + r) ** t
        fv[r] = (v + f * 1.03 / (r - 0.03) / (1 + r) ** 10 - ND) / SH
    return dict(EV=EV, yld=F0 / EV, mult=EV / F0, geo=geo, arith=(e10 / P) ** 0.1 - 1, e10=e10,
                sev=(res['Severe bear']['p10'] / P) ** 0.1 - 1, bear=(res['Bear']['p10'] / P) ** 0.1 - 1,
                base=(res['Base']['p10'] / P) ** 0.1 - 1, bull=(res['Bull']['p10'] / P) ** 0.1 - 1,
                fv9=fv[0.09], fv10=fv[0.10], add10=e10 / 1.10 ** 10, res=res)


def implied(EV, F, r=0.10):
    def pv(g):
        v, f = 0.0, F
        for t in range(1, 11):
            f *= 1 + g
            v += f / (1 + r) ** t
        return v + f * 1.03 / (r - 0.03) / (1 + r) ** 10
    lo, hi = -0.5, 1.0
    for _ in range(200):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if pv(m) < EV else (lo, m)
    return m


rows = []
intu1 = run(*C['INTU'][:4], INTU_S)
print(f"INTU bar at ${C['INTU'][0]}: geometric {intu1['geo']:.1%}, severe bear {intu1['sev']:+.1%}/yr\n")
print('Test 1: INTU growth paths for everyone (valuation only)')
print(f"{'Tkr':5} {'Price':>8} {'EV/oFCF':>7} {'Yield':>6} {'Impl g':>6} {'Geo':>6} {'SevBear':>7} {'FV10':>7} {'FV9':>7}")
for t, (P, SH, ND, F0, note, S) in C.items():
    a = run(P, SH, ND, F0, INTU_S)
    b = run(P, SH, ND, F0, S) if S else None
    ig = implied(a['EV'], F0)
    print(f"{t:5} {P:8.2f} {a['mult']:6.1f}x {a['yld']:6.2%} {ig:6.1%} {a['geo']:6.1%} {a['sev']:+7.1%} {a['fv10']:7.0f} {a['fv9']:7.0f}")
    rows.append(dict(ticker=t, price=P, owner_fcf_bn=round(F0, 3), owner_fcf_note=note, net_debt_bn=round(ND, 3),
                     ev_bn=round(a['EV'], 2), ev_owner_fcf=round(a['mult'], 1), owner_fcf_yield_pct=round(a['yld'] * 100, 2),
                     implied_10y_growth_10pct=round(ig * 100, 1),
                     t1_geo_pct=round(a['geo'] * 100, 1), t1_severe_bear_pct=round(a['sev'] * 100, 1),
                     t1_fv10=round(a['fv10']), t1_fv9=round(a['fv9']),
                     t2_geo_pct=round(b['geo'] * 100, 1) if b else '', t2_arith_pct=round(b['arith'] * 100, 1) if b else '',
                     t2_severe_bear_pct=round(b['sev'] * 100, 1) if b else '', t2_bear_pct=round(b['bear'] * 100, 1) if b else '',
                     t2_base_pct=round(b['base'] * 100, 1) if b else '', t2_bull_pct=round(b['bull'] * 100, 1) if b else '',
                     t2_fv10=round(b['fv10']) if b else '', t2_fv9=round(b['fv9']) if b else '',
                     t2_add_up_to=round(b['add10']) if b else '', t2_p10_prob_wtd=round(b['e10']) if b else ''))

print('\nTest 2: company-specific paths (survivors)')
print(f"{'Tkr':5} {'Geo':>6} {'Arith':>6} {'SevB':>6} {'Bear':>6} {'Base':>6} {'Bull':>6} {'FV10':>7} {'FV9':>7} {'Add<=':>7} {'P/FV10':>6}")
for r in rows:
    if r['t2_geo_pct'] != '':
        print(f"{r['ticker']:5} {r['t2_geo_pct']:5.1f}% {r['t2_arith_pct']:5.1f}% {r['t2_severe_bear_pct']:+5.1f}% {r['t2_bear_pct']:+5.1f}% "
              f"{r['t2_base_pct']:+5.1f}% {r['t2_bull_pct']:+5.1f}% {r['t2_fv10']:7} {r['t2_fv9']:7} {r['t2_add_up_to']:7} {r['price']/r['t2_fv10']:6.2f}")

# Sensitivity for the leading challenger: ADBE under INTU's own probabilities but ADBE growth paths,
# and under a harsher AI case (severe bear -6%/yr, 20% weight).
P, SH, ND, F0, _, S = C['ADBE']
alt = {k: (g1, g10, sc, INTU_S[k][3]) for k, (g1, g10, sc, _) in S.items()}
harsh = {'Severe bear': (-0.06, -0.06, -0.02, 0.20), 'Bear': (0.00, 0.00, -0.03, 0.30),
         'Base': (0.07, 0.04, -0.04, 0.35), 'Bull': (0.10, 0.06, -0.035, 0.15)}
for name, s in (('ADBE paths, INTU probabilities', alt), ('ADBE harsh AI case', harsh)):
    x = run(P, SH, ND, F0, s)
    print(f"\n{name}: geo {x['geo']:.1%}, severe bear {x['sev']:+.1%}/yr, FV10 ${x['fv10']:.0f}, add up to ${x['add10']:.0f}")
for name, s in (('ADBE, no buybacks at all', {k: (g1, g10, 0.0, p) for k, (g1, g10, sc, p) in S.items()}),):
    x = run(P, SH, ND, F0, s)
    print(f"{name}: geo {x['geo']:.1%}")
x = run(*C['ADBE'][:4], S)
print("\nADBE 30-yr path (company-specific):")
for y in (1, 2, 3, 5, 10, 15, 20, 25, 30):
    pw = sum(v['p'] * v['path'][y - 1] for v in x['res'].values())
    print(y, ' '.join(f"{k[:4]}:${v['path'][y-1]:.0f}" for k, v in x['res'].items()), f"PW:${pw:.0f}")

if len(sys.argv) > 1:
    with open(sys.argv[1], 'w', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
