#!/usr/bin/env python3
"""Builds every table in ic_memo.md from ic_model.py, then the memo itself and the Excel workbook.

    python3 coverage/CPRT/ic_tables.py            writes ic_numbers.json, ic_memo.md and ic_model.xlsx
    python3 coverage/CPRT/ic_tables.py --show     prints the tables only
ic_memo.tmpl.md holds the text; {{NAME}} is replaced by the table or number of that name. Research only, not advice.
"""
import json
import math
import re
import statistics as st
import sys
from statistics import NormalDist

import ic_model as m
from ic_model import A, HIST, PRICE, YEARS, dcf, dilution, per_share, project, solve, t_mid, wacc

S = A["scenarios"]
P = A["prob"]
W = wacc()["wacc"]
N = NormalDist().cdf
OUT, NUM = {}, {}


def tbl(head, rows):
    return "\n".join(["| " + " | ".join(head) + " |", "|" + "---|" * len(head)] + ["| " + " | ".join(str(x) for x in r) + " |" for r in rows])


n0 = lambda x: f"{x:,.0f}"  # noqa: E731
n1 = lambda x: f"{x:,.1f}"  # noqa: E731
d2 = lambda x: f"${x:,.2f}"  # noqa: E731
p1 = lambda x: f"{x * 100:.1f}%"  # noqa: E731
p0 = lambda x: f"{x * 100:.0f}%"  # noqa: E731
xx = lambda x: f"{x:.1f}x"  # noqa: E731

R = {k: project(s) for k, s in S.items()}
D = {k: dcf(s) for k, s in S.items()}
PW = sum(P[k] * D[k]["fv"] for k in S)
FV = {k: D[k]["fv"] for k in S}
NUM.update(PW=PW, Bear=FV["Bear"], Base=FV["Base"], Bull=FV["Bull"], WACC=W, NET_CASH=m.NET_CASH)

# ---------------------------------------------------------------- Table 1A
ic = {y: h[10] + h[11] - h[12] - h[13] for y, h in HIST.items()}
nop = {y: h[1] * (1 - h[9] / h[8]) for y, h in HIST.items()}
rows, prev = [], 1268.449
for y, h in HIST.items():
    gp = h[1] + h[16] + h[17]
    fcf = h[4] - h[5]
    roic = nop[y] / ((ic[y] + ic[y - 1]) / 2) if y - 1 in ic else None
    ron = (nop[y] - nop[y - 3]) / (ic[y] - ic[y - 3]) if y - 3 in ic else None
    rows.append([f"FY{y}", n0(h[0]), p1(h[0] / prev - 1), f"{h[14] / h[0] * 100:.0f} / {h[15] / h[0] * 100:.0f}", p1(gp / h[0]), p1(h[1] / h[0]),
                 p1(h[2] / h[0]), n0(h[4]), n0(h[5]), n0(fcf), p0(fcf / h[2]), n1(h[3]), n0(nop[y]), n0(ic[y]), p1(roic) if roic else "n/a", p1(ron) if ron else "n/a"])
    prev = h[0]
    NUM[f"roic{y}"], NUM[f"ronic{y}"] = roic, ron
OUT["T1A"] = tbl(["Year", "Revenue", "Growth", "Service / vehicle %", "Gross margin", "Op margin", "Net margin", "OCF", "Capex", "FCF", "FCF / NI", "Diluted shares (M)", "NOPAT", "Invested capital", "ROIC", "RONIAC (3-yr)"], rows)
NUM["ronic_9y"] = (nop[2026] - nop[2017]) / (ic[2026] - ic[2017])

# ---------------------------------------------------------------- Table 1B
q = [("Revenue", 1210.944, 1155.030), ("  Service", 1020.882, 991.845), ("  Vehicle sales", 190.062, 163.185), ("Facility operations", 531.266, 476.489),
     ("Cost of vehicle sales", 177.712, 141.543), ("Gross profit", 501.966, 536.998), ("G&A", 137.542, 106.304), ("Operating income", 364.424, 430.694),
     ("Net income to Copart", 326.992, 403.714), ("Diluted EPS ($)", 0.35, 0.41), ("Operating cash flow", 428.055, 535.253), ("Capex", 89.481, 108.042),
     ("US revenue", 977.033, 952.614), ("US facility operations", 442.611, 398.485), ("US G&A", 118.944, 89.198), ("US operating income", 303.643, 374.972),
     ("International revenue", 233.911, 202.416), ("International facility operations", 88.655, 78.004), ("International operating income", 60.781, 55.722)]
r1 = [[a, f"{b:,.2f}" if "EPS" in a else n1(b), f"{c:,.2f}" if "EPS" in a else n1(c), p1(b / c - 1)] for a, b, c in q]
for lab, b, c in (("Group operating margin", 364.424 / 1210.944, 430.694 / 1155.030), ("US operating margin", 303.643 / 977.033, 374.972 / 952.614),
                  ("US margin without ACV and its one-time costs", 321.8 / 945.2, 374.972 / 952.614), ("International operating margin", 60.781 / 233.911, 55.722 / 202.416),
                  ("US margin on vehicles bought and resold", 1 - 111.835 / 113.571, 1 - 89.959 / 97.080), ("International margin on vehicles", 1 - 65.877 / 76.491, 1 - 51.584 / 66.105)):
    r1.append([lab, p1(b), p1(c), f"{(b - c) * 1e4:+,.0f} bps"])
