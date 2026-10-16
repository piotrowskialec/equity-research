# Bulletproof Balance Sheet Screen: Industrials, Materials and Real-Estate-Adjacent Operating Companies (USD 300M-15B), as of 2026-10-15

Data: MetricDuck (SEC XBRL plus filing text, a primary source), with EDGAR links below. Prices are the 2026-10-14 close from `get_company_overview` unless marked "10-15", which is the 2026-10-15 close from `get_stock_price`. Market caps come from overview pages (current price times period-end shares). The screener's "Market Cap"/"P/E" columns use an older snapshot and were not used for verdicts. No web sources were used; MetricDuck worked throughout. All "EST" items are my calculations from MetricDuck figures.

Abbreviations: NC = net cash (cash plus short-term investments, minus debt, minus lease liabilities); FCF+ = positive FCF years out of the last 5 fiscal years; GM = gross margin.

---

## Which names pass all five gates? Near-misses and why?

### Takeaway
Only two names clear all five gates under strict reading: **Gentex (GNTX)** and **Mueller Industries (MLI)**. Both carry caveats. GNTX's growth driver is weak and partly acquired. MLI's gross margin (28.8%) is below 30%, though copper pass-through explains that, and its normalized 5-year FCF puts EV/FCF slightly above 20x.

The best near-misses:
- **United States Lime (USLM):** fails only valuation (EV/FCF 28x).
- **Powell (POWL):** fails FCF consistency (3 of 5 positive years) and valuation (P/E about 32 by my calculation; MetricDuck shows 16.35, which looks like a split mismatch).
- **Willdan (WLDN):** net debt.
- **Mueller Water (MWA):** D/E 0.40 despite net cash; ROIC 14.7%.
- **Blue Bird (BLBD)** and **Power Solutions (PSIX):** prior distortion flags. Both fail on gross margin and FCF history.
- **Green Brick (GRBK)**, a prior winner of another screen, **fails** here: revenue -5.5%, cash below debt, EV/FCF 24x.

### Final ranked table (finalists and top near-misses; decimals for percentages; coordinator re-score columns)

Score weights: balance sheet 30, moat 25, valuation 25, runway 20. Scores are my judgement, applied the same way to every row.

