"""Calibration data for models/cprt_mc_200k.py -> data/cprt_mc_calibration.json. Research only, not advice.

    python3 models/cprt_mc_calibrate.py
Filed series come from the PR #32 model (framework-v2/coverage/CPRT/ic_model.py HIST, sources in sources.md there).
Vendor aggregates (Massive SQL, MetricDuck series) were pulled 2026-12-28 and are recorded below as constants.
"""
import json
import math
import pathlib
import statistics as st
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "framework-v2/coverage/CPRT"))
import ic_model as ic  # noqa: E402

# MetricDuck, GAAP operating margin by quarter, Q2 FY2017 -> Q1 FY2027 (as filed)
QM = [.3115, .3659, .2927, .2957, .3288, .3652, .3002, .3282, .3397, .3751, .3553, .3705, .3649, .3545, .3913, .4193, .4185, .4471, .4027,
      .4075, .4004, .3966, .3677, .3487, .3821, .4100, .3916, .3875, .3724, .3878, .3363, .3543, .3664, .3726, .3667, .3729, .3465, .3753, .3201, .3009]
# MetricDuck, CPRT EV/EBITDA at 39 fiscal quarter-ends, newest first (vendor multiple; Oct 2022 removed)
EE = [14.48, 13.68, 14.58, 18.34, 18.79, 21.48, 30.49, 28.62, 25.73, 27.76, 28.64, 25.61, 22.62, 25.13, 22.66, 19.73, 19.24, 17.50, 20.99, 26.77,
      27.17, 24.96, 25.19, 26.74, 23.76, 21.05, 26.54, 22.68, 22.51, 20.93, 16.65, 16.56, 20.43, 19.30, 18.06, 16.25, 14.81, 14.61, 14.19]


def ar1(x):
    a, b = x[:-1], x[1:]
    ma, mb = st.mean(a), st.mean(b)
    phi = sum((p - ma) * (q - mb) for p, q in zip(a, b)) / sum((p - ma) ** 2 for p in a)
    return phi


def stats(x):
    return dict(mean=round(st.mean(x), 4), sd=round(st.stdev(x), 4), min=round(min(x), 4), max=round(max(x), 4), ar1=round(ar1(x), 3), n=len(x))