OUT["T1B"] = tbl(["$M", "Q1 FY27", "Q1 FY26", "Change"], r1)
us26, in26 = m.US26, m.IN26
OUT["TSEG"] = tbl(["FY2026, $M", "United States", "International", "Total"], [
    ["Service revenue", n1(us26["service"]), n1(in26["service"]), n1(us26["service"] + in26["service"])],
    ["Vehicle sales", n1(us26["vehicle"]), n1(in26["vehicle"]), n1(us26["vehicle"] + in26["vehicle"])],
    ["Vehicle share of revenue"] + [p1(a["vehicle"] / (a["service"] + a["vehicle"])) for a in (us26, in26)] + [p1(696.689 / 4666.209)],
    ["Gross margin on vehicle sales"] + [p1(1 - a["covs"] / a["vehicle"]) for a in (us26, in26)] + [p1(1 - 616.463 / 696.689)],
    ["Service revenue less facility cost, % of service"] + [p1(1 - a["fac"] / a["service"]) for a in (us26, in26)] + [p1(1 - 1965.888 / 3969.520)],
    ["Operating income", n1(us26["op"]), n1(in26["op"]), n1(1652.590)],
    ["Operating margin"] + [p1(a["op"] / (a["service"] + a["vehicle"])) for a in (us26, in26)] + [p1(1652.590 / 4666.209)]])

# ---------------------------------------------------------------- bridge
OUT["BRIDGE"] = tbl(["$M", "Oct 31, 2026", "Buybacks Nov 1 - Dec 8", "Term loan Dec 18", "Other claims", "Pro forma Dec 28"], [
    ["Cash incl. restricted + T-bills", n1(m.CASH + m.TBILLS), n1(-m.BUYBACK_POST), n1(1750), "", n1(m.CASH + m.TBILLS - m.BUYBACK_POST + 1750)],
    ["Debt", "0.0", "", n1(-1750), "", n1(-1750)],
    ["Buyback excise tax payable [DERIVED]", "", "", "", n1(-m.EXCISE), n1(-m.EXCISE)],
    ["Minority interest (Purple Wave)", "", "", "", n1(-m.NCI), n1(-m.NCI)],
    ["**Net cash for the bridge**", n1(m.CASH + m.TBILLS), n1(-m.BUYBACK_POST), "0.0", n1(-m.EXCISE - m.NCI), "**" + n1(m.NET_CASH) + "**"],
    ["Shares outstanding (M)", "901.785", "-36.776", "", "+7.253 unexplained", "**872.262**"]])
eqd = PRICE * (m.COVER_SHARES + dilution(PRICE))
EV = eqd - m.NET_CASH
NUM.update(mcap_basic=PRICE * m.COVER_SHARES, mcap_diluted=eqd, EV=EV, dil_sh=m.COVER_SHARES + dilution(PRICE))
OUT["EV"] = tbl(["Current enterprise value", "$M"], [["Basic market value: $34.14 x 872.262M", n1(PRICE * m.COVER_SHARES)], [f"Dilution at $34.14: {dilution(PRICE):.2f}M shares", n1(PRICE * dilution(PRICE))], ["Diluted equity value", n1(eqd)], ["Less net cash", n1(-m.NET_CASH)], ["**Enterprise value**", "**" + n1(EV) + "**"]])

# ---------------------------------------------------------------- CEO option
rows = []
for lab, px in (("Price today", PRICE), ("Base DCF value", FV["Base"]), ("Bull DCF value", FV["Bull"]), ("Double today's price", 2 * PRICE)):
    parts = [n * max(0, 1 - k / px) for n, k in m.CEO]
    tot = sum(parts)
    base = m.COVER_SHARES + dilution(px, ceo=False)
    rows.append([f"{lab}, {d2(px)}"] + [f"{a:.2f}" for a in parts] + [f"{tot:.2f}", f"{tot / base * 100:.2f}%", d2(px * tot / (base + tot))])
OUT["CEO"] = tbl(["Share price", "$26.27 tranche", "$34.94", "$43.61", "$52.54", "Net new shares (M)", "Dilution", "Cost per share"], rows)


def bs(s, k, t, r, v):
    a = (math.log(s / k) + (r + v * v / 2) * t) / (v * math.sqrt(t))
    return s * N(a) - k * math.exp(-r * t) * N(a - v * math.sqrt(t))


bsv = sum(n * bs(PRICE, k, 9.8, 0.0504, 0.30) for n, k in m.CEO)
NUM.update(ceo_bs=bsv, ceo_bs_ps=bsv / m.COVER_SHARES, ceo_max_dil=20 / m.COVER_SHARES)

# ---------------------------------------------------------------- ACV
base, na = S["Base"], {"no_acv": True}
acvval = {}
for k, s in S.items():
    a, b = dcf(s), dcf(s, tweak=na)
    acvval[k] = (a["ev"] - b["ev"], s)
cost = m.ACV_COST
rows = []
for k in S:
    r28, r31, r36 = R[k][1], R[k][4], R[k][9]
    rows.append([k, n0(r28["acv"]), p1(r28["acv_op"] / r28["acv"]), p1(r28["acv_op"] * .79 / cost), p1(r31["acv_op"] * .79 / cost), p1(r36["acv_op"] * .79 / cost), n0(acvval[k][0]), n0(acvval[k][0] - cost), d2((acvval[k][0] - cost) / NUM["dil_sh"])])
    NUM["acv_val_" + k] = acvval[k][0]
