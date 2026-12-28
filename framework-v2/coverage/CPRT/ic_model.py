#!/usr/bin/env python3
"""CPRT 10-year IC model: every number in ic_memo.md Modules 2-3 comes from here.

$M unless noted. Filed inputs are constants below (links in sources.md); judgment is in ic_assumptions.json.
    python3 coverage/CPRT/ic_model.py          prints the key outputs and writes ic_numbers.json
Research only, not advice.
"""
import copy
import json
import math
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
A = json.loads((HERE / "ic_assumptions.json").read_text())
YEARS = list(range(2027, 2037))

# ------------------------------------------------------------------ filed inputs
PRICE = 34.14                       # settled consolidated close, 2026-12-24
COVER_SHARES = 872.262440           # 10-Q cover, 2026-12-08
CASH, TBILLS = 1478.319, 773.694    # Oct 31, 2026 (cash includes restricted cash)
BUYBACK_POST = 1165.8               # Nov 1 - Dec 8, 2026
TERM_LOAN = 1750.0                  # drawn Dec 18, 2026: cash up, debt up
EXCISE = 0.01 * (719.649 + 1165.8)  # 1% buyback excise tax not yet paid [DERIVED]
NCI = 15.419
NET_CASH = CASH + TBILLS - BUYBACK_POST + TERM_LOAN - TERM_LOAN - EXCISE - NCI
OPTIONS = [(14.679, 26.21), (4.843, 23.67)]
RSU = 6.514
CEO = [(5.0, 26.27), (5.0, 34.94), (5.0, 43.61), (5.0, 52.54)]
ACV_COST = 1849.683 - 70.382 + 175.123   # price less cash bought plus ACV debt repaid

US26 = dict(service=3388.287, vehicle=419.143, fac=1634.412, covs=391.028, ga=362.950, op=1419.040)
IN26 = dict(service=581.233, vehicle=277.546, fac=331.476, covs=225.435, ga=68.318, op=233.550)

HIST = {  # year: revenue, op income, net income, dil shares (split-adj), OCF, capex, D&A, SBC, pretax, tax, equity, debt, cash, HTM, service, vehicle, G&A, impairment
    2017: (1447.981, 461.299, 394.227, 948.1, 492.058, 172.178, 57.000, 20.840, 440.100, 45.839, 1098.600, 633.038, 210.100, 0, 1286.252, 161.729, 151.364, 19.365),
    2018: (1805.695, 584.345, 417.867, 967.5, 535.069, 287.910, 78.598, 23.221, 562.511, 144.504, 1581.099, 399.898, 274.520, 0, 1578.502, 227.193, 176.890, 1.131),
    2019: (2041.957, 716.475, 591.693, 961.8, 646.646, 373.883, 84.895, 23.445, 704.951, 113.258, 1778.381, 401.229, 186.319, 0, 1755.694, 286.263, 181.867, 0),
    2020: (2205.583, 816.099, 699.907, 954.6, 917.885, 591.972, 101.390, 23.322, 800.839, 100.932, 2489.516, 397.651, 477.718, 0, 1947.140, 258.443, 191.703, 0),
    2021: (2692.511, 1136.426, 936.495, 961.160, 990.891, 462.996, 121.971, 40.922, 1121.846, 185.351, 3529.201, 397.636, 1048.260, 0, 2291.867, 400.644, 206.665, 0),
    2022: (3500.921, 1374.997, 1090.130, 964.604, 1176.683, 337.448, 137.985, 38.965, 1340.954, 250.824, 4625.599, 1.996, 1384.236, 0, 2853.040, 647.881, 231.224, 0),
    2023: (3869.518, 1486.569, 1237.741, 966.647, 1364.210, 516.636, 159.478, 39.673, 1554.328, 316.587, 5987.440, 10.903, 957.395, 1406.589, 3198.128, 671.390, 250.422, 0),
    2024: (4236.823, 1572.023, 1363.020, 974.798, 1472.564, 510.990, 189.761, 35.234, 1714.601, 352.254, 7524.011, 0, 1514.111, 1908.047, 3561.002, 675.821, 335.229, 0),
    2025: (4646.958, 1696.714, 1552.449, 977.563, 1799.750, 568.990, 215.849, 38.004, 1895.581, 347.218, 9187.033, 0, 2780.531, 2008.539, 3968.662, 678.296, 402.929, 0),
    2026: (4666.209, 1652.590, 1484.270, 956.860, 1604.492, 337.363, 229.373, 38.818, 1834.977, 354.580, 9097.295, 0, 1907.901, 2581.901, 3969.520, 696.689, 431.268, 0),
}
REV16, IC16 = 1268.449, None