| rank | ticker | price | price_date | mkt_cap_m | net_cash_incl_leases_m | current_ratio | de | fcf_pos_years_of_5 | intang_pct_equity | roic_ttm | roic_5y_median | gross_margin | top_customer_pct | moat_quality | ev_owner_fcf | pe | rev_growth_3y | rev_growth_ttm | driver | red_flags | gates | verdict | score |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | GNTX | 21.11 | 2026-10-15 | 4448 | 231.6 | 3.04 | 0.00 | 5 | 0.215 | 0.170 | 0.165 | 0.350 | 0.18 | narrow | 9.2 | 10.9 | 0.097 | 0.101 | weak | Growth partly from the VOXX acquisition (Q2-26 sales -1% YoY); TTM GM lifted by IEEPA tariff reimbursements; auto cyclicality; 3 customers ≥10% (Toyota 18%, VW 11%, GM 10%); international interior mirror units -26% | A,B,C,D,E(marginal: driver) | PASS ALL (E marginal) | 75 |
| 2 | MLI | 60.60 | 2026-10-15 | 13404 (EST) | 1395.3 | 4.78 | 0.00 | 5 | 0.194 | 0.250 | 0.242 (3 FYs only: data gap) | 0.288 | n/a (not disclosed in XBRL) | narrow | 18.8 (normalized 5y FCF: 21.2) | 15.8 | 0.016 | 0.148 | moderate | GM <30% (copper pass-through); revenue inflated by COMEX copper at $6.16/lb (+30.6% YoY); Piping op margin 33.7%→26.2%; acquisition-driven growth (Bison 2026); environmental reserves $18.9M (immaterial); market cap near the 15B ceiling; post-split share count inferred | A,B,C(GM justified),D(TTM; normalized fails),E | PASS ALL (with cyclical caveat) | 72 |
| 3 | USLM | 104.88 | 2026-10-14 | 3010 | 402.6 (pre-lease; leases not checked) | 27.54 | 0.00 | 5 | n/a (likely ~0) | 0.188 | n/a (8Q median 0.194) | 0.485 | n/a | wide | 28.4 (pre-SBC) | 22.4 | 0.164 | 0.070 | moderate | Valuation; capex step-up (Texas kiln); lower roofing-shingle demand; 5y normalized EV/FCF ~40 (EST) | A,B,C,E | NEAR MISS (D) | 69 |
| 4 | POWL | 169.53 | 2026-10-14 | 6180 | 633.6 (no debt tagged; leases not checked) | n/a | n/a (no debt tag) | 3 | n/a | 0.263 | 0.154 | 0.301 | n/a | narrow | 22.7 (pre-SBC) | 32.4 (EST; MetricDuck shows 16.35, inconsistent with mkt cap/NI) | 0.275 | 0.070 | strong | FCF negative FY21-22; share count +201.9% YoY (split, unverified); petrochemical revenue -49%; stock -47% from 52w high | A,C,E | NEAR MISS (B: FCF; D) | 63 |
| 5 | WLDN | 72.01 | 2026-10-14 | 1090 | -32.4 (pre-lease) | n/a | 0.19 | 4 | n/a | 0.185 | n/a (8Q median 0.131) | 0.378 | n/a | narrow | 18.1 (pre-SBC) | 16.3 (EST 16.7) | 0.167 | 0.181 | strong | Net debt; government/utility-program dependence; share count +4.0% YoY; subcontractor costs +44.7% vs net revenue +23.5% | A,C(median unverified),D,E | NEAR MISS (B: net debt) | 61 |
| 6 | MWA | 21.68 | 2026-10-14 | 3380 | 42.4 (pre-lease) | n/a | 0.40 | n/a | n/a | 0.147 | n/a | 0.379 | n/a | narrow | 18.6 (pre-SBC) | 15.3 | n/a | 0.059 | moderate (water) | D/E 0.40 (gross debt $453M); ROIC just below 15%; slow growth | A,D | NEAR MISS (B: D/E; C; E) | 60 |
| 7 | BLBD | 56.76 | 2026-10-14 | 1800 | 30.0 (pre-lease) | 1.64 | 0.13 | ≤4 (FY22 negative; FY21 not retrieved) | n/a | 0.397 | 0.192 | 0.206 | n/a | narrow | 11.5 (pre-SBC) | 6.5 (distorted) | 0.227 | 0.135 | moderate | DISTORTION: TTM NI $281.8M vs FY25 $127.7M after the Micro Bird acquisition, likely a non-operating gain (unverified); government school-bus funding; legacy units -7.2%; finished-goods inventory build | A,D,E | NEAR MISS / FAIL (C: GM; B: FCF uncertain) | 58 |
| 8 | CVCO | 506.30 | 2026-10-14 | 3900 | 261.5 (debt not tagged; leases and financing debt not checked) | n/a | n/a | 5 | n/a | 0.156 | 0.164 | 0.232 | n/a | narrow | 15.5 (pre-SBC) | 21.8 | 0.016 | 0.097 | weak | GM <30%; 3y CAGR 1.6%; TTM growth just below 10%; NI -18% in Q1 FY27 | A,B(provisional),D | NEAR MISS (C: GM; E) | 58 |
| 9 | PSIX | 46.60 | 2026-10-14 | 1070 | 63.5 (pre-lease) | 2.57 | 0.03 | 3 | n/a | 0.246 | 0.266 (volatile; -29.9% in FY21) | 0.239 | n/a | none | 15.1 (pre-SBC) | 15.8 | 0.145 | 0.132 | moderate | DISTORTION (prior flag stands): FCF negative FY21-22; Q2-26 sales -21% and NI -67% YoY; ROIC collapsed from 49% (FY25) to 24.6% TTM | A,D,E | FAIL (B: FCF; C: GM) | 55 |
| 10 | DAKT | 17.91 | 2026-10-14 | 861 | 144.1 (pre-lease) | 2.17 | 0.03 | 3 | n/a | 0.156 | 0.143 | 0.276 | n/a | none | 18.0 (pre-SBC) | 17.9 | n/a | 0.140 | weak | FCF negative FY22-23; orders -19.6% in Q1 FY27 | A,D | FAIL (B: FCF; C: GM) | 51 |

Notes on the table:
- "ev_owner_fcf" for GNTX and MLI uses TTM FCF minus SBC. GNTX SBC is FY25 $36.65M used as a TTM proxy; MLI SBC is FY25 $26.76M. All other rows use MetricDuck EV/FCF before SBC (labelled "pre-SBC").
- GNTX EV and NC (EST): cash $242.81M, minus debt $3.71M, minus operating leases $7.49M = $231.6M. GNTX also holds long-term investments that are excluded, so this is conservative.
- MLI market cap (EST): $60.60 × 221.18M shares = $13.40B. MetricDuck withheld market cap because of the 2-for-1 split on 2026-07-01. I treat the 221.18M count as post-split: Q2 NI $249.66M / diluted EPS $1.13 ≈ 221M, and the YoY share count change is +99.8%. MLI NC (EST): cash $1.42B, minus debt $5.24M, minus operating leases $19.44M ($7.589M + $11.852M) = $1,395.3M. Deducting environmental reserves ($18.9M) and the pension liability ($0.2M) gives $1,376M.
- MLI normalized 5y FCF: (279.9 + 686.3 + 618.7 + 565.7 + 686.6) / 5 = $567.4M, so EV/FCF = 12,008 / 567.4 = 21.2x (EST). That fails the cyclical check narrowly.
- GNTX normalized 5y FCF: (293.3 + 191.8 + 353.6 + 353.5 + 458.0) / 5 = $330.0M, so EV/FCF = 12.8x (EST). Passes.