OUT["ACV"] = tbl(["Case", "FY28 revenue", "FY28 margin", "Return on cost FY28", "FY31", "FY36", "Value today", "Value less cost 1,954", "Per share"], rows)
forgone = cost * 0.0446
NUM.update(acv_forgone=forgone, acv_be_gaap=(forgone + 74.15) / R["Base"][1]["acv"], acv_be_cash=forgone / R["Base"][1]["acv"],
           acv_eps_28=(R["Base"][1]["acv_op"] - 74.15 - forgone) * .79 / NUM["dil_sh"])
pf_ic = 8748.164 + 15.419 - m.CASH - m.TBILLS
NUM.update(pf_ic=pf_ic, pf_roic=R["Base"][0]["nopat"] / pf_ic)

# ---------------------------------------------------------------- Base table and DCF
def fcff_table(k):
    rr = R[k]
    H = ["$M"] + [f"FY{y}E" for y in YEARS]
    L = [("US insurance service", "ins"), ("US non-insurance service (Blue Car, dealer, Purple Wave)", "non"), ("US vehicle sales", "usv"), ("International", "in_rev"), ("ACV", "acv"), ("**Revenue**", "rev")]
    o = [[a] + [n0(r[c]) for r in rr] for a, c in L]
    o.append(["Growth"] + [p1(r["growth"]) for r in rr])
    o += [["US EBITA (without ACV)"] + [n0(r["us_op"]) for r in rr], ["  margin"] + [p1(r["us_op"] / r["us_rev"]) for r in rr],
          ["International EBITA"] + [n0(r["in_op"]) for r in rr], ["  margin"] + [p1(r["in_op"] / r["in_rev"]) for r in rr],
          ["ACV EBITA"] + [n0(r["acv_op"]) for r in rr], ["  margin"] + [p1(r["acv_op"] / r["acv"]) for r in rr],
          ["**EBITA after stock pay**"] + [n0(r["ebita"]) for r in rr], ["  margin"] + [p1(r["margin"]) for r in rr],
          ["Tax at 21%"] + [n0(-r["tax"]) for r in rr], ["**NOPAT**"] + [n0(r["nopat"]) for r in rr], ["+ D&A (without ACV intangibles)"] + [n0(r["da"]) for r in rr],
          ["- Capex"] + [n0(-r["capex"]) for r in rr], ["- Working capital"] + [n0(-r["dnwc"]) for r in rr], ["- ACV Capital loan growth"] + [n0(-r["dfin"]) for r in rr],
          ["**FCFF**"] + [n0(r["fcff"]) for r in rr], ["Counted in the DCF"] + [n0(m.flow(r)) for r in rr], ["Years to midpoint"] + [f"{t_mid(r['year']):.2f}" for r in rr],
          ["Discount factor"] + [f"{(1 + W) ** -t_mid(r['year']):.4f}" for r in rr], ["Present value"] + [n0(m.flow(r) * (1 + W) ** -t_mid(r["year"])) for r in rr],
          ["Reported-style operating income (GAAP basis)"] + [n0(r["gaap_op"]) for r in rr]]
    return tbl(H, o)


OUT["FCFF_BASE"] = fcff_table("Base")
OUT["SCEN"] = tbl(["Case", "FY28E", "FY31E", "FY36E", "Revenue CAGR FY26-36", "FY31 margin", "FY36 margin", "FY36 US margin", "FY36 NOPAT", "New-capital return FY28-36"],
                  [[k, n0(R[k][1]["rev"]), n0(R[k][4]["rev"]), n0(R[k][9]["rev"]), p1((R[k][9]["rev"] / 4666.209) ** .1 - 1), p1(R[k][4]["margin"]), p1(R[k][9]["margin"]), p1(R[k][9]["us_op"] / R[k][9]["us_rev"]), n0(R[k][9]["nopat"]),
                    p0((R[k][9]["nopat"] - R[k][0]["nopat"]) / sum(r["reinvest"] for r in R[k][:-1]))] for k in S])
cols = list(S)
def row(lab, f): return [lab] + [f(D[k], k) for k in cols]
OUT["DCF"] = tbl(["$M"] + cols, [
    row("Probability", lambda d, k: p0(P[k])), row("PV of ten years of FCFF", lambda d, k: n0(d["pv"])),
    row("Terminal growth g / return on new capital", lambda d, k: f"{d['g'] * 100:.1f}% / {S[k]['ronic'] * 100:.0f}%"), row("Reinvestment g / RONIC", lambda d, k: p1(d["reinvest"])),
    row("Terminal value, growth method", lambda d, k: n0(d["tvg"])), row("Terminal value, exit multiple", lambda d, k: f"{n0(d['tvx'])} ({d['exit']:.1f}x EBITDA)"),
    row("PV of terminal value (half each)", lambda d, k: n0(d["pvt"])), row("**Enterprise value**", lambda d, k: n0(d["ev"])), row("+ Net cash", lambda d, k: n0(m.NET_CASH)),
    row("**Equity value**", lambda d, k: n0(d["equity"])), row("Shares outstanding (M)", lambda d, k: "872.3"), row("+ Dilution at this value, CEO tranches included (M)", lambda d, k: f"{d['dil']:.1f}"),
    row("**Value per share**", lambda d, k: "**" + d2(d["fv"]) + "**"), row("  growth method alone", lambda d, k: d2(d["fv_g"])), row("  exit multiple alone", lambda d, k: d2(d["fv_x"])),
    row("Margin of safety, (value - price) / value", lambda d, k: p1(1 - PRICE / d["fv"])), row("Return a year at $34.14 if this case comes true", lambda d, k: p1(solve(lambda w: dcf(S[k], w=w)["fv"], PRICE, .042, .2)))])