def lerp(v, y):
    """Straight line from FY2028 to FY2036; a single number is flat."""
    if not isinstance(v, list):
        return v
    return v[0] + (v[1] - v[0]) * (y - 2028) / 8


def wacc(shift=0.0):
    w = A["wacc"]
    ke = w["rf"] + w["beta"] * w["erp"]
    kd = w["kd_pre"] * (1 - w["tax"])
    e = PRICE * COVER_SHARES
    we = e / (e + TERM_LOAN)
    return dict(ke=ke, kd=kd, we=we, wd=1 - we, wacc=we * ke + (1 - we) * kd + shift)


def project(s, tweak=None):
    """Ten years of revenue, cost, EBITA, NOPAT and FCFF. EBITA = GAAP operating income before the amortization of
    intangibles bought with ACV and before the CEO option expense (the option cost is charged through dilution)."""
    k, rows = A["common"], []
    ins = US26["service"] * k["us_ins_share_of_service"]
    non = US26["service"] - ins
    usv, usfac, usga = US26["vehicle"], US26["fac"], US26["ga"]
    ins_s, ins_v, infac, inga = IN26["service"], IN26["vehicle"], IN26["fac"], IN26["ga"]
    acv, fin = None, k["finrec0"]
    core_prev, acv_annual = US26["service"] + usv + ins_s + ins_v, None
    t, el = k["tax"], k["vol_cost_elasticity"]
    uidx = 100.0
    for y in YEARS:
        f = y == 2027
        g = lambda n: s[n + "_27"] if f and n + "_27" in s else lerp(s[n], y)  # noqa: E731
        iu, ip, nu, np_ = g("us_ins_units"), g("us_ins_price"), g("us_non_units"), g("us_non_price")
        if tweak:
            iu += tweak.get("ins_units", {}).get(y, 0.0)
        uidx *= 1 + iu
        ins *= (1 + iu) * (1 + ip)
        non *= (1 + nu) * (1 + np_)
        usv *= 1 + g("us_veh")
        share = ins / (ins + non)
        vol = share * iu + (1 - share) * nu
        e = el if not (tweak and y in tweak.get("ins_units", {})) else tweak.get("elasticity", el)
        usfac *= 1 + vol * e + g("infl_us")
        usga *= 1 + g("ga_us")
        us_rev = ins + non + usv
        us_op = us_rev - usfac - usv * (1 - g("us_vgm")) - usga
        ins_s *= (1 + g("intl_units")) * (1 + g("intl_price"))
        ins_v *= 1 + g("intl_veh")
        infac *= 1 + g("intl_units") * el + g("intl_infl")
        inga *= 1 + g("ga_intl")
        in_rev = ins_s + ins_v
        in_op = in_rev - infac - ins_v * (1 - g("intl_vgm")) - inga
        # ACV: 9.5 months in FY2027; the FY2028 growth rate applies to the annualized base
        if f:
            acv, annual = s["acv_rev_27"], s["acv_rev_27"] / 9.5 * 12
        else:
            annual *= 1 + g("acv_rev")
            acv = annual
        acv_op = acv * g("acv_m")
        if tweak and tweak.get("no_acv") and not f:
            acv, acv_op = 0.0, 0.0
        one = k["one_time_fy27"] if f else 0.0
        rev, core = us_rev + in_rev + acv, us_rev + in_rev
        ebita = us_op + in_op + acv_op - one
        da = core * s["da_core"] + acv * s["da_acv"]
        capex = s["capex_27"] if f else rev * lerp(s["capex"], y)
        dnwc = k["nwc_pct_drev"] * (core - core_prev)
        nfin = k["finrec0"] * (annual / (s["acv_rev_27"] / 9.5 * 12)) if not (tweak and tweak.get("no_acv") and not f) else 0.0
        dfin = nfin - fin
        nopat = ebita * (1 - t)
        amort = 0.0 if (tweak and tweak.get("no_acv") and not f) else (k["acv_amort_fy27"] if f else k["acv_amort_full"] - (33.4 if y > 2033 else 0))
        ceo = k["ceo_exp_fy27"] if f else (k["ceo_exp_full"] if y <= 2031 else 0.0)
        rows.append(dict(year=y, ins=ins, non=non, usv=usv, us_rev=us_rev, us_op=us_op, in_rev=in_rev, in_op=in_op,
                         acv=acv, acv_op=acv_op, rev=rev, ebita=ebita, margin=ebita / rev, gaap_op=ebita - amort - ceo,
                         da=da, capex=capex, dnwc=dnwc, dfin=dfin, tax=ebita * t, nopat=nopat,
                         fcff=nopat + da - capex - dnwc - dfin, reinvest=capex - da + dnwc + dfin, ebitda=ebita + da,
                         us_fac=usfac, us_ga=usga, in_fac=infac, in_ga=inga, uidx=uidx, growth=0.0))
        core_prev, fin = core, nfin
    prev = 4666.209
    for r in rows:
        r["growth"] = r["rev"] / prev - 1
        prev = r["rev"]
    return rows


