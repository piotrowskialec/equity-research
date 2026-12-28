"""Excel copy of the IC model with live formulas: change a blue input and the scenario sheets recalculate.

The CEO option makes dilution depend on the answer, so each sheet holds a price guess (pasted from Python) and a
check cell; after changing an input, set the guess to the new value per share until the check is zero.
"""
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill
from openpyxl.utils import get_column_letter as L

import ic_model as m

BLUE, BOLD, HEAD = Font(color="0000FF"), Font(bold=True), PatternFill("solid", fgColor="DDE6F0")


def build(tables, path=None):
    wb = Workbook()
    ws = wb.active
    ws.title = "Inputs"
    k, w = m.A["common"], m.A["wacc"]
    inp = [("Filed and market inputs ($M unless noted)", None), ("Price, 2026-12-24 close", m.PRICE), ("Shares outstanding, Dec 8 (M)", m.COVER_SHARES), ("Cash incl. restricted, Oct 31", m.CASH), ("Treasury bills, Oct 31", m.TBILLS),
           ("Buybacks Nov 1 - Dec 8", m.BUYBACK_POST), ("Term loan drawn Dec 18", m.TERM_LOAN), ("Buyback excise tax", m.EXCISE), ("Minority interest", m.NCI),
           ("Share units (M)", m.RSU), ("Options A (M)", 14.679), ("Options A strike", 26.21), ("Options B (M)", 4.843), ("Options B strike", 23.67),
           ("CEO tranche size (M)", 5.0), ("CEO strike 1", 26.27), ("CEO strike 2", 34.94), ("CEO strike 3", 43.61), ("CEO strike 4", 52.54),
           ("Risk-free", w["rf"]), ("Beta", w["beta"]), ("Equity risk premium", w["erp"]), ("Cost of debt before tax", w["kd_pre"]), ("Tax rate", w["tax"]),
           ("Years to Jul 31, 2027", m.T_END), ("Share of FY27 cash flow still to come", 0.75), ("Working capital, % of new core revenue", k["nwc_pct_drev"]), ("Unit cost elasticity", k["vol_cost_elasticity"]),
           ("ACV Capital loans, Oct 31", k["finrec0"]), ("One-time ACV costs FY27", k["one_time_fy27"]), ("Weight on the growth method", k["gordon_weight"]),
           ("US insurance share of service revenue", k["us_ins_share_of_service"])]
    name = {}
    for i, (a, b) in enumerate(inp, 1):
        ws.cell(i, 1, a)
        if b is not None:
            ws.cell(i, 2, b).font = BLUE
            name[a] = f"Inputs!$B${i}"
    I = lambda s: name[s]  # noqa: E731
    n = len(inp) + 2
    ws.cell(n, 1, "Net cash"); ws.cell(n, 2, "=B4+B5-B6+B7-B7-B8-B9")
    ws.cell(n + 1, 1, "Cost of equity"); ws.cell(n + 1, 2, "=B20+B21*B22")
    ws.cell(n + 2, 1, "Equity weight"); ws.cell(n + 2, 2, "=B2*B3/(B2*B3+B7)")
    ws.cell(n + 3, 1, "WACC"); ws.cell(n + 3, 2, f"=B{n + 2}*B{n + 1}+(1-B{n + 2})*B23*(1-B24)")
    NC, WA = f"Inputs!$B${n}", f"Inputs!$B${n + 3}"
    ws.column_dimensions["A"].width = 46

    for case, s in m.A["scenarios"].items():
        x = wb.create_sheet(case)
        x.column_dimensions["A"].width = 48
        x.cell(1, 1, f"{case} case, $M, fiscal years to July 31").font = BOLD
        for j, y in enumerate([2026] + m.YEARS):
            c = x.cell(1, 2 + j, f"FY{y}" + ("" if y == 2026 else "E")); c.font = BOLD; c.fill = HEAD
        drv = [("US insurance units", "us_ins_units"), ("US insurance revenue per unit", "us_ins_price"), ("US non-insurance units", "us_non_units"), ("US non-insurance revenue per unit", "us_non_price"),
               ("US vehicle sales growth", "us_veh"), ("US margin on vehicles", "us_vgm"), ("US cost inflation per unit", "infl_us"), ("US G&A growth", "ga_us"), ("International units", "intl_units"),
               ("International revenue per unit", "intl_price"), ("International cost inflation", "intl_infl"), ("International vehicle growth", "intl_veh"), ("International margin on vehicles", "intl_vgm"),
               ("International G&A growth", "ga_intl"), ("ACV margin", "acv_m"), ("D&A % of core revenue", "da_core"), ("D&A % of ACV revenue", "da_acv")]
        row = {}
        rr = 2
        for lab, key in drv:
            row[key] = rr
            x.cell(rr, 1, lab)
            for j, y in enumerate(m.YEARS):
                v = s[key + "_27"] if y == 2027 and key + "_27" in s else m.lerp(s[key], y)
                x.cell(rr, 3 + j, v).font = BLUE
            rr += 1
        row["acvg"], row["cx"] = rr, rr + 1
        x.cell(rr, 1, "ACV growth (FY27 = annualized base $M)"); x.cell(rr + 1, 1, "Capex (FY27 $M, then % of revenue)")
        for j, y in enumerate(m.YEARS):
            x.cell(rr, 3 + j, s["acv_rev_27"] / 9.5 * 12 if y == 2027 else m.lerp(s["acv_rev"], y)).font = BLUE
            x.cell(rr + 1, 3 + j, s["capex_27"] if y == 2027 else m.lerp(s["capex"], y)).font = BLUE
        rr += 3
        calc = ["ins", "non", "usv", "usfac", "usga", "usop", "ins_i", "inv", "infac", "inga", "inop", "acv", "acvop", "rev", "ebita", "tax", "nopat", "da", "capex", "nwc", "fin", "fcff", "t", "df", "pv", "ebitda"]
        labs = ["US insurance service", "US non-insurance service", "US vehicle sales", "US facility cost", "US G&A", "US EBITA", "International service", "International vehicle sales", "International facility cost", "International G&A",
                "International EBITA", "ACV revenue", "ACV EBITA", "Revenue", "EBITA after stock pay", "Tax", "NOPAT", "D&A", "Capex", "Working capital", "ACV Capital loan growth", "FCFF", "Years to midpoint", "Discount factor", "Present value", "EBITDA"]
        for a, b in zip(calc, labs):
            row[a] = rr
            x.cell(rr, 1, b)
            rr += 1
        b26 = dict(ins=f"={m.US26['service']}*{I('US insurance share of service revenue')}", non=f"={m.US26['service']}*(1-{I('US insurance share of service revenue')})", usv=m.US26["vehicle"], usfac=m.US26["fac"], usga=m.US26["ga"],
                   ins_i=m.IN26["service"], inv=m.IN26["vehicle"], infac=m.IN26["fac"], inga=m.IN26["ga"])
        for a, v in b26.items():
            x.cell(row[a], 2, v)
        x.cell(row["rev"], 2, f"=B{row['ins']}+B{row['non']}+B{row['usv']}+B{row['ins_i']}+B{row['inv']}")
        for j in range(10):
            c, p = L(3 + j), L(2 + j)
            g = lambda q: f"{c}{row[q]}"  # noqa: E731
            q_ = lambda q: f"{p}{row[q]}"  # noqa: E731
            core = f"({g('rev')}-{g('acv')})"
            corep = q_("rev") if j == 0 else f"({q_('rev')}-{q_('acv')})"
            ann = f"{c}{row['acvg']}" if j == 0 else f"{q_('acv')}*(1+{g('acvg')})" if j > 1 else f"{p}{row['acvg']}*(1+{g('acvg')})"
            fo = {
                "ins": f"={q_('ins')}*(1+{g('us_ins_units')})*(1+{g('us_ins_price')})", "non": f"={q_('non')}*(1+{g('us_non_units')})*(1+{g('us_non_price')})",
                "usv": f"={q_('usv')}*(1+{g('us_veh')})",
                "usfac": f"={q_('usfac')}*(1+({g('ins')}*{g('us_ins_units')}+{g('non')}*{g('us_non_units')})/({g('ins')}+{g('non')})*{I('Unit cost elasticity')}+{g('infl_us')})",
                "usga": f"={q_('usga')}*(1+{g('ga_us')})", "usop": f"={g('ins')}+{g('non')}+{g('usv')}*{g('us_vgm')}-{g('usfac')}-{g('usga')}",
                "ins_i": f"={q_('ins_i')}*(1+{g('intl_units')})*(1+{g('intl_price')})", "inv": f"={q_('inv')}*(1+{g('intl_veh')})",
                "infac": f"={q_('infac')}*(1+{g('intl_units')}*{I('Unit cost elasticity')}+{g('intl_infl')})", "inga": f"={q_('inga')}*(1+{g('ga_intl')})",
                "inop": f"={g('ins_i')}+{g('inv')}*{g('intl_vgm')}-{g('infac')}-{g('inga')}",
                "acv": f"={ann}*9.5/12" if j == 0 else f"={ann}", "acvop": f"={g('acv')}*{g('acv_m')}",
                "rev": f"={g('ins')}+{g('non')}+{g('usv')}+{g('ins_i')}+{g('inv')}+{g('acv')}",
                "ebita": f"={g('usop')}+{g('inop')}+{g('acvop')}" + (f"-{I('One-time ACV costs FY27')}" if j == 0 else ""),
                "tax": f"={g('ebita')}*{I('Tax rate')}", "nopat": f"={g('ebita')}-{g('tax')}", "da": f"={core}*{g('da_core')}+{g('acv')}*{g('da_acv')}",
                "capex": f"={g('cx')}" if j == 0 else f"={g('rev')}*{g('cx')}", "nwc": f"=({core}-{corep})*{I('Working capital, % of new core revenue')}",
                "fin": "=0" if j == 0 else f"={I('ACV Capital loans, Oct 31')}*({g('acv')}-" + (f"{p}{row['acvg']}" if j == 1 else q_("acv")) + f")/$C${row['acvg']}",
                "fcff": f"={g('nopat')}+{g('da')}-{g('capex')}-{g('nwc')}-{g('fin')}", "t": f"={I('Years to Jul 31, 2027')}/2" if j == 0 else f"={I('Years to Jul 31, 2027')}+{j}-0.5",
                "df": f"=1/(1+{WA})^{g('t')}", "pv": f"={g('fcff')}*{g('df')}" + (f"*{I('Share of FY27 cash flow still to come')}" if j == 0 else ""), "ebitda": f"={g('ebita')}+{g('da')}"}
            for a, v in fo.items():
                x.cell(row[a], 3 + j, v)
        rr += 1
        d = m.dcf(s)
        b0 = rr
        guess = f"B{b0 + 15}"
        ts = lambda cnt, k_: f"{I(cnt)}*MAX(0,1-{I(k_)}/{guess})"  # noqa: E731
        dil = "=" + "+".join([I("Share units (M)"), ts("Options A (M)", "Options A strike"), ts("Options B (M)", "Options B strike")] + [ts("CEO tranche size (M)", f"CEO strike {i}") for i in (1, 2, 3, 4)])
        end = f"({I('Years to Jul 31, 2027')}+9)"
        lines = [("Terminal growth", s["g"]), ("Return on new capital after FY36", s["ronic"]), ("Exit EV/EBITDA", s["exit"]), ("PV of FCFF", f"=SUM(C{row['pv']}:L{row['pv']})"),
                 ("Terminal value, growth method", f"=L{row['nopat']}*(1+B{b0})*(1-B{b0}/B{b0 + 1})/({WA}-B{b0})"), ("Terminal value, exit multiple", f"=B{b0 + 2}*L{row['ebitda']}"),
                 ("PV, growth method", f"=B{b0 + 4}/(1+{WA})^({end}-0.5)"), ("PV, exit multiple", f"=B{b0 + 5}/(1+{WA})^{end}"),
                 ("PV of terminal value", f"={I('Weight on the growth method')}*B{b0 + 6}+(1-{I('Weight on the growth method')})*B{b0 + 7}"), ("Enterprise value", f"=B{b0 + 3}+B{b0 + 8}"), ("Net cash", f"={NC}"),
                 ("Equity value", f"=B{b0 + 9}+B{b0 + 10}"), ("Dilution at the price guess (M)", dil), ("Diluted shares (M)", f"={I('Shares outstanding, Dec 8 (M)')}+B{b0 + 12}"), ("Value per share", f"=B{b0 + 11}/B{b0 + 13}"),
                 ("Price guess (paste the value above)", d["fv"]), ("Check: value less guess (should be 0)", f"=ROUND(B{b0 + 14}-B{b0 + 15},4)"), ("Python model value", d["fv"]), ("Terminal value share of EV", f"=B{b0 + 8}/B{b0 + 9}")]
        for i, (a, v) in enumerate(lines):
            x.cell(b0 + i, 1, a)
            c = x.cell(b0 + i, 2, v)
            if i in (0, 1, 2, 15):
                c.font = BLUE
        build.cells[case] = f"{case}!B{b0 + 14}"
        for r_ in x.iter_rows(min_row=2, max_row=b0 - 2, min_col=2, max_col=12):
            for c in r_:
                c.number_format = "0.0%" if c.row <= row["da_acv"] or (c.row in (row["acvg"], row["cx"]) and c.column > 3) else "0.0000" if c.row in (row["df"], row["t"]) else "#,##0.0"
        x.freeze_panes = "B2"

    z = wb.create_sheet("Summary", 0)
    z.column_dimensions["A"].width = 30
    z.append(["Case", "Chance", "Value per share", "vs price"])
    for case in m.A["scenarios"]:
        z.append([case, m.A["prob"][case], "=" + build.cells[case], f"={build.cells[case]}/Inputs!$B$2-1"])
    z.append(["Weighted", "=SUM(B2:B4)", "=SUMPRODUCT(B2:B4,C2:C4)", "=C5/Inputs!$B$2-1"])
    z.append([])
    z.append(["Blue = input. Sources: sources.md. Research only, not advice."])
    for r_ in (2, 3, 4, 5):
        z.cell(r_, 2).number_format = "0%"; z.cell(r_, 3).number_format = "$0.00"; z.cell(r_, 4).number_format = "0.0%"

    h = wb.create_sheet("History")
    cols = ["Year", "Revenue", "Operating income", "Net income", "Diluted shares (M, split-adjusted)", "Operating cash flow", "Capex", "D&A", "Stock pay", "Pretax income", "Tax", "Equity", "Debt", "Cash", "Held-to-maturity", "Service", "Vehicle sales", "G&A", "Impairment"]
    h.append(cols + ["FCF", "NOPAT", "Invested capital", "ROIC", "RONIAC 3-yr"])
    for i, (y, v) in enumerate(m.HIST.items(), 2):
        h.append([y, *v] + [f"=F{i}-G{i}", f"=C{i}*(1-K{i}/J{i})", f"=L{i}+M{i}-N{i}-O{i}", f"=U{i}/AVERAGE(V{i - 1}:V{i})" if i > 2 else None, f"=(U{i}-U{i - 3})/(V{i}-V{i - 3})" if i > 4 else None])
        h.cell(i, 23).number_format = h.cell(i, 24).number_format = "0.0%"

    t = wb.create_sheet("Tables")
    t.column_dimensions["A"].width = 60
    for key in ("S1B", "S1", "S2", "SHOCK", "ADAS", "IRR", "REV", "SOTP", "ACV", "CEO", "PEERS", "REL", "REGIME"):
        t.append([key + " (values from Python)"])
        t.cell(t.max_row, 1).font = BOLD
        for ln in tables[key].split("\n"):
            if not ln.startswith("|---"):
                t.append([c.strip().replace("**", "") for c in ln.replace("\\|", "/").strip("|").split("|")])
        t.append([])
    wb.save(path or m.HERE / "ic_model.xlsx")


build.cells = {}