OUT["TVCHECK"] = tbl(["Check"] + cols, [
    row("Terminal value share of EV (flag above 70%)", lambda d, k: p1(d["tv_share"])), row("Growth method implies EV/EBITDA", lambda d, k: xx(d["tvg_ebitda"])), row("Growth method implies EV/NOPAT", lambda d, k: xx(d["tvg_nopat"])),
    row("Exit multiple implies EV/NOPAT", lambda d, k: xx(d["tvx_nopat"])), row("Growth forever the exit multiple needs (ceiling 4.5%)", lambda d, k: p1(d["g_implied_exit"]))])
irr = {k: solve(lambda w: dcf(S[k], w=w)["fv"], PRICE, .042, .2) for k in S}
pw_at = lambda w: sum(P[k] * dcf(S[k], w=w)["fv"] for k in S)  # noqa: E731
NUM.update(irr_pw=solve(pw_at, PRICE, .042, .2), pw_at9=pw_at(.09), pw_at11=pw_at(.11), pw_at12=pw_at(.12), base_at9=dcf(base, w=.09)["fv"], **{f"irr_{k}": v for k, v in irr.items()})
NUM["bear_loss"] = FV["Bear"] / PRICE - 1
OUT["ENTRY"] = tbl(["Price", "Weighted return a year", "Base case", "Bear case", "Loss to the Bear value"], [
    [d2(x), p1(solve(pw_at, x, .042, .25))] + [p1(solve(lambda w: dcf(S[k], w=w)["fv"], x, .042, .3)) for k in ("Base", "Bear")] + [p0(FV["Bear"] / x - 1)] for x in (PRICE, 30, 27, 25, 23.5)])

# ---------------------------------------------------------------- reverse DCF
def rev_rows(cagr, mT, k="Base"):
    """Revenue from FY27E grows at one rate; margin runs in a straight line from FY27E to mT; Base capital needs."""
    b = R["Base"]
    rows, prev = [], b[0]["rev"]
    for i, r in enumerate(b):
        rev = b[0]["rev"] * (1 + cagr) ** i
        mg = b[0]["margin"] + (mT - b[0]["margin"]) * i / 9
        nopat = rev * mg * .79
        re = r["reinvest"] / r["rev"] * rev
        rows.append(dict(year=r["year"], rev=rev, nopat=nopat, fcff=nopat - re, ebitda=rev * (mg + r["da"] / r["rev"])))
    return rows


bc = (R["Base"][9]["rev"] / R["Base"][0]["rev"]) ** (1 / 9) - 1
bm = R["Base"][9]["margin"]
f = lambda c, mt: dcf(base, rows=rev_rows(c, mt))["fv"]  # noqa: E731
rc = solve(lambda c: f(c, bm), PRICE, 0, .25)
rm = solve(lambda q_: f(bc, q_), PRICE, .1, .7)
rcflat = solve(lambda c: f(c, R["Base"][0]["margin"]), PRICE, 0, .3)
fc = lambda rr: (rr[9]["fcff"] / rr[0]["fcff"]) ** (1 / 9) - 1  # noqa: E731
OUT["REV"] = tbl(["At $34.14 and " + p1(W) + ", the market needs", "Solved", "Base case", "History"], [
    ["Revenue growth FY27E-36E, with Base margin " + p1(bm) + " in FY36", p1(rc), p1(bc), "13.9% FY17-26; 6.4% FY23-26"],
    ["Revenue growth, if the margin never recovers from " + p1(R["Base"][0]["margin"]), p1(rcflat), p1(bc), "same"],
    ["FY36 operating margin, with Base growth of " + p1(bc), p1(rm), p1(bm), "peak 42.2% FY21, 35.4% FY26 (before ACV)"],
    ["FCFF growth FY27E-36E (first row's path)", p1(fc(rev_rows(rc, bm))), p1(fc(R["Base"])), "16.5% FY17-26 (reported FCF)"]])
NUM.update(rev_cagr=rc, rev_margin=rm, rev_cagr_flat=rcflat, base_cagr=bc)