T_END = 0.5890                                   # Dec 28, 2026 to Jul 31, 2027, years (215/365)


def t_mid(y):
    return T_END / 2 if y == 2027 else T_END + (y - 2028) + 0.5


def flow(r):
    """FY2027: only Nov 1 - Jul 31 (9 of 12 months) is still to come after the Oct 31 balance sheet."""
    return r["fcff"] * (0.75 if r["year"] == 2027 else 1.0)


def dilution(p, ceo=True):
    d = RSU + sum(n * max(0, 1 - k / p) for n, k in OPTIONS)
    return d + (sum(n * max(0, 1 - k / p) for n, k in CEO) if ceo else 0)


def per_share(equity, base=COVER_SHARES):
    p = equity / base
    for _ in range(200):
        p = equity / (base + dilution(p))
    return p


def dcf(s, w=None, g=None, exit_mult=None, rows=None, tweak=None, gw=None, extra=0.0, base=COVER_SHARES):
    w = wacc()["wacc"] if w is None else w
    g = s["g"] if g is None else g
    ex = s["exit"] if exit_mult is None else exit_mult
    gw = A["common"]["gordon_weight"] if gw is None else gw
    rows = rows or project(s, tweak)
    L = rows[-1]
    pv = sum(flow(r) / (1 + w) ** t_mid(r["year"]) for r in rows)
    fcf1 = L["nopat"] * (1 + g) * (1 - g / s["ronic"])
    tvg, tvx = fcf1 / (w - g), ex * L["ebitda"]
    end = T_END + 9
    pvg, pvx = tvg / (1 + w) ** (end - 0.5), tvx / (1 + w) ** end
    pvt = gw * pvg + (1 - gw) * pvx
    ev = pv + pvt
    eq = ev + NET_CASH + extra
    # growth the exit multiple implies (same RONIC, end-year)
    lo, hi = -0.05, min(w, s["ronic"]) - 1e-4
    for _ in range(80):
        m = (lo + hi) / 2
        v = L["nopat"] * (1 + m) * (1 - m / s["ronic"]) / (w - m)
        lo, hi = (m, hi) if v < tvx else (lo, m)
    return dict(wacc=w, pv=pv, tvg=tvg, tvx=tvx, pvg=pvg, pvx=pvx, pvt=pvt, ev=ev, equity=eq, fv=per_share(eq, base),
                fv_g=per_share(pv + pvg + NET_CASH + extra, base), fv_x=per_share(pv + pvx + NET_CASH + extra, base),
                tv_share=pvt / ev, g=g, exit=ex, tvg_ebitda=tvg / L["ebitda"], tvg_nopat=tvg / L["nopat"],
                tvx_nopat=tvx / L["nopat"], g_implied_exit=m, reinvest=g / s["ronic"], fcf1=fcf1, dil=dilution(per_share(eq, base)))


def solve(fn, target, lo, hi):
    up = fn(hi) > fn(lo)
    for _ in range(100):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if (fn(m) < target) == up else (lo, m)
    return (lo + hi) / 2


if __name__ == "__main__":
    print("WACC", {k: round(v, 5) for k, v in wacc().items()}, "net cash", round(NET_CASH, 1), "ACV cost", ACV_COST)
    pw = 0
    for n, s in A["scenarios"].items():
        R, d = project(s), dcf(s)
        pw += A["prob"][n] * d["fv"]
        print("\n", n, {k: round(v, 4) for k, v in d.items()})
        print("  y   rev    g     usop%  in%  acv%  ebita  m    gaap  nopat fcff capex reinv")
        for r in R:
            print(r["year"], *(round(x, 3) for x in (r["rev"], r["growth"], r["us_op"] / r["us_rev"], r["in_op"] / r["in_rev"], r["acv_op"] / r["acv"], r["ebita"], r["margin"], r["gaap_op"], r["nopat"], r["fcff"], r["capex"], r["reinvest"])))
        print("  RONIC FY28-36", (R[-1]["nopat"] - R[0]["nopat"]) / sum(r["reinvest"] for r in R[:-1]),
              "IRR@price", solve(lambda w: dcf(s, w=w)["fv"], PRICE, 0.045, 0.2), "FV@9%", dcf(s, w=0.09)["fv"], "Gordon-only IRR", solve(lambda w: dcf(s, w=w, gw=1)["fv"], PRICE, 0.045, 0.2))
    print("PW", pw)
