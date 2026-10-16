"""DECK financial-statement, variance and ICFR analytical tests.
All inputs are SEC XBRL values pulled via MetricDuck on 2026-10-16 (USD thousands).
Run: python3 deck_analytics.py > deck_statements_variance_controls.md
"""
Q = ["Q3FY25", "Q4FY25", "Q1FY26", "Q2FY26", "Q3FY26", "Q4FY26", "Q1FY27"]
rev  = [1827165, 1021780,  964538, 1430840, 1957549, 1119369, 1019531]
cogs = [ 724542,  442012,  426632,  627018,  786189,  474731,  444368]
sga  = [ 535349,  405843,  372619,  477301,  556994,  487909,  419862]
oi   = [ 567274,  173925,  165287,  326521,  614366,  156729,  155301]
ni   = [ 456734,  151411,  139203,  268152,  481145,  135571,  129972]
ocf  = [1095415,  -72992,   36146,    8087, 1041880,   95842,   47904]
capex= [  24362,   16442,   23940,   22003,   21598,   17082,   15222]
sbc  = [   8858,    9169,    8739,   11152,   11812,   13132,   10741]
bb   = [  44721,  265991,  182991,  281996,  348501,  261612,  338186]
ar   = [ 303079,  332872,  376474,  538764,  344325,  318978,  378348]
inv  = [ 576669,  495226,  849351,  835595,  633485,  487018,  807580]
ta   = [3964353, 3570252, 3839271, 3784279, 4102150, 3687765, 3868621]
cash = [2240923, 1889188, 1720416, 1414479, 2086746, 1907249, 1602589]
shs  = [ 151770,  150201,  148542,  146090,  142331,  139978,  136725]
dil  = [ 152386,  151894,  149635,  147652,  144289,  141536,  138559]
i = {q: k for k, q in enumerate(Q)}
M = lambda x: f"{x/1000:,.1f}"
P = lambda x: f"{x*100:+.1f}%"
BP = lambda x: f"{x*10000:+.0f}bp"

def stmt(title, cols, rows):
    print(f"\n### {title}\n")
    print("| Line ($M) | " + " | ".join(cols) + " | Var $M | Var % | Material? |")
    print("|---|" + "---|" * (len(cols) + 3))
    for name, a, b in rows:
        v = a - b; pct = v / abs(b) if b else 0
        mat = "**Yes**" if abs(pct) > 0.05 and abs(v) >= 5000 else "no"
        print(f"| {name} | {M(a)} | {M(b)} | {M(v)} | {P(pct)} | {mat} |")

print("# DECK statements, variance and ICFR analytics (coordinator, 2026-10-16)\n")
print("Source: SEC XBRL via MetricDuck: Q1 FY27 10-Q 0000910521-26-000022; FY26 10-K 0001628280-26-037664; earlier 10-Qs/10-K as cited in MetricDuck. Materiality: |var| > 5% AND ≥ $5M.")

a, b = i["Q1FY27"], i["Q1FY26"]
gp = lambda k: rev[k] - cogs[k]
stmt("Income statement: Q1 FY27 vs Q1 FY26", ["Q1 FY27", "Q1 FY26"], [
    ("Revenue", rev[a], rev[b]), ("COGS", cogs[a], cogs[b]), ("Gross profit", gp(a), gp(b)),
    ("SG&A", sga[a], sga[b]), ("Operating income", oi[a], oi[b]), ("Net income", ni[a], ni[b]),
    ("Operating cash flow", ocf[a], ocf[b]), ("Capex", capex[a], capex[b]),
    ("Buybacks", bb[a], bb[b]), ("Diluted shares (k)", dil[a], dil[b])])
print("\n| Ratio | Q1 FY27 | Q1 FY26 | Change |\n|---|---|---|---|")
for n, f in [("Gross margin", lambda k: gp(k)/rev[k]), ("SG&A / revenue", lambda k: sga[k]/rev[k]),
             ("Operating margin", lambda k: oi[k]/rev[k]), ("Net margin", lambda k: ni[k]/rev[k])]:
    print(f"| {n} | {f(a)*100:.2f}% | {f(b)*100:.2f}% | {BP(f(a)-f(b))} |")
print(f"\nDiluted EPS $0.94 vs $0.93 (+1.1%): net income {P(ni[a]/ni[b]-1)}, diluted shares {P(dil[a]/dil[b]-1)}. **All Q1 EPS growth came from the buyback.**")

stmt("Balance sheet: 6/30/26 vs 6/30/25 (same seasonal point)", ["6/30/26", "6/30/25"], [
    ("Cash", cash[a], cash[b]), ("Receivables", ar[a], ar[b]), ("Inventory", inv[a], inv[b]),
    ("Total assets", ta[a], ta[b]), ("Shares outstanding (k)", shs[a], shs[b])])

FY26 = dict(rev=5472296, cogs=2314570, sga=1894823, rnd=68899, oi=1262903, ni=1024071, dil=145805)
FY25 = dict(rev=4985612, cogs=2099949, sga=1706571, rnd=56676, oi=1179092, ni=966091, dil=152670)
stmt("Income statement: FY26 vs FY25 (March year-end)", ["FY26", "FY25"], [
    ("Revenue", FY26["rev"], FY25["rev"]), ("COGS", FY26["cogs"], FY25["cogs"]),
    ("Gross profit", FY26["rev"]-FY26["cogs"], FY25["rev"]-FY25["cogs"]),
    ("SG&A", FY26["sga"], FY25["sga"]), ("R&D (within opex)", FY26["rnd"], FY25["rnd"]),
    ("Operating income", FY26["oi"], FY25["oi"]), ("Net income", FY26["ni"], FY25["ni"]),
    ("Diluted shares (k)", FY26["dil"], FY25["dil"])])