# ---------------------------------------------------------------- SOTP
r27 = R["Base"][0]
def sotp(mu, mi, macv): return r27["us_op"] * mu, r27["in_op"] * mi, macv
cases = {"Low": (14.0, 13.0, acvval["Bear"][0]), "Mid": (17.0, 17.0, acvval["Base"][0]), "High": (20.0, 21.0, cost)}
so = {k: sotp(*v) for k, v in cases.items()}
sv = {k: per_share(sum(v) + m.NET_CASH) for k, v in so.items()}
hdr = ["$M", "Low", "Mid", "High"]
OUT["SOTP"] = tbl(hdr, [["US salvage, Blue Car and Purple Wave: FY27E EBITA " + n0(r27["us_op"])] + [f"{n0(so[k][0])} ({cases[k][0]:.0f}x)" for k in so],
                        ["International: FY27E EBITA " + n0(r27["in_op"])] + [f"{n0(so[k][1])} ({cases[k][1]:.0f}x)" for k in so],
                        ["ACV"] + [n0(so[k][2]) + s for k, s in zip(so, (" (Bear DCF)", " (Base DCF)", " (cost)"))],
                        ["Corporate overhead and stock pay"] + ["inside segment G&A"] * 3, ["Net cash"] + [n0(m.NET_CASH)] * 3,
                        ["Equity value"] + [n0(sum(so[k]) + m.NET_CASH) for k in so], ["**Per share**"] + ["**" + d2(sv[k]) + "**" for k in so]])
OUT["LAND"] = tbl(["21,000 acres (proxy) at", "Value $M", "Per share", "Share of price"], [[lab, n0(21000 * v / 1000), d2(21 * v / NUM["dil_sh"]), p0(21 * v / NUM["dil_sh"] / PRICE)] for lab, v in
    (("$119K an acre: land at book, FY26 [DERIVED]", 119.1), ("$250K an acre: low replacement cost [ESTIMATE]", 250), ("$400K an acre: high replacement cost [ESTIMATE]", 400))])

# ---------------------------------------------------------------- IRR matrix
def path(k, start=PRICE, g_px=.08):
    """Unlevered owner earnings = NOPAT (stock pay expensed); maintenance capex = D&A. FCFF buys back shares at a
    price that rises 8% a year; the term loan is spent on buybacks in FY27 and stays outstanding, interest paid."""
    sh, nc, o = m.COVER_SHARES + dilution(start), m.NET_CASH, []
    for r in R[k][:5]:
        px = start * (1 + g_px) ** t_mid(r["year"])
        cash = m.flow(r) + (1750 if r["year"] == 2027 else 0)
        intr = (nc * .0446 if r["year"] == 2027 else 1070 * .0446 - 1750 * .0557) * .79 * (0.75 if r["year"] == 2027 else 1)
        sh -= (cash + intr) / px
        o.append(dict(year=r["year"], oe=r["nopat"], sh=sh, ps=r["nopat"] / sh))
    return o, nc - 1750


hz = m.T_END + 4
mults = (15, 18, 21, 24, 27)
rows, oer = [], []
for k in S:
    o, nd = path(k)
    vals = [((mu * o[-1]["oe"] + nd) / o[-1]["sh"]) for mu in mults]
    rows.append([k, d2(o[-1]["ps"])] + [f"{(v / PRICE) ** (1 / hz) * 100 - 100:.1f}% ({d2(v)})" for v in vals])
    NUM["irr5_" + k] = [(v / PRICE) ** (1 / hz) - 1 for v in vals]
    oer.append([k] + [f"{n0(x['oe'])} / {x['sh']:.0f} / {d2(x['ps'])}" for x in o])
OUT["IRR"] = tbl(["Case", "FY31E owner earnings a share"] + [f"{q_}x" for q_ in mults], rows)
OUT["OE"] = tbl(["Case: owner earnings $M / shares M / per share"] + [f"FY{y}E" for y in YEARS[:5]], oer)
ex = {"Bear": 15, "Base": 18, "Bull": 21}
NUM["irr5_exp"] = (sum(P[k] * (1 + NUM["irr5_" + k][mults.index(ex[k])]) ** hz for k in S)) ** (1 / hz) - 1
def coherent(k):
    """EV / owner earnings at July 31, 2031 that the case's own DCF supports."""
    d, t0 = D[k], m.T_END + 4
    ev31 = sum(r["fcff"] / (1 + W) ** (t_mid(r["year"]) - t0) for r in R[k][5:]) + .5 * d["tvg"] / (1 + W) ** (m.T_END + 8.5 - t0) + .5 * d["tvx"] / (1 + W) ** 5
    return ev31 / R[k][4]["nopat"]


NUM.update({"coh_" + k: coherent(k) for k in S})
NUM["ev_nopat_now"] = EV / nop[2026]
o_, nd_ = path("Base")
NUM["mult_for_9"] = (PRICE * 1.09 ** hz * o_[-1]["sh"] - nd_) / o_[-1]["oe"]
OUT["OEHIST"] = tbl(["$M", "FY2024", "FY2025", "FY2026"], [["NOPAT at the actual tax rate"] + [n0(nop[y]) for y in (2024, 2025, 2026)], ["+ D&A"] + [n0(HIST[y][6]) for y in (2024, 2025, 2026)],
    ["- Maintenance capex = D&A [ESTIMATE]"] + [n0(-HIST[y][6]) for y in (2024, 2025, 2026)], ["**Owner earnings (stock pay already expensed)**"] + [n0(nop[y]) for y in (2024, 2025, 2026)],
    ["Growth capex [DERIVED]"] + [n0(HIST[y][5] - HIST[y][6]) for y in (2024, 2025, 2026)], ["Per diluted share"] + [d2(nop[y] / HIST[y][3]) for y in (2024, 2025, 2026)]])
NUM["oe_yield"] = nop[2026] / EV