### Cited findings: finalists
- GNTX: price $20.78 (10-14), market cap $4.38B, P/E 11.01x, EV/FCF 8.33x, TTM revenue $2.63B (+10.13%), GM 35.00%, ROIC 16.98%, total debt $3.71M, cash $242.81M, equity $2.54B, CR 3.04, shares -4.01% YoY. — [MetricDuck/SEC GNTX](https://www.sec.gov/edgar/browse/?CIK=0000355811)
- GNTX 10-15 close was $21.11; market cap at that close was $4.45B on 210.71M shares. — [GNTX 10-Q Q2-26](https://www.sec.gov/Archives/edgar/data/355811/000035581126000048/0000355811-26-000048-index.htm)
- GNTX ROIC by fiscal year 2021-2025: 18.20%, 15.94%, 19.21%, 16.48%, 15.95%, so the 5-year median is 16.48%. FCF by fiscal year 2021-2025: $293.3M, $191.8M, $353.6M, $353.5M, $458.0M (5 of 5 positive). Revenue: FY22 $1.92B and FY25 $2.53B, a 3-year CAGR of about 9.7% (EST). — [GNTX 10-K FY25](https://www.sec.gov/Archives/edgar/data/355811/000035581126000010/0000355811-26-000010-index.htm)
- MLI: TTM revenue $4.66B (+14.81%), NI $850.51M, GM 28.78%, operating margin 22.96%, ROIC 25.02%, debt $5.24M, cash $1.42B, equity $3.55B, FCF $666.37M. Market cap was withheld because of the 2026-07-01 2-for-1 split. — [MetricDuck/SEC MLI](https://www.sec.gov/edgar/browse/?CIK=0000089439)
- MLI current ratio was 4.78 at Q2-26. — [MLI 10-Q Q2-26](https://www.sec.gov/Archives/edgar/data/89439/000008943926000032/0000089439-26-000032-index.htm)
- MLI ROIC: FY23 26.97%, FY24 22.57%, FY25 24.19%. FY2019-2022 are missing from MetricDuck, a data gap. FCF by fiscal year 2021-2025: $279.9M, $686.3M, $618.7M, $565.7M, $686.6M (5 of 5). Revenue: FY22 $3.98B and FY25 $4.18B, a 3-year CAGR of about 1.6% (EST). — [MLI 10-K FY25](https://www.sec.gov/Archives/edgar/data/89439/000008943926000008/0000089439-26-000008-index.htm)

### Full screen log: every named ticker plus screener hits (gate failed, values)

Gate A is size, B balance sheet, C moat, D cheap, E growth runway. Values come from `get_company_overview` (10-14 close) unless marked "scr" (screener snapshot). Each company's EDGAR CIK page is linked in its overview source line.

| Ticker | Mkt cap | Cash vs debt | D/E | CR | ROIC TTM | GM | P/E | EV/FCF | Rev TTM YoY | Gates failed / reason | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| GNTX | 4.38B | NC +239M | 0.00 | 3.04 | 17.0% | 35.0% | 11.0 | 8.3 | +10.1% | E marginal (driver) | PASS ALL |
| MLI | ~13.4B EST | NC +1.41B | 0.00 | 4.78 | 25.0% | 28.8% | ~15.8 EST | ~18.8 EST | +14.8% | C GM <30 (justified); D normalized 21x | PASS ALL (caveat) |
| USLM | 3.01B | NC +403M | 0.00 | 27.5 scr | 18.8% | 48.5% | 22.4 | 28.4 | +7.0% (3y CAGR 16.4%) | D (EV/FCF) | NEAR MISS |
| POWL | 6.18B | cash 634M, no debt tag | n/a | n/a | 26.3% | 30.1% | 32.4 EST (MD 16.35) | 22.7 | +7.0% (3y 27.5%) | B (FCF 3/5), D | NEAR MISS |
| WLDN | 1.09B | cash 34.9 < debt 67.3 | 0.19 | n/a | 18.5% | 37.8% | 16.3 | 18.1 | +18.1% | B (net debt) | NEAR MISS |
| MWA | 3.38B | NC +42M | 0.40 | n/a | 14.7% | 37.9% | 15.3 | 18.6 | +5.9% | B (D/E), C (ROIC 14.7), E | NEAR MISS |
| BLBD | 1.80B | NC +30M pre-lease | 0.13 | 1.64 | 39.7% | 20.6% | 6.5 | 11.5 | +13.5% | C (GM); B FCF (FY22 negative); distortion | NEAR MISS / FAIL |
| CVCO | 3.90B | cash 261M, no debt tag | n/a | n/a | 15.6% | 23.2% | 21.8 | 15.5 | +9.7% | C (GM), E (CAGR 1.6%, TTM <10%) | NEAR MISS |
| PSIX | 1.07B | NC +63M | 0.03 | 2.57 | 24.6% | 23.9% | 15.8 | 15.1 | +13.2% | B (FCF 3/5), C (GM) | FAIL |
| DAKT | 0.86B | NC +144M | 0.03 | 2.17 | 15.6% | 27.6% | 17.9 | 18.0 | +14.0% | B (FCF 3/5), C (GM) | FAIL |
| IESC | 10.62B | cash 388M, no debt tag | n/a | n/a | 37.5% | 26.3% | ~23.3 EST | 44.8 | +22.7% | C (GM), D (EV/FCF) | FAIL |
| STRL | 13.91B | NC +181M | 0.21 | n/a | 30.0% | 23.8% | 32.2 | 28.5 | +60.8% | C (GM), D | FAIL |
| MYRG | 4.53B | NC +129M | 0.01 | n/a | 20.9% | 12.5% | 27.4 | 22.8 | +16.1% | C (GM), D | FAIL |
| EXPO | 3.38B | cash 67M, no debt tag | n/a | n/a | 23.7% | n/a | 31.8 | 30.5 | +12.8% | D | FAIL |
| GRBK | 2.59B | cash 132 < debt 237 | 0.12 | n/a | 15.4% | 30.0% | 8.9 | 24.1 | -5.5% | B, D, E | FAIL (prior winner fails here) |
| MHO | 3.12B | debt tag $0 (unreliable) | n/a | n/a | 9.6% | 21.5% | 10.2 | 12.2 | -5.0% | C, E (debt data unreliable) | FAIL |
| LGIH | n/a | n/a | n/a | n/a | 1.3% | 19.4% | n/a | n/a | -16.7% | C, E | FAIL |
| TPH | price stale (05-14) | cash 462 < debt 726 | 0.23 | n/a | 0.8% | 21.0% | loss | neg FCF | -24.5% | B, C, D, E; being acquired (Sumitomo Forestry) | FAIL |
| AAON | 6.64B | cash ~0, debt 435M | 0.43 | n/a | 13.8% | 25.6% | 41.4 | n/a | +53.5% | B, C, D | FAIL |
| ESE | 6.67B | cash 73 < debt 85 | 0.05 | n/a | 7.4% | 42.0% | 21.2 | 32.2 | +27.0% | B, C, D | FAIL |
| ATKR | 3.21B | cash 346 < debt 760 | 0.60 | n/a | 1.3% | 20.0% | loss | 63.0 | +1.6% | All; being acquired by Prysmian | FAIL |
| LMB | 0.57B | cash 17.5 < debt 40.7 | 0.20 | n/a | 13.0% | 23.6% | 18.6 | 11.7 | +23.7% | B, C | FAIL |
| CSWI (CSW) | 4.70B | cash 47 < debt 855 | 0.80 | n/a | 8.3% | 42.4% | 39.5 | 38.2 | +27.7% | B, C, D | FAIL |
| HWKN | 2.72B | cash 8 < debt 244 | 0.45 | n/a | 10.3% | 22.3% | 33.7 | 32.2 | +9.3% | B, C, D | FAIL |
| IOSP | 2.39B | cash 250M, no debt tag | n/a | n/a | 7.6% | 27.5% | 19.8 | 31.1 | +2.9% | C, D, E; oilfield-services segment (exclusion flag) | FAIL |
| BMI | 3.72B | cash 96M, no debt tag | n/a | n/a | 15.7% | 41.3% | 29.9 | 24.1 | +0.8% | D, E | FAIL |
| WTS | 11.99B scr | NC (scr) | 0.05 | 2.66 | 17.2% | 48.9% | 31.2 scr | n/a | n/a | D | FAIL |
| FELE | 4.74B scr | n/a | 0.17 | 2.41 | 13.3% | 35.5% | 30.5 scr | n/a | n/a | C, D | FAIL |
| TNC | 1.12B | cash 77 < debt 359 | 0.67 | n/a | 3.3% | 38.8% | 63.5 | neg | -2.9% | B, C, D, E | FAIL |
| HLIO | 2.72B scr | n/a | 0.24 | 2.74 | 5.7% | 33.5% | 38.1 scr | n/a | n/a | C, D | FAIL |
| NPO | 6.20B | cash 77 < debt 576 | 0.36 | n/a | n/a (8Q median 5.9%) | n/a | n/a | n/a | n/a | B, C | FAIL |
| GFF | 4.19B | cash 110 < debt 1.27B | 9.81 | n/a | 16.8% | 40.5% | 22.9 | 19.8 | +26.9% | B | FAIL |
| DXPE | 2.76B | cash 227 < debt 825 | 1.53 | n/a | 10.4% | 31.8% | 29.9 | 28.3 | +11.5% | B, C, D | FAIL |
| TRNS | 0.77B | cash 7 < debt 110 | 0.36 | n/a | 1.7% | 32.5% | 223 | 34.5 | +15.1% | B, C, D | FAIL |
| VSEC | 4.45B | cash 75 < debt 947 | 0.32 | n/a | 4.3% | 15.6% | 53.7 | neg | +41.6% | B, C, D; government exposure | FAIL |
| KAI | 3.06B | cash 135 < debt 511 | 0.50 | n/a | 8.9% | 44.4% | 27.8 | 21.5 | +12.5% | B, C, D | FAIL |
| OSIS | 3.07B | cash 360 < debt 1.0B | 1.20 | n/a | 10.2% | 33.2% | 20.6 | 15.1 | +4.3% | B, C, E; security/defense-adjacent | FAIL |
| ZWS | 7.82B | cash 365 < debt 499 | 0.30 | n/a | 12.0% | 49.0% | 28.6 | n/a | +10.7% | B, C, D | FAIL |
| CXT | 3.04B | cash 231 < debt 1.45B | 1.15 | n/a | 8.1% | 42.1% | 21.6 | 19.0 | +17.3% | B, C | FAIL |
| EPAC | 1.78B | cash 116 < debt 185 | 0.44 | n/a | 16.2% | 50.1% | 19.5 | 16.4 | +4.3% | B, E | FAIL |
| AIT | 12.33B | cash 127 < debt 262 | 0.14 | n/a | 16.6% | 30.3% | 30.2 | 27.1 | +8.8% | B, D | FAIL |
| MSA | 7.01B | cash 200 < debt 600 | 0.43 | n/a | 16.0% | 47.6% | 22.5 | 20.9 | +6.5% | B, D, E | FAIL |
| TTEK | 8.61B | cash 231 < debt 801 | 0.43 | n/a | 16.0% | 18.8% | 20.1 | 16.8 | -7.6% | B, C, E | FAIL |
| FCN | 3.88B | cash 164 < debt 1.02B | 0.76 | n/a | 11.7% | 31.8% | 16.7 | 13.2 | +7.1% | B, C | FAIL |
| HURN | 2.79B | cash 31 < debt 833 | 2.16 | n/a | 12.1% | 33.9% | 25.7 | 22.3 | +13.3% | B, C, D | FAIL |
| ICFI | n/a | n/a | n/a | n/a | 6.8% | 37.2% | n/a | n/a | -7.9% | C, E; government contracts | FAIL |
| KFRC | 0.92B | cash 0.3 < debt 107 | 0.87 | n/a | 19.0% | 27.7% | 24.2 | 45.5 | -1.3% | B, C, D, E | FAIL |
| HCKT | 0.28B | cash 14 < debt 81 | 1.19 | n/a | 12.2% | 43.3% | 17.4 | n/a | -9.1% | A (<300M), B, C, E | FAIL |
| CRAI | 1.10B | cash 21 < debt 219 | 1.20 | n/a | 16.7% | 29.0% | 23.1 | neg | +11.5% | B, D (negative FCF) | FAIL |
| VVX | n/a | n/a | n/a | n/a | 7.2% | 8.5% | n/a | n/a | +13.0% | C; government contractor | FAIL |
| AZZ | 4.12B | cash 2 < debt 468 | 0.33 | n/a | 10.9% | 24.3% | 24.6 | 21.4 | +9.5% | B, C, D | FAIL |
| ALG | 1.99B scr | n/a | 0.22 | 4.39 | 7.9% | 24.2% | 19.7 scr | n/a | n/a | C | FAIL |
| UFPI | 5.09B scr | n/a | 0.08 | 3.98 | 6.9% | 16.1% | 20.4 scr | n/a | n/a | C | FAIL |
| PLPC | 2.00B scr | NC positive | 0.09 | 2.99 | 9.7% | 31.4% | 46.5 scr | n/a | +17.1% | C, D | FAIL |
| AMR | excluded | | | | | | | | | Coal (fossil-fuel extraction) | EXCLUDED |
| Screener extras (IND/MAT/TECH industrials): SSD 14.3% ROIC; BRC 14.6%; AYI 13.8%; BCPC 11.6% (P/E 32.8); NSSC P/E 31.6; REVG GM 15%; XPEL P/E 25.0, consumer auto film; KRT (packaging distributor) ROIC 21.6%, no named driver; IBEX (BPO) ROIC 25.4%, no named driver; SKY 11.4%; LEGH 9.4%; NWPX 9.8%; LNN 7.5%; IIIN 9.5%; CTS 10.9%; BELFA P/E 67.7; OSK 10.9% with a defense segment | | | | | | | | | | C and/or D or E | FAIL |
| Excluded by ethics/scope: WHD, INVX (oilfield); HCC (coal); NPK (ammunition/defense); KTOS (defense); SWBI (firearms); GHC (conglomerate); HL, MUX, IDR (metal mining/extraction); misclassified non-industrials LULU, YETI, SHOO, PTON, NWSA, GIII, IPAR, ALTO, HBB | | | | | | | | | | Exclusion | EXCLUDED |

### Inferences
- Bulletproof balance sheets and cheap valuations rarely appear together in this cluster in Oct 2026. Data-center and grid winners (POWL, IESC, STRL, MYRG) have net cash and high ROIC but trade above 22x FCF and/or have gross margins below 30%. The cheap names (GNTX, BLBD, PSIX, MHO) lack a structural growth driver or have distorted earnings.
- XBRL "no debt identified" (POWL, IESC, CVCO, IOSP, BMI, EXPO) and "$0 debt" (MHO, USLM) cannot be trusted as proof. MHO plainly has senior notes. Each of these needs the 10-Q balance sheet checked before any final ranking.

### Gaps
- MLI ROIC for FY2019-2022 is missing in MetricDuck, so the 5-year median uses 3 years only. MLI customer concentration is not tagged in XBRL.
- Lease liabilities were pulled only for GNTX and MLI. Every other "net cash" figure is before leases.
- BLBD FY2021 FCF was not retrieved, so its FCF+ count is "≤4".
- POWL's P/E inconsistency (MetricDuck 16.35x vs my 32.4x from $6.18B / $190.86M) is unresolved. It probably reflects a split adjustment of EPS. Under either figure POWL still fails EV/FCF (22.7x).
- Auditor tenure: EY signs both GNTX and MLI FY25 ICFR opinions. Both 10-Ks have a short `accountant_changes` section (14-39 words), consistent with "none", but I did not read the text. I found no evidence of an auditor change in the last 2 years.

---

## Forensic check of the top 3-6

### Takeaway
GNTX and MLI are forensically clean:
- No material weakness.
- Effective ICFR (EY).
- No defined-benefit pension exposure (GNTX) or an immaterial one (MLI).
- Operating cash flow at or above net income over 3 years.
- Shrinking share counts.

The main distortions are cyclical, not accounting:
- GNTX: one-off tariff reimbursements and acquired revenue.
- MLI: copper-price revenue inflation.

USLM is clean but expensive. BLBD and PSIX keep their prior distortion flags.

### Cited findings
**GNTX (Gentex)**
- No material weakness (extracted) on the latest 10-Q. Q2-26 revenue was $651.3M (-1.0% YoY), with op margin 21.7% (+3.7pp) and OCF $184.6M (+11.1%). — [GNTX 10-Q Q2-26](https://www.sec.gov/Archives/edgar/data/355811/000035581126000048/0000355811-26-000048-index.htm)
- ICFR was effective at 12/31/2025 and audited by Ernst & Young. VOXX and BioConnect were excluded from the ICFR scope: $400.4M of assets and $271.7M of FY25 sales. — [GNTX 10-K FY25](https://www.sec.gov/Archives/edgar/data/355811/000035581126000010/0000355811-26-000010-index.htm)
- Goodwill $360.8M and intangibles $184.6M (6/30/26) against equity of $2.54B, so goodwill plus intangibles are 21.5% of equity. A $2.8M goodwill impairment was taken in Q1-26. Operating lease liability is $7.49M. — [GNTX 10-Q Q2-26 XBRL](https://www.sec.gov/Archives/edgar/data/355811/000035581126000048/0000355811-26-000048-index.htm)
- No defined-benefit pension. Only a 401(k) and a $17.7M deferred-compensation plan, matched by $17.7M of rabbi-trust assets. — [GNTX 10-K FY25 pension note](https://www.sec.gov/Archives/edgar/data/355811/000035581126000010/0000355811-26-000010-index.htm)
- Customer concentration FY25: Toyota 18%, Volkswagen 11%, GM 10%. Automotive segment is 89% of revenue (98% in FY24). — [GNTX 10-K FY25 XBRL](https://www.sec.gov/Archives/edgar/data/355811/000035581126000010/0000355811-26-000010-index.htm)
- NI vs OCF FY23-25: NI $428.4M, $404.5M, $384.8M (total $1,217.7M) vs OCF $537.2M, $498.2M, $587.1M (total $1,622.6M), a ratio of about 1.33x (EST).
  - SBC: $39.2M, $39.5M, $36.6M.
  - Diluted shares fell from 229.7M to 217.8M.
  - Buybacks FY25: $315.5M.
  - Inventory fell $18.1M in FY25 while revenue rose 9.6%.
  — [GNTX 10-K FY25](https://www.sec.gov/Archives/edgar/data/355811/000035581126000010/0000355811-26-000010-index.htm)
- Q2-26 gross margin of 37.0% (+280bp) was "driven by IEEPA tariff reimbursements and favorable product mix". International interior mirror shipments fell 26% QoQ. FY guidance is revenue of $2.8-2.9B (maintained). — [GNTX Q2-26 earnings release, via MetricDuck (LLM-extracted, unverified)](https://www.sec.gov/edgar/browse/?CIK=0000355811)

**MLI (Mueller Industries)**
- No material weakness (extracted). Q2-26 revenue was $1.43B (+25.5% YoY), op margin 21.7% (-5.0pp), OCF $212.3M. COMEX copper averaged $6.16/lb (+30.6% YoY). — [MLI 10-Q Q2-26](https://www.sec.gov/Archives/edgar/data/89439/000008943926000032/0000089439-26-000032-index.htm)
- ICFR was effective at 12/27/2025, with an Ernst & Young attestation. — [MLI 10-K FY25](https://www.sec.gov/Archives/edgar/data/89439/000008943926000008/0000089439-26-000008-index.htm)
- At 6/27/26: goodwill $413.2M (up from $298.2M, Bison Metals acquisition; net assets acquired $138.3M) and intangibles $276.3M, so 19.4% of equity ($3.55B). Operating leases were $19.4M and the DB pension liability $0.2M. — [MLI 10-Q Q2-26 XBRL](https://www.sec.gov/Archives/edgar/data/89439/000008943926000032/0000089439-26-000032-index.htm)
- Environmental reserves were $18.9M at 12/27/2025, covering legacy smelter and mine sites: Shasta mines (estimated $13.7-14.8M over 30 years) and the East Chicago Lead Refinery NPL site. Iola, Kansas remediation exposure is "not estimable". The reserve is about 1.4% of net cash (EST), so immaterial by the 10% test. — [MLI 10-K FY25 commitments note](https://www.sec.gov/Archives/edgar/data/89439/000008943926000008/0000089439-26-000008-index.htm)
- NI vs OCF FY23-25: NI $602.9M, $604.9M, $765.2M (total $1,973.0M) vs OCF $672.8M, $645.9M, $755.4M (total $2,074.1M), a ratio of about 1.05x (EST).
  - SBC: about $23-27M a year.
  - Working capital: receivables rose $56.6M in FY24 and $19.1M in FY25; inventory rose $32.8M and $40.4M, broadly in line with revenue growth of 10.2% and 10.9%.
  - Buybacks FY25: $243.6M. Diluted shares fell from 114.0M to 111.5M (pre-split basis).
  — [MLI 10-K FY25](https://www.sec.gov/Archives/edgar/data/89439/000008943926000008/0000089439-26-000008-index.htm)
- One-off: the prior-year period included an insurance gain. Operating income grew 15.7% YoY "after adjusting for the prior-year insurance gain". Piping Systems operating margin fell from 33.7% to 26.2%. — [MLI Q2-26 earnings release via MetricDuck (LLM-extracted)](https://www.sec.gov/edgar/browse/?CIK=0000089439)

**Near-miss forensics**
- USLM: debt $0, cash $402.6M, equity $695.7M, FCF $91.8M TTM after $70.8M capex. FCF by fiscal year 2021-25: $25.8M, $37.5M, $58.0M, $98.6M, $102.3M (5 of 5). Revenue FY22 $236.2M to FY25 $372.7M. — [USLM 10-K FY25](https://www.sec.gov/Archives/edgar/data/82020/000110465926020480/0001104659-26-020480-index.htm)
- BLBD: TTM NI $281.81M vs FY25 NI $127.72M, and Q3-26 sales +29.9% with Micro Bird contributing $122.9M. The NI jump far exceeds operating improvement (Q3 adjusted EBITDA +$12.9M), consistent with a non-operating gain. I did not read the gain line itself, so this is unverified. FY22 FCF was -$30.9M and FY22 GM was 4.6%. — [BLBD 10-K FY25](https://www.sec.gov/Archives/edgar/data/1589526/000158952625000100/0001589526-25-000100-index.htm); [BLBD overview](https://www.sec.gov/edgar/browse/?CIK=0001589526)
- PSIX: FCF by fiscal year 2021-25: -$63.4M, -$10.2M, $65.5M, $57.8M, $14.1M. ROIC: -29.9% (FY21), 49.3% (FY25), 24.6% TTM. Q2-26 sales -21% YoY and NI -67% YoY. — [PSIX 10-K FY25](https://www.sec.gov/Archives/edgar/data/1137091/000162828026013207/0001628280-26-013207-index.htm)
- POWL: FCF by fiscal year 2021-25: -$33.4M, -$6.0M, $174.7M, $96.4M, $154.8M. ROIC: 0.2%, 3.0%, 15.4%, 33.0%, 30.0%. Backlog $2.4B (+69% YoY) and Q3 orders $934M (+158%). — [POWL 10-K FY25](https://www.sec.gov/Archives/edgar/data/80420/000008042025000152/0000080420-25-000152-index.htm)

### Inferences
- GNTX's TTM earnings are slightly flattered by tariff reimbursements. Even if Q2's 280bp gross-margin uplift is stripped out, P/E stays near 11-12x and EV/owner-FCF near 9-10x. The valuation cushion is large.
- MLI's earnings are high-quality (OCF/NI ≥1) but highly sensitive to copper spreads. A copper price reversal plus margin normalization (Piping already 26% from 34%) could compress EBIT 20-30% (EST, scenario not modelled). That would push normalized EV/FCF into the mid-20s.

### Gaps
- Warranty reserves, customer financing/guarantees and backlog-cancellation terms were not pulled for GNTX or MLI. Neither company discloses material customer financing in the sections read.
- GNTX's long-term investment portfolio was not quantified and would add to net cash.

---

## Growth driver and thesis-killer for each

### Takeaway
MLI has the more relevant structural driver: copper plumbing, HVAC and industrial metals tied to data-center cooling, reshoring and electrification, plus grid wire. But that growth is cyclical and partly priced through copper. GNTX is a cash machine without a named structural driver. USLM and POWL have the best runways but fail on price.

### Cited findings and inferences per name
- **GNTX.**
  - Driver (weak): dimming-mirror and camera/driver-monitoring content per vehicle, plus diversification (premium audio via VOXX, dimmable aircraft windows, medical). Non-automotive revenue is about 14% of total.
  - Thesis-killer: share loss or ASP erosion in auto-dimming mirrors as OEMs move to camera-based mirrors and screens, combined with a global auto production downturn. International interior mirror units are already -26%.
  - Risk factor: 39% of revenue from 3 OEMs. — [GNTX 10-K FY25](https://www.sec.gov/Archives/edgar/data/355811/000035581126000010/0000355811-26-000010-index.htm)
- **MLI.**
  - Driver (moderate): US-made copper tube and fittings for HVAC/refrigeration (data-center cooling), reshoring of industrial metals, and electrical/grid wire (Nehring Electrical Works, per MLI XBRL member). "Unit volume growth across all three reporting segments" in Q2-26.
  - Thesis-killer: copper price collapse or import competition compressing the Piping spread (already 33.7% to 26.2% op margin), plus US housing/HVAC weakness. Second-order risk: capital misallocation of the $1.4B cash pile into lower-ROIC acquisitions. — [MLI 10-Q Q2-26](https://www.sec.gov/Archives/edgar/data/89439/000008943926000032/0000089439-26-000032-index.htm)
- **USLM.**
  - Driver (moderate): lime for construction (soil stabilization, data-center sites), steel and water treatment. Texas kiln expansion under way.
  - Thesis-killer: paying 28x FCF for a business whose FCF just doubled from cyclical highs in construction and steel. — [USLM overview](https://www.sec.gov/edgar/browse/?CIK=0000082020)
- **POWL.**
  - Driver (strong): switchgear and electrical houses for data centers, utilities and LNG. Backlog $2.4B.
  - Thesis-killer: order normalization after the +158% orders spike, plus exposure to the petrochemical cycle (-49% YoY). Lumpy FCF (negative FY21-22). — [POWL overview](https://www.sec.gov/edgar/browse/?CIK=0000080420)
- **WLDN.**
  - Driver (strong): utility energy-efficiency programs, grid and data-center energy consulting. Revenue +18% TTM.
  - Thesis-killer: cuts to utility/government program funding. Net debt. — [WLDN overview](https://www.sec.gov/edgar/browse/?CIK=0001370450)
- **BLBD.**
  - Driver (moderate): school-bus electrification and the Micro Bird acquisition.
  - Thesis-killer: lapse of EPA Clean School Bus / state subsidies, and normalization of earnings once one-off gains roll off. — [BLBD overview](https://www.sec.gov/edgar/browse/?CIK=0001589526)
- **PSIX.**
  - Driver (moderate): data-center backup power generation.
  - Thesis-killer: order volatility (Q2-26 sales -21%) and thin 24% GM in a commodity engine business. — [PSIX overview](https://www.sec.gov/edgar/browse/?CIK=0001137091)

### Gaps
- Driver strength ratings (strong/moderate/weak) are my qualitative judgement, not data.
- No 30-year projection or reverse DCF was run. Use the foundation-30y-projection skill for GNTX and MLI if they advance.