fy_ocf = sum(ocf[2:6]); fy_capex = sum(capex[2:6]); fy_bb = sum(bb[2:6])
print(f"\nFY26 margins: gross {(1-FY26['cogs']/FY26['rev'])*100:.2f}% ({BP((1-FY26['cogs']/FY26['rev'])-(1-FY25['cogs']/FY25['rev']))}), operating {FY26['oi']/FY26['rev']*100:.2f}% ({BP(FY26['oi']/FY26['rev']-FY25['oi']/FY25['rev'])}). FY26 OCF {M(fy_ocf)}M, capex {M(fy_capex)}M, FCF {M(fy_ocf-fy_capex)}M, buybacks {M(fy_bb)}M ({fy_bb/(fy_ocf-fy_capex)*100:.0f}% of FCF).")
print(f"Operating income +7.1% vs revenue +9.8%: SG&A grew 11.0% (operating deleverage of 57bp). EPS +10.9% of which ~4.7pp is share count.")

print("\n## Variance analysis: Q1 FY26 → Q1 FY27\n")
print("Segment/channel/geography from the Q1 FY27 10-Q disaggregation (exact XBRL, $M):\n")
print("| Driver | Q1 FY26 | Q1 FY27 | Δ $M | Δ % | Share of Δ |\n|---|---|---|---|---|---|")
tot = 1019.531 - 964.538
for n, x, y in [("HOKA", 653.119, 703.538), ("UGG", 265.092, 278.049), ("Other brands", 46.327, 37.944),
                ("Wholesale", 652.364, 666.714), ("DTC", 312.174, 352.817),
                ("US", 501.258, 517.428), ("Non-US", 463.280, 502.103)]:
    print(f"| {n} | {x:.1f} | {y:.1f} | {y-x:+.1f} | {(y/x-1)*100:+.1f}% | {(y-x)/tot*100:.0f}% |")
print(f"| **Total** | 964.5 | 1,019.5 | **{tot:+.1f}** | **{(1019.531/964.538-1)*100:+.1f}%** | 100% |")
gpa, gpb = gp(a)/1000, gp(b)/1000
vol = (rev[a]-rev[b])/1000 * gpb/(rev[b]/1000); rate = (gp(a)/rev[a]-gp(b)/rev[b]) * rev[a]/1000
print(f"\n**Operating-income bridge ($M):** Q1 FY26 {oi[b]/1000:.1f} → +{vol:.1f} gross profit on volume (at the prior 55.77% margin) → +{rate:.1f} gross-margin rate ({BP(gp(a)/rev[a]-gp(b)/rev[b])}) → −{(sga[a]-sga[b])/1000:.1f} SG&A (+12.7%) → Q1 FY27 {oi[a]/1000:.1f}. Check: {oi[b]/1000+vol+rate-(sga[a]-sga[b])/1000:.1f}.")
print("\nPrice/volume/mix and FX: **not decomposable from public data**. DECK does not disclose units or ASPs by brand in XBRL, and the FX effect is stated only in MD&A text (see controls/Q2 notes). Mix: DTC (higher margin) grew 13.0% vs wholesale 2.2%, so DTC share rose 2.2pp to 34.6%; that is the likely source of the gross-margin gain despite tariffs (estimate).")

print("\n## ICFR analytical tests across 7 quarters (outside-investor substitute for samples)\n")
print("| Quarter | Revenue $M | DSO (days) | DSI (days) | NI $M | OCF $M | SBC % rev | Buyback $M | Shares (M) |\n|---|---|---|---|---|---|---|---|---|")
for k, q in enumerate(Q):
    print(f"| {q} | {M(rev[k])} | {ar[k]/rev[k]*91:.0f} | {inv[k]/cogs[k]*91:.0f} | {M(ni[k])} | {M(ocf[k])} | {sbc[k]/rev[k]*100:.1f}% | {M(bb[k])} | {shs[k]/1000:.1f} |")
print("\nSame-quarter YoY tests (seasonality removed):\n")
print("| Test | Q3 FY26 vs FY25 | Q4 FY26 vs FY25 | Q1 FY27 vs FY26 | Threshold | Result |\n|---|---|---|---|---|---|")
pairs = [(4, 0), (5, 1), (6, 2)]
row = lambda f: " | ".join(f"{f(x, y)*100:+.1f}pp" for x, y in pairs)
print(f"| AR growth − revenue growth | {row(lambda x,y: (ar[x]/ar[y]-1)-(rev[x]/rev[y]-1))} | > +10pp | Pass (Q3 FY26 +6.5pp watch) |")
print(f"| Inventory growth − COGS growth | {row(lambda x,y: (inv[x]/inv[y]-1)-(cogs[x]/cogs[y]-1))} | > +10pp | Pass |")
ttl_ni, ttl_ocf = sum(ni[3:7]), sum(ocf[3:7]); avg_ta = (ta[6]+ta[2])/2
print(f"\nTTM to 6/30/26: NI {M(ttl_ni)}M, OCF {M(ttl_ocf)}M, OCF/NI {ttl_ocf/ttl_ni:.2f}x; Sloan accrual ratio (NI−OCF)/avg assets = {(ttl_ni-ttl_ocf)/avg_ta*100:.1f}% (negative = cash earnings exceed book earnings; pass). FY26 OCF/NI {fy_ocf/FY26['ni']:.2f}x.")
ttl_fcf = ttl_ocf - sum(capex[3:7]); ttl_bb = sum(bb[3:7])
print(f"TTM FCF {M(ttl_fcf)}M vs buybacks {M(ttl_bb)}M = {ttl_bb/ttl_fcf*100:.0f}% of FCF; cash fell {M(cash[b]-cash[a])}M YoY. Shares outstanding {P(shs[a]/shs[b]-1)} YoY.")