# ---------------------------------------------------------------- relative
peers = {"RB Global (RBA)": (3.82, 14.18, .1663, 34.13, 3.74, .0613, .1773), "OPENLANE (OPLN)": (2.21, 13.70, .1189, 22.43, 8.57, .1153, .0854), "CarMax (KMX)": (.89, 29.73, .0168, 27.28, 4.45, .0130, .0231),
         "Verisk (VRSK)": (9.95, 19.01, .4391, 31.46, 3.98, .2683, .0643), "Cintas (CTAS)": (8.03, 28.87, .2336, 44.12, 2.24, .2773, .0874), "O'Reilly (ORLY)": (4.18, 18.47, .1977, 26.54, 2.92, .3817, .0671)}
rev_pf, op_ttm = 5491.6, 1586.320
ebitda_pf = 1586.320 + .881 - 56.847 + 236.116 + 46.8
ni_ttm = 1484.270 - 403.714 + 326.992
# The cash that earned 169.9 of interest in the last 12 months is mostly spent: earnings with today's net cash and ACV.
ni_pf = ni_ttm - 169.928 * .803 + m.NET_CASH * .0446 * .803 + (-56.847 + .881) * .79
eps_ttm = ni_pf / NUM["dil_sh"]
NUM.update(ni_ttm=ni_ttm, ni_pf=ni_pf, eps_pf=eps_ttm, pe_rep=PRICE * m.COVER_SHARES / ni_ttm)
rows = [["**Copart** (own math, ACV included)", xx(EV / rev_pf), xx(EV / ebitda_pf), xx(EV / (op_ttm + .881 - 56.847)), xx(PRICE / eps_ttm), xx(eqd / 1178.492), p1((op_ttm - 55.966) / rev_pf), p1(NUM["roic2026"]), "6.4%"]]
for k, v in peers.items():
    rows.append([k, xx(v[0]), xx(v[1]), xx(v[0] / v[2]) if "KMX" not in k else "n/m", xx(v[3]), xx(100 / v[4]), p1(v[2]), p1(v[5]), p1(v[6])])
OUT["PEERS"] = tbl(["Company", "EV/Sales", "EV/EBITDA", "EV/EBIT", "P/E", "P/FCF", "Op margin", "ROIC", "3-yr sales growth"], rows)
direct, comp = ("RB Global (RBA)", "OPENLANE (OPLN)"), ("Verisk (VRSK)", "Cintas (CTAS)", "O'Reilly (ORLY)")
def px_eb(mu): return per_share(mu * ebitda_pf + m.NET_CASH)
rel = {"Direct auction peers, EV/EBITDA 13.9x": px_eb(13.94), "Quality compounders, median EV/EBITDA 19.0x": px_eb(19.01), "Direct auction peers, P/E 28.3x": 28.28 * eps_ttm, "All five peers, median P/FCF 26.7x": 26.74 * 1178.492 / NUM["dil_sh"]}
OUT["REL"] = tbl(["Peer multiple applied to Copart's last 12 months", "Value per share"], [[k, d2(v)] for k, v in rel.items()])
NUM.update(ev_ebitda=EV / ebitda_pf, pe=PRICE / eps_ttm, rel_lo=min(rel.values()), rel_hi=max(rel.values()), rel_mid=st.median(rel.values()), ebitda_pf=ebitda_pf)
PE = [19.30, 18.18, 19.73, 25.11, 26.12, 28.25, 39.89, 38.48, 35.61, 36.99, 37.65, 34.06, 31.55, 34.18, 32.69, 29.34, 27.97, 24.95, 28.11, 36.96, 37.20, 34.84, 36.73, 38.18, 31.26, 27.36, 32.34, 27.61, 30.13, 28.10, 23.79, 25.20, 32.12, 31.34, 29.90, 27.57, 18.40, 17.43, 16.62]
EE = [14.48, 13.68, 14.58, 18.34, 18.79, 21.48, 30.49, 28.62, 25.73, 27.76, 28.64, 25.61, 22.62, 25.13, 22.66, 19.73, 19.24, 17.50, 20.99, 26.77, 27.17, 24.96, 25.19, 26.74, 23.76, 21.05, 26.54, 22.68, 22.51, 20.93, 16.65, 16.56, 20.43, 19.30, 18.06, 16.25, 14.81, 14.61, 14.19]
FY_ = [4.34, 4.70, 4.37, 3.60, 3.39, 2.81, 2.00, 1.82, 2.00, 1.91, 1.62, 1.85, 2.16, 2.00, 2.31, 2.49, 2.75, 2.81, 2.31, 1.80, 1.52, 1.90, 1.85, 1.37, 1.49, 1.28, .64, 1.60, 1.53, 1.58, 2.18, 2.10, 1.84, 2.48, 3.25, 4.00, 4.41, 4.46, 3.32]
pf = [100 / x for x in FY_]
cur = (NUM["pe_rep"], EV / ebitda_pf, eqd / 1178.492)
rows = []
for lab, h, c in zip(("P/E", "EV/EBITDA", "P/FCF"), (PE, EE, pf), cur):
    # five years = the latest 20 quarter-ends of the series, less the removed October 2022 point (index 16)
    five = h[:19]
    rows.append([lab, xx(c), xx(min(h)), xx(st.median(five)), xx(st.median(h)), xx(max(h)), p0(sum(x < c for x in five) / len(five)), p0(sum(x < c for x in h) / len(h))])