def main():
    H, ys = ic.HIST, sorted(ic.HIST)
    rev = {y: H[y][0] for y in ys}
    rows = {
        "revenue_growth": [rev[y] / rev[y - 1] - 1 for y in ys[1:]],
        "service_growth": [H[y][14] / H[y - 1][14] - 1 for y in ys[1:]],
        "vehicle_sales_mix": [H[y][15] / rev[y] for y in ys],
        "operating_margin": [H[y][1] / rev[y] for y in ys],
        "capex_pct": [H[y][5] / rev[y] for y in ys],
        "da_pct": [H[y][6] / rev[y] for y in ys],
        "growth_capex_pct": [(H[y][5] - H[y][6]) / rev[y] for y in ys],
        "growth_capex_pct_last5": [(H[y][5] - H[y][6]) / rev[y] for y in ys[-5:]],
        "sbc_pct": [H[y][7] / rev[y] for y in ys],
        "tax_rate": [H[y][9] / H[y][8] for y in ys],
    }
    nwc = sum(H[y][2] + H[y][6] + H[y][7] - H[y][4] for y in ys[-5:])
    nopat = {y: H[y][1] * (1 - H[y][9] / H[y][8]) for y in ys}
    ic_ = {y: H[y][10] + H[y][11] - H[y][12] - H[y][13] for y in ys}
    # seasonal means out, then AR(1) by quarter
    sm = [st.mean(QM[i::4]) for i in range(4)]
    phi_q = ar1([v - sm[i % 4] for i, v in enumerate(QM)])
    gap = 901.784849 - 36.775910
    out = {
        "_note": "Built by models/cprt_mc_calibrate.py on 2026-12-28. FILING = SEC EDGAR via MetricDuck; vendor = cross-check only.",
        "price": {"P0": 34.14, "date": "2026-12-24", "tag": "MASSIVE, latest settled close; the Dec 28 session was still open"},
        "rates": {"dgs10": 0.0502, "dgs10_date": "2026-12-22", "sofr": 0.0419, "sofr_30d": 0.0406, "tag": "user brief"},
        "filed_history_FY2017_26": {k: stats(v) for k, v in rows.items()},
        "nwc_pct_of_new_revenue_FY22_26": round(nwc / (rev[2026] - rev[2021]), 3),
        "roniac": {"FY17_26": round((nopat[2026] - nopat[2017]) / (ic_[2026] - ic_[2017]), 3), "FY23_26": round((nopat[2026] - nopat[2023]) / (ic_[2026] - ic_[2023]), 3)},
        "quarterly_margin_ar1": {"phi_quarter": round(phi_q, 3), "phi_year": round(phi_q ** 4, 3), "n": len(QM), "tag": "METRICDUCK, seasonally adjusted"},
        "us_margin_basis": {
            "reported_q1_fy27": 0.3108, "ex_acv_ex_one_time_q1_fy27": round(321.8 / 945.184, 4), "fy2026": round(ic.US26["op"] / (ic.US26["service"] + ic.US26["vehicle"]), 4), "fy2024": 0.412, "fy2023": 0.429,
            "tag": "FILING / DERIVED: removes ACV stub (revenue 31.849, loss 0.9) and 17.3 of one-time deal cost"},
        "beta_2y_weekly": {"window": "2025-01 to 2026-12-24", "n": 103, "CPRT": 0.452, "RBA": 0.463, "OPLN_KAR": 0.832, "corr_CPRT": 0.243, "vol_CPRT_weekly_ann": 0.314, "vol_SPY": 0.169, "std_error": 0.178,
                           "vasicek_to_1.0_prior_sd_0.25": round((.25**2 * .452 + .178**2) / (.25**2 + .178**2), 3), "blume": round(.67 * .452 + .33, 3),
                           "relevered_at_5.55pct_debt": round((.25**2 * .452 + .178**2) / (.25**2 + .178**2) * (1 + .0555 / .9445 * .775), 3), "tag": "MASSIVE / DERIVED"},
        "realized_vol": {"2y_daily": 0.302, "1y_daily": 0.350, "tag": "MASSIVE"},
        "ev_ebitda_history": {**stats(EE[::-1]), "median": st.median(EE), "log_sd": round(st.stdev([math.log(x) for x in EE]), 3), "n": len(EE), "tag": "METRICDUCK vendor multiple"},
        "peers_operating_margin": {"RBA_2020_25": [.191, .170, .262, .128, .178, .155], "OPLN_2020_25": [.052, .088, .062, -.080, .102, .102], "RBA_ROIC_2020_25": [.109, .077, .148, .054, .054, .055], "tag": "METRICDUCK"},
        "acv_net_write_offs": {"2023": 3.133, "2024": 3.560, "2025": 6.474, "H1_2026_ex_fraud": 6.4, "H1_2026_fraud": 18.7, "gross_book_oct_2026": 232.883, "tag": "FILING"},
        "shares": {
            "oct31_2026": 901.784849, "bought_nov1_dec8": 36.775910, "roll_forward": round(gap, 3), "cover_dec8": 872.262440, "gap": round(872.262440 - gap, 3),
            "precedent": {"jan31_2026": 963.290932, "bought_feb1_mar2": 24.262025, "cover_mar2": 963.308388, "bought_feb1_apr30": 37.952973, "apr30_2026": 925.811482,
                          "sources": ["https://www.sec.gov/Archives/edgar/data/900075/000119312526088593/cprt-20260131.htm", "https://www.sec.gov/Archives/edgar/data/900075/000119312526245578/cprt-20260430.htm"]},
            "acv_replacement_rsu": 4.1, "tag": "FILING"},
        "term_loan_8k": {"principal": 1750.0, "drawn": "in full, 2026-12-18", "maturity": "2029-12-18", "amortization": "none", "spread": [0.01, 0.0125], "pricing_grid": "consolidated total net leverage ratio", "use": "general corporate purposes; no other debt repaid is mentioned",
                         "source": "https://www.sec.gov/Archives/edgar/data/900075/000119312526503454/d198529d8k.htm", "tag": "FILING"},
        "not_available": ["CPRT options chain: not in the Massive plan (NOT_ENTITLED)", "5-year daily closes: the Massive plan returns 2 years", "consensus estimates"],
    }
    p = ROOT / "data/cprt_mc_calibration.json"
    p.write_text(json.dumps(out, indent=1) + "\n")
    return out


if __name__ == "__main__":
    o = main()
    print(json.dumps({k: o[k] for k in ("filed_history_FY2017_26", "nwc_pct_of_new_revenue_FY22_26", "roniac", "quarterly_margin_ar1", "us_margin_basis", "ev_ebitda_history", "shares")}, indent=None))