OUT["REGIME"] = tbl(["Trailing multiple", "Now, $34.14", "10-yr low", "5-yr median", "10-yr median", "10-yr high", "5-yr percentile", "10-yr percentile"], rows)

# ---------------------------------------------------------------- sensitivities
gs = (.02, .025, .03, .035, .04)
ws = (-.01, -.005, 0, .005, .01)
OUT["S1"] = tbl(["WACC \\ terminal growth"] + [p1(g) for g in gs], [[p1(W + w)] + [d2(dcf(base, w=W + w, g=g, gw=1)["fv"]) for g in gs] for w in ws])
OUT["S1B"] = tbl(["WACC \\ terminal growth"] + [p1(g) for g in gs], [[p1(W + w)] + [d2(dcf(base, w=W + w, g=g)["fv"]) for g in gs] for w in ws])
cg, mg = (.02, .04, .06, .08, .10), (.28, .31, .34, .37, .40)
OUT["S2"] = tbl(["Revenue growth FY27-36 \\ FY36 margin"] + [p0(x) for x in mg], [[p0(c)] + [d2(f(c, x)) for x in mg] for c in cg])

yrs = range(2028, 2033)
def freq(total, el): return {"ins_units": {y: (1 - total * el) ** (1 / 5) - 1 for y in yrs}}
sh1 = dict(ins_units={2028: -.12}, elasticity=.5)
shock = {}
shock["1. A second top-5 US insurer leaves (-12% of US insurance units in FY28, half the site cost stays) [ASSUMPTION]"] = dcf(base, tweak=sh1)["fv"]
shock["2. ACV fails: no value after FY27, 25% loss on dealer loans, $150M wind-down [ASSUMPTION]"] = dcf(base, tweak=dict(no_acv=True), extra=-225.5 * .25 - 150)["fv"]
shock["3a. 15% fewer US collisions over FY28-32, 40% offset by more total losses"] = dcf(base, tweak=freq(.15, .6))["fv"]
shock["3b. The same with no offset at all"] = dcf(base, tweak=freq(.15, 1.0))["fv"]
allt = dict(no_acv=True, ins_units={**{y: (1 - .15) ** (1 / 5) - 1 for y in yrs}}, elasticity=.6)
allt["ins_units"][2028] -= .12
shock["All three together (3b)"] = dcf(base, tweak=allt, extra=-206.4)["fv"]
OUT["SHOCK"] = tbl(["Shock to the Base case", "Value per share", "Change", "vs $34.14"], [["Base case, no shock", d2(FV["Base"]), "", p0(FV["Base"] / PRICE - 1)]] + [[k, d2(v), p1(v / FV["Base"] - 1), p0(v / PRICE - 1)] for k, v in shock.items()])
NUM["shock"] = shock

# ADAS elasticity: extra yearly decline in collision frequency for all of FY28-36
rows = []
for e in (.4, .6, 1.0):
    rows.append([f"{e:.1f}"] + [d2(dcf(base, tweak={"ins_units": {y: -x * e for y in range(2028, 2037)}})["fv"]) for x in (.01, .02, .03)])
OUT["ADAS"] = tbl(["Net elasticity: % of units lost per 1% fewer crashes", "1 point a year faster", "2 points", "3 points"], rows)
dec = {"Bear": (.005, -.020, .0125, -.0025), "Base": (.007, -.012, .0225, 0.0), "Bull": (.008, -.008, .0275, .0075)}
OUT["UNITS"] = tbl(["US insurance units, average a year FY28-36", "Miles driven", "Crash frequency (ADAS, AVs)", "Total loss frequency", "Share", "Units", "TLF in 2036, from 23.3%"],
                   [[k] + [f"{x * 100:+.2f}%" for x in v] + [f"{sum(v) * 100:+.2f}%", p1(.233 * (1 + v[2]) ** 9)] for k, v in dec.items()])
for k, v in dec.items():
    a = S[k]["us_ins_units"]
    assert abs(sum(v) - sum(a) / 2) < 1e-9, k

OUT["EPSDROP"] = f"${-NUM['acv_eps_28']:.2f}"
OUT["RONB"] = p0((R["Base"][9]["nopat"] - R["Base"][0]["nopat"]) / sum(r["reinvest"] for r in R["Base"][:-1]))
OUT["PWMOS"] = p1(1 - PRICE / PW)
OUT["ALL3"] = d2(shock["All three together (3b)"])
OUT["B15"] = p1(NUM["irr5_Base"][0])
OUT["ALTFV"] = d2(.15 * FV["Bear"] + .45 * FV["Base"] + .40 * FV["Bull"])
NUM["ACVCOST"] = m.ACV_COST
# ---------------------------------------------------------------- football field
card = json.loads((m.HERE / "fair_value.json").read_text())
fvc = card["fair_value"]
ff = [("DCF, 10 years (Bear / weighted / Bull)", FV["Bear"], PW, FV["Bull"], "35%"), ("Framework 3-year model (P10 / median / P90)", fvc["p10"], fvc["p50"], fvc["p90"], "20%"),
      ("Sum of the parts (Low / Mid / High)", sv["Low"], sv["Mid"], sv["High"], "15%"), ("Owner earnings, 5 years, at the 9% hurdle (Bear 15x / Base 18x / Bull 21x)", *[PRICE * ((1 + NUM["irr5_" + k][mults.index(ex[k])]) / 1.09) ** hz for k in S], "15%"),
      ("Peer multiples (low / median / high)", min(rel.values()), st.median(rel.values()), max(rel.values()), "15%"),
      ("Reverse DCF", None, PRICE, None, "check"), ("Land at replacement cost (floor)", 21 * 250 / NUM["dil_sh"], 21 * 325 / NUM["dil_sh"], 21 * 400 / NUM["dil_sh"], "floor")]
wt = [float(x[4][:-1]) / 100 for x in ff[:5]]
blend = [sum(w * x[i] for w, x in zip(wt, ff[:5])) for i in (1, 2, 3)]
NUM.update(blend_low=blend[0], blend_mid=blend[1], blend_high=blend[2])


def bar(lo, mid, hi):
    s = ["."] * 41
    pos = lambda v: max(0, min(40, round(v / 1.5)))  # noqa: E731
    for i in range(pos(lo), pos(hi) + 1):
        s[i] = "="
    s[pos(PRICE)] = "|"
    s[pos(mid)] = "O"
    return "`" + "".join(s) + "`"


OUT["FF"] = tbl(["Method", "Low", "Middle", "High", "Weight", "$0 to $60 (O = middle, \\| = price)"],
                [[a, d2(b) if b else "", d2(c), d2(d) if d else "", w, (bar(b, c, d) if b else "price by construction").replace("|", "\\|")] for a, b, c, d, w in ff] +
                [["**Blend**", d2(blend[0]), "**" + d2(blend[1]) + "**", d2(blend[2]), "100%", bar(*blend).replace("|", "\\|")]])
W_ = wacc()
OUT["WACC"] = tbl(["Step", "Value", "Source"], [["Risk-free, 10-year Treasury, 2026-12-24", "5.04%", "market data"], ["Beta", "1.00", "[ASSUMPTION]: measured 24-month beta is -0.06 with no explanatory power; vendor 0.97"], ["Equity risk premium", "5.00%", "Kroll, repo config"],
    ["**Cost of equity** = 5.04% + 1.00 x 5.00%", f"{W_['ke'] * 100:.2f}%", "[DERIVED]"], ["Long-term cost of debt = 5.04% + 1.25%", "6.29%", "[ASSUMPTION]; the term loan pays SOFR + 1.00-1.25%"], ["After tax at 21%", f"{W_['kd'] * 100:.2f}%", "[DERIVED]"],
    ["Weights: equity 29,779 / debt 1,750", f"{W_['we'] * 100:.1f}% / {W_['wd'] * 100:.1f}%", "[DERIVED], market values"], ["**WACC**", f"**{W * 100:.2f}%**", "[DERIVED]"]])
OUT["ASSUME"] = tbl(["Input (FY27; then FY28 to FY36)"] + cols, [[lab] + [(f"{S[k][a + '_27'] * 100:.1f}%; " if a + "_27" in S[k] else "") + (f"{S[k][a][0] * 100:.1f}% to {S[k][a][1] * 100:.1f}%" if isinstance(S[k][a], list) else f"{S[k][a] * 100:.1f}%") for k in cols] for lab, a in
    (("US insurance units", "us_ins_units"), ("US insurance revenue per unit", "us_ins_price"), ("US non-insurance units", "us_non_units"), ("US non-insurance revenue per unit", "us_non_price"), ("US facility cost inflation per unit", "infl_us"), ("US G&A growth", "ga_us"),
     ("International units", "intl_units"), ("International revenue per unit", "intl_price"), ("ACV EBITA margin after stock pay", "acv_m"), ("D&A, % of core revenue", "da_core"))] +
    [["ACV revenue FY27, $M; then growth"] + [f"{S[k]['acv_rev_27']}; {S[k]['acv_rev'][0] * 100:.0f}% to {S[k]['acv_rev'][1] * 100:.0f}%" for k in cols],
     ["Capex FY27, $M; then % of revenue"] + [f"{S[k]['capex_27']}; {S[k]['capex'][0] * 100:.1f}% to {S[k]['capex'][1] * 100:.1f}%" for k in cols]])

if __name__ == "__main__":
    (m.HERE / "ic_numbers.json").write_text(json.dumps({"numbers": NUM, "dcf": D, "rows": R, "relative": rel, "sotp": sv}, indent=1, default=float) + "\n")
    if "--show" in sys.argv:
        for k, v in OUT.items():
            print("\n##", k)
            print(v)
        print(json.dumps(NUM, indent=1, default=float))
        sys.exit()
    fmt = {"$": d2, "%": p1, "x": xx, "0": n0, "": lambda v: f"{v:,.2f}"}

    def sub(mo):
        k, _, kind = mo.group(1).partition(":")
        return OUT[k] if not kind and k in OUT else fmt[kind](NUM[k])
    text = re.sub(r"\{\{([^}]+)\}\}", sub, (m.HERE / "ic_memo.tmpl.md").read_text())
    (m.HERE / "ic_memo.md").write_text(text)
    import ic_xlsx
    ic_xlsx.build(OUT)
    print("Wrote ic_numbers.json, ic_memo.md, ic_model.xlsx")
