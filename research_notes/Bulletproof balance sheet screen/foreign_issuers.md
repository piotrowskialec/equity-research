# Bulletproof Balance Sheet Screen: Foreign Private Issuers (20-F / 40-F / 6-K), USD 300M–15B, as of 2026-10-15

Data and method notes (read first):
- **Prices**: all are MetricDuck `get_stock_price` closes on 2026-10-14, the last trading close on or before 2026-10-15. Market caps are self-computed as close × the period-end share count MetricDuck reports (mostly 2025-12-31). MetricDuck does not verify ADS ratios. Every name below that carries a computed market cap lists its ordinary shares directly on Nasdaq/NYSE, or its ADS ratio is assumed to be 1:1 (flagged where it was not verified this session).
- **Annual data**: FY2025 20-F/40-F data via MetricDuck (`compare_companies` FY mode, `get_financials`, `get_metric_history`). Interim (Q2 2026) figures come from company 6-K/press releases via web search and are labelled.
- **ROIC**: MetricDuck's pre-computed `roic`. The definition was not inspected. If invested capital includes excess cash, it penalises cash-rich Israeli names (NVMI, CAMT, INMD). Treat ROIC values near the 15% threshold as uncertain.
- **Owner FCF**: MetricDuck FCF = OCF − capex. Stock-based compensation was **not** deducted for any name, because MetricDuck's SBC field returned null for ITRN and was not pulled for the others. EV/owner-FCF is therefore EV/reported FCF, an upper bound on cheapness.
- **Lease liabilities**: not quantified for any name, and none of the net-cash figures below include them. ITRN's 20-F has a leases footnote (~629 words) that was not read. This is a known gap, listed in Gaps.
- **Tag screen**: `screen_companies` with required_tags=["foreign_private_issuer"], ROIC ≥ 0.12, GM ≥ 0.35 and current ratio ≥ 1.5 returned only 3 names: PLX (Protalix, pharma, excluded), IHS (telecom towers, excluded on sector and leverage) and KTB (Kontoor Brands, which appears misclassified as an FPI). The tag coverage is unusable, so the universe was built ticker by ticker from the coordinator's list plus additional Israeli, Canadian and LatAm names.
- **Tool limits**: MetricDuck runs on a Free plan, capped at 3 peers per compare call. MetricDuck sources are SEC-filed (20-F); web sources are issuer-published press releases.

## Which foreign private issuers pass all five gates? Near-misses and why?

### Takeaway
**Only one name passes all five gates: Ituran (ITRN).** It has zero debt, about $104M net cash, ROIC around 29% for three straight years, roughly 16x EV/FCF and 20x P/E. It clears the growth gate only because Q2 2026 revenue rose 21% YoY; the 3-year CAGR is about 7%. The near-misses are:
- **Yalla (YALA)**: cheapest and cash-richest, but fails growth because revenue is shrinking.
- **dLocal (DLO)**: current ratio 1.47, with gross margin falling toward 35%.
- **NICE**: goodwill plus intangibles is 78% of equity, and ROIC is 14.2%.
- **Check Point (CHKP)**: D/E 0.68 from a $2B convertible, and growth of about 1–6%.

Almost every Israeli semicap and software name fails on ROIC below 15%. Camtek and Nova also carry convertibles above the 0.25 D/E limit.

### Cited Findings

**Finalist ranked table** (decimals for percentages; "nv" = not verified this session; FY = FY2025 20-F)

| rank | ticker | price | price_date | mkt_cap_m | net_cash_incl_leases_m | current_ratio | de | fcf_pos_years_of_5 | intang_pct_equity | roic_ttm | roic_5y_median | gross_margin | top_customer_pct | moat_quality | ev_owner_fcf | pe | rev_growth_3y | rev_growth_ttm | driver | red_flags | gates_passed | verdict | score_0_100 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | ITRN | 50.18 | 2026-10-14 | 1178 | 103.7 (ex-leases; 6/30/26, incl. marketable securities) | 2.28 | 0.00 | 5 | 0.22 | 0.289 (FY) | 0.284 | 0.497 | nv | narrow | 16.1 | 20.3 (FY25 EPS; TTM lower) | 0.070 | 0.068 FY25; 0.21 Q2-26 YoY | moderate | Israel geopolitical; BRL/ILS/ARS FX; family control and ~$9.9M/yr related-party pay; growth gate passed on one quarter | A,B,C,D,E | PASS ALL | 80 |
| 2 | YALA | 5.67 | 2026-10-14 | 1735 (ADS 1:1 assumed, nv) | 824.2 (cash + restricted + term deposits + ST inv., 6/30/26; ex-leases; zero debt) | 9.02 | 0.00 | nv (FY25 FCF +135.5) | nv | 0.157 (FY) | 0.187 | 0.673 | nv | narrow | 6.7 | 11.7 | nv (FY25 +0.007) | 0.007 FY25; -0.024 Q2-26 YoY | weak | MENA geopolitical (paying users down); founder control / dual-class (nv); Cayman holding; SBC not deducted | A,B*,C,D | NEAR MISS (E) | 73 |
| 3 | DLO | 14.69 | 2026-10-14 | 4333 | nv (debt 86.7 FY) | 1.47 | 0.15 | nv (FY25 FCF +378.7) | nv | 0.320 (FY) | 0.338 | 0.368 FY; 0.32 Q2-26 | nv | narrow | nv (FCF distorted by merchant float) | 22.0 | nv | 0.466 FY25; 0.56 Q2-26 YoY | strong | payments float/settlement; take-rate compression (0.72% vs 1.07%); EM FX and possible trapped cash (Argentina/Nigeria/Egypt, nv) | A,C(borderline GM),D,E | NEAR MISS (B: CR 1.47; GM trending <0.35) | 70 |
| 4 | NICE | 111.00 | 2026-10-14 | 6707 (ADS 1:1 assumed, nv) | 379.4 (cash & equivalents only; ST investments nv; ex-leases; zero debt) | 1.55 | 0.00 | nv (FY25 FCF +697.6) | 0.78 | 0.142 (FY) | nv | 0.664 | nv | narrow | 9.1 (pre-SBC) | 11.0 | 0.105 | 0.077 FY25 | moderate | Cognigy acquisition doubled intangibles; Israel geopolitical; SBC not deducted | A,D,E | NEAR MISS (B goodwill; C ROIC) | 68 |
| 5 | CHKP | 134.08 | 2026-10-14 | 14158 (Dec-25 shares; ~13.8B after Q2 buyback, est.) | ~2,200 est. (cash/securities/deposits 4,203 at 6/30/26 minus $2B convertible face; ex-leases) | 2.05 | 0.68 | nv (FY25 FCF +1,170) | nv | 0.243 (FY) | nv | 0.867 | nv | wide | nv | 13.4 | nv | 0.063 FY25; 0.01 Q2-26 YoY | weak | $2B convertible; near size ceiling; Israel geopolitical | A,C,D | NEAR MISS (B D/E; E) | 63 |

\*YALA Gate B: net cash, D/E 0 and CR 9.0 all pass. 5-year FCF history, goodwill and auditor history were not verified, but Item 15 is clean (ICFR effective).

**Score allocation** (balance sheet 30 / moat 25 / valuation 25 / runway 20):

| ticker | balance sheet | moat | valuation | runway | total |
|---|---|---|---|---|---|
| ITRN | 27 | 22 | 17 | 14 | 80 |
| YALA | 29 | 19 | 23 | 2 | 73 |
| DLO | 17 | 20 | 15 | 18 | 70 |
| NICE | 17 | 17 | 22 | 12 | 68 |
| CHKP | 16 | 24 | 20 | 3 | 63 |

These are analyst judgments.

**Full screen log**: every other name evaluated, with its FY2025 MetricDuck values unless noted.

| ticker | key values | gate failed | verdict |
|---|---|---|---|
| CAMT | mcap 6,220 (45.83M sh × $135.72); ROIC 0.132; GM 0.505; CR 8.35; D/E 0.84 (convertible); NI 50.7 → P/E 122.6; Q2-26 cash 815.8 | B (D/E), C (ROIC), D (P/E) | FAIL |
| NVMI | ROIC 0.137; GM 0.574; CR 6.28; D/E 0.56 (convertible); rev +0.31; FCF 217.9 | B (D/E), C (ROIC); price not pulled | FAIL |
| SIMO | ROIC 0.100; GM 0.483; FY25 FCF 6.3; Q2-26 revenue 451.0 (+127% YoY) | C (ROIC); re-test on FY2026 | FAIL |
| HIMX | ROIC 0.039; GM 0.306; rev -0.08 | C, E | FAIL |
| TSEM | ROIC 0.060; GM 0.232; FCF -48.9 | B (FCF), C | FAIL |
| INMD | ROIC 0.105; GM 0.785; CR 9.88; no debt; rev -0.06 | C, E | FAIL (clean balance sheet) |
| CLBT | mcap 2,692; ROIC 0.139; GM 0.842; CR 1.56; P/E 34.4; rev +0.186 | C, D | FAIL |
| NYAX | mcap 1,668; ROIC 0.145; GM 0.482; P/E 47.0; rev +0.275 | C, D | FAIL |
| GLBE | ROIC 0.076; GM 0.453; rev +0.278 | C | FAIL |
| PAYO | ROIC 0.111; CR 1.00 (customer funds) | B, C; payments, bank-like flag | FAIL |
| FORTY | ROIC 0.071; GM 0.198; holding company | excluded (conglomerate); C | FAIL |
| MGIC | ticker resolved in MetricDuck to RMTHF (FY2024 data: ROIC 0.131, GM 0.286) | C; listing status nv | FAIL / nv |
| SPNS | latest data FY2024 (ROIC 0.135); no FY2025 filing, consistent with take-private (nv) | not in universe / C | n/a |
| CYBR | latest data FY2024; ROIC -0.049; no FY2025 20-F, consistent with acquisition (nv) | C | n/a |
| WIX | negative equity; debt 1,130; ROIC 0.003 | B, C | FAIL |
| MNDY | ROIC -0.002; GM 0.892; no debt | C | FAIL |
| KRNT | ROIC -0.051 | C | FAIL |
| SSYS | ROIC -0.093 | C | FAIL |
| DAVA | GM 0.251; D/E 0.31 | B, C | FAIL |
| GLOB | ROIC 0.053; rev +0.016 | C, E | FAIL |
| OPRA | ROIC 0.080; rev +0.279 | C | FAIL |
| ALLT | no FY data returned by MetricDuck | nv | not scored |
| RDWR | ROIC 0.024; P/E 51 | C, D | FAIL |
| PERI | net loss; rev -0.117 | C, D, E | FAIL |
| FVRR | ROIC -0.001 | C | FAIL |
| GILT | GM 0.295; ROIC 0.064; defense exposure flag | C | FAIL |
| DSGX (40-F) | ROIC 0.104; GM 0.771; CR 2.16; rev +0.12 | C | FAIL |
| DCBO (40-F) | ROIC 0.441 (tiny equity of 74); CR 1.22 | B (CR) | FAIL |
| VTEX | ROIC 0.066; CR 3.04 | C | FAIL |
| MMYT | negative equity; debt 1,410 (convertibles); ROIC 0.074 | B, C | FAIL |
| LOGI | mcap 14,485 (MetricDuck-computed, so not treated as ADS); ROIC 0.301; GM 0.432; no debt; FY (Mar-26) rev +0.063 | believed to be a 10-K filer, so not an FPI (form type nv); would also fail E on YoY | out of scope |
| UMC | 12.59B ordinary shares × $21.40/ADS; at any plausible ADS ratio (5 or 10, nv) mcap is about $27–54B | A | FAIL |
| JKS | solar; China; mcap ambiguous ($0.43B–1.72B depending on ADS ratio, nv) | not screened in depth (China, low-margin module maker) | n/a |
| ESLT | weapons | excluded (ethics) | n/a |
| EPAM | US 10-K filer | out of scope | n/a |
| STNE / PAGS | bank-like | excluded (banks) | n/a |
| ARCO | restaurants; leveraged | outside sector / B | n/a |
| INFY, ASX, GRMN, WNS | not pulled (INFY and ASX likely above $15B; GRMN is a 10-K filer; WNS reportedly acquired) | nv | not scored |

**Source links**
- ITRN FY balance sheet and cash flow (cash 107.55M, total debt 0, equity 217.56M, goodwill 39.83M, intangibles 8.84M, CR 2.28, FCF 66.8/60.6/63.0/18.6/39.2M for FY25–FY21) — [ITRN 20-F FY2025](https://www.sec.gov/Archives/edgar/data/1337117/000117891326002205/0001178913-26-002205-index.htm); [FY2022 20-F](https://www.sec.gov/Archives/edgar/data/1337117/000117891323001449/0001178913-23-001449-index.htm)
- ITRN ROIC FY25–FY21: 28.86%, 29.52%, 28.43%, 23.40%, 19.66% — [ITRN 20-F FY2025](https://www.sec.gov/Archives/edgar/data/1337117/000117891326002205/0001178913-26-002205-index.htm); [FY2021 20-F](https://www.sec.gov/Archives/edgar/data/1337117/000117891322001592/0001178913-22-001592-index.htm)
- ITRN Q2 2026 (issuer-published) — [Ituran 6-K Ex 99.1](https://www.sec.gov/Archives/edgar/data/0001337117/000117891326004047/exhibit_99-1.htm); [PR Newswire](https://www.prnewswire.com/il/news-releases/ituran-presents-second-quarter-2026-results-302849528.html):
  - revenue $104.8M, +21% YoY;
  - subscription revenue $79.8M, +25%;
  - net income $17.3M, +29%;
  - net cash incl. marketable securities $103.7M, no debt;
  - 2,711,000 subscribers (+41k in the quarter);
  - $10M dividend and $3M buyback.
- ITRN related-party payments FY2025 — [ITRN 20-F FY2025 XBRL](https://www.sec.gov/Archives/edgar/data/1337117/000117891326002205/zk2635065.htm#FFact_0000000000998):
  - Izzy Sheratzky $3.196M, Eyal Sheratzky $2.500M, Nir Sheratzky $2.456M, Gil Sheratzky $1.793M (total ~$9.9M, vs ~$8.3M in FY2024);
  - noncontrolling-interest comprehensive income $2.8M.
- ITRN Item 15: ICFR effective at 12/31/2025; auditor Fahn Kanne & Co. Grant Thornton Israel issued an attestation report — [ITRN 20-F FY2025 Item 15](https://www.sec.gov/cgi-bin/viewer?action=view&cik=0001337117&accession_number=000117891326002205&xbrl_type=v)
- YALA ROIC FY25–FY21: 15.72%, 17.29%, 18.67%, 19.63%, 48.01%. Item 15 ICFR effective, no changes in controls — [YALA 20-F FY2025](https://www.sec.gov/Archives/edgar/data/1794350/000119312526168267/0001193125-26-168267-index.htm)
- YALA Q2 2026 (issuer-published) — [PR Newswire via Finviz](https://finviz.com/news/383015/yalla-group-limited-announces-unaudited-second-quarter-2026-financial-results); [MarketBeat call highlights](https://www.marketbeat.com/instant-alerts/yalla-group-q2-earnings-call-highlights-2026-08-17/):
  - revenue $82.6M vs $84.6M a year earlier, blamed on fewer paying users "attributable to the impact of recent geopolitical events";
  - net income $29.3M vs $36.5M;
  - cash, restricted cash, term deposits and ST investments $824.2M (vs $754.6M at YE25).
- DLO ROIC FY25–FY21: 31.97%, 22.78%, 35.11%, 33.75%, 46.22% — [DLO 20-F FY2025](https://www.sec.gov/Archives/edgar/data/1846832/000207097926000113/0002070979-26-000113-index.htm)
- DLO Q2 2026 (issuer-published) — [dLocal 6-K](https://www.sec.gov/Archives/edgar/data/0001846832/000184683226000031/ex_991-dlocalxearningsxres.htm); [dLocal release](https://dlocal.gcs-web.com/node/7836/pdf):
  - TPV ~$17.7B, +92%;
  - revenue ~$400M, +56%;
  - gross profit $127M, +29%;
  - gross margin 32% vs 39%;
  - take rate 0.72% vs 1.07%;
  - adjusted FCF $69M.
- NICE FY2025 (goodwill +32% and intangibles +154% after the Cognigy deal) — [NICE 20-F FY2025](https://www.sec.gov/Archives/edgar/data/1003935/000100393526000010/0001003935-26-000010-index.htm); [FY2022 20-F](https://www.sec.gov/Archives/edgar/data/1003935/000100393523000005/0001003935-23-000005-index.htm):
  - revenue $2.945B (FY22 $2.181B);
  - net income $612.1M;
  - goodwill $2.44B, intangibles $0.588B, equity $3.877B;
  - cash $379.4M, total debt 0;
  - CR 1.55.
- CHKP Q2 2026 (issuer-published) — [CHKP 6-K](https://www.sec.gov/Archives/edgar/data/0001015922/000117891326003696/zk2635799.htm); [Check Point release](https://www.checkpoint.com/press-releases/check-point-software-reports-2026-second-quarter-financial-results/):
  - cash, marketable securities and ST deposits $4.203B, the rise attributed to "$1.8 billion proceeds from our $2 billion convertible senior notes";
  - revenue $674M, +1% YoY;
  - 2.5M shares repurchased for ~$325M.
- CAMT Q2 2026 (issuer-published) — [StockTitan / Camtek release](https://www.stocktitan.net/news/CAMT/camtek-announces-results-for-the-second-quarter-of-ftsk5uafa4wn.html):
  - revenue $133.2M, +8%;
  - cash, deposits and marketable securities $815.8M;
  - Q3 guidance $158–160M.
- NVMI Q2 2026 (issuer-published) — [Nova release PDF](https://www.novami.com/wp-content/uploads/2026/08/nova-q2-2026-financial-results-20260806.pdf): revenue $255.0M, +16% YoY; GM 56.5%.
- SIMO Q2 2026 (issuer-published) — [SIMO 6-K](https://www.sec.gov/Archives/edgar/data/0001329394/000119312526324391/d114913dex991.htm): revenue $451.0M; GAAP NI $136.1M, helped by an investment gain.
- Peer FY metrics for all other names: MetricDuck `compare_companies` (FY mode), sourced from each company's latest 20-F/40-F/10-K on EDGAR (no single per-row source).
- Prices: MetricDuck `get_stock_price`, end-of-day market-data feed, 2026-10-14 closes.

### Inferences
- **ITRN is the only clean pass.** Its 3-year revenue CAGR (~7.0%, derived from FY22 FCF ÷ FCF margin ≈ $293M) is below 8%, so the growth gate rests on Q2 2026 YoY of +21%. Part of that may be FX (BRL/ILS strength vs USD) or acquisition-driven; this was not verified. Treat ITRN as a "pass with a fragile E".
- **Cash-rich Israeli semicap names (CAMT, NVMI) fail on structure, not on solvency.** Both have net cash, but the convertibles push D/E above 0.25, and MetricDuck ROIC sits around 13–14%. A cash-adjusted ROIC would likely clear 15%; this was not computed.
- **YALA is the deepest-value balance sheet in the set.** Net cash is about 48% of market cap and EV/FCF is about 6.7x, but revenue is shrinking, so it is a value trap risk rather than a compounder.
- **CHKP has fallen to the size ceiling** (~$14.2B on Dec-25 shares). It would be a quality pass except for the voluntary $2B convertible raised to fund buybacks, plus near-zero growth.

### Gaps
- Lease liabilities (IFRS 16 / ASC 842) were not extracted for any finalist. The net-cash figures exclude leases, but for ITRN, YALA and NICE leases are very likely immaterial relative to cash (nv).
- SBC was not deducted from FCF for any name, so EV/owner-FCF is overstated for NICE, CHKP and DLO in particular.
- 5-year FCF history, goodwill and intangibles, and auditor tenure were verified only for ITRN (FCF and intangibles). Auditor-change history over 2 years was not checked for any name.
- top_customer_pct was not found for any finalist; the 20-F concentration text was not read.
- ADS ratios were not verified for YALA, NICE, UMC and JKS. NVMI was not priced (it fails on fundamentals anyway). INFY, ASX, WNS and GRMN were not pulled.

## Forensic check of the top 3–6

### Takeaway
- **ITRN** has the cleanest forensic profile: zero debt since FY2023, five years of positive FCF, intangibles at 22% of equity, ICFR effective with an auditor attestation, and a tiny noncontrolling interest. The main governance issue is that the Sheratzky family received about $9.9M in 2025 (≈17% of net income).
- **YALA**: cash is verified and controls are clean, but the operating model is in decline.
- **DLO**: the balance sheet is a payments float (current ratio below 1.5).
- **NICE**: an acquisition-heavy balance sheet.
- **CHKP**: carries $2B of convertibles.

### Cited Findings

**ITRN**
- Total debt fell from $67.2M (FY21) to $0 (FY25). Cash rose from $27.9M (FY22) to $107.6M (FY25). Equity grew from $132.5M to $217.6M while dividends rose to $37.6M in FY25 (payout 65%). — [ITRN 20-F FY2025](https://www.sec.gov/Archives/edgar/data/1337117/000117891326002205/0001178913-26-002205-index.htm)
- MetricDuck's cash-flow rows for FY2025 leave $16.3M of operating cash flow (18%) unexplained, because SBC and other operating rows are untagged. This is a data gap, not evidence of a problem, but OCF quality was not reconciled. — [ITRN 20-F FY2025](https://www.sec.gov/Archives/edgar/data/1337117/000117891326002205/0001178913-26-002205-index.htm)
- Related-party payments to four Sheratzky family members totalled ~$9.9M in 2025, up from ~$8.3M in 2024 and ~$6.8M in 2023. There is also a small office-related monthly expense to director Yehuda Kahane. — [ITRN 20-F FY2025 XBRL](https://www.sec.gov/Archives/edgar/data/1337117/000117891326002205/zk2635065.htm#FFact_0000000000998)
- ICFR was effective at 12/31/2025, with an auditor attestation from Fahn Kanne & Co. Grant Thornton Israel. No going-concern or material-weakness language appears in Item 15. — [ITRN 20-F Item 15](https://www.sec.gov/cgi-bin/viewer?action=view&cik=0001337117&accession_number=000117891326002205&xbrl_type=v)

**YALA**
- ICFR effective with no control changes. Cash etc. was $824.2M at 6/30/26. — [YALA 20-F FY2025](https://www.sec.gov/Archives/edgar/data/1794350/000119312526168267/0001193125-26-168267-index.htm); [Q2 release](https://finviz.com/news/383015/yalla-group-limited-announces-unaudited-second-quarter-2026-financial-results)

**DLO**
- Current ratio 1.47; D/E 0.15; total debt $86.7M. FCF of $378.7M versus NI of $196.8M suggests merchant-settlement timing is inflating FCF. — MetricDuck FY2025 ([DLO 20-F](https://www.sec.gov/Archives/edgar/data/1846832/000207097926000113/0002070979-26-000113-index.htm)); [Q2-26 release](https://dlocal.gcs-web.com/node/7836/pdf)

**NICE**
- Intangibles + goodwill are 78% of equity; ST debt fell from $458.8M (FY24) to 0 (FY25), which suggests the convertible was repaid; current assets fell from $2.50B to $1.38B as cash funded the Cognigy deal. — [NICE 20-F FY2025](https://www.sec.gov/Archives/edgar/data/1003935/000100393526000010/0001003935-26-000010-index.htm)

**CHKP**
- $2B convertible, with net proceeds of $1.8B after capped calls; Q2-26 operating cash flow was $170M vs $262M a year earlier. — [CHKP 6-K](https://www.sec.gov/Archives/edgar/data/0001015922/000117891326003696/zk2635799.htm)

### Inferences
- **ITRN verdict: forensically clean, with a governance haircut.**
  - The family-controlled structure and rising related-party pay are the main watch items.
  - Cash appears to be held largely in Israel and Brazil. Brazil is not a restricted jurisdiction, but BRL convertibility and FX matter (nv).
- **YALA verdict:** cash looks real. The risk is operational and geopolitical, not balance-sheet.
- **DLO verdict:** not "bulletproof" in the protocol's sense. Its liquidity depends on the float.
- **NICE verdict:** solvent, but not asset-light on a tangible basis.
- **CHKP verdict:** net cash still about +$2.2B (est.), but the leverage was elective.

### Gaps
- ITRN leases footnote, major shareholders (exact family stake %), and cash by country were not read.
- DLO cash and trapped-cash disclosure (Argentina, Nigeria, Egypt) was not read.
- Auditor-change checks over 2 years were not done for any name.

## Growth driver and thesis-killer for each

### Takeaway
ITRN's driver is subscriber growth in stolen-vehicle-recovery and telematics in Israel and Brazil. Its thesis-killer is OEM-embedded connectivity displacing aftermarket units, together with Israel and Brazil macro and FX.

### Cited Findings

| ticker | growth driver | thesis-killer | source |
|---|---|---|---|
| ITRN | subscriber base at 2,711,000 (+41k in Q2-26), with subscription revenue +25% YoY | OEM-native connected-car platforms making aftermarket telematics obsolete; Israel war risk; BRL depreciation; family extracting value via related-party pay | [Ituran 6-K](https://www.sec.gov/Archives/edgar/data/0001337117/000117891326004047/exhibit_99-1.htm) |
| YALA | growth in games revenue ($34.2M in Q2-26) | continued paying-user decline from MENA geopolitics; app-store or regulatory action in Gulf states | [Yalla Q2 release](https://finviz.com/news/383015/yalla-group-limited-announces-unaudited-second-quarter-2026-financial-results) |
| DLO | emerging-market cross-border payments (TPV +92%, FY TPV guidance +60–70%) | take-rate compression continuing (0.72% vs 1.07%); EM capital controls or currency crises | [dLocal release](https://dlocal.gcs-web.com/node/7836/pdf) |
| NICE | CX-AI and cloud (Cognigy acquisition) | AI agents commoditising contact-centre seats; impairment of acquired goodwill | [NICE 20-F](https://www.sec.gov/Archives/edgar/data/1003935/000100393526000010/0001003935-26-000010-index.htm) (driver is analyst inference) |
| CHKP | buybacks plus platform consolidation | revenue stagnation (+1% Q2-26) while leverage rises | [Check Point release](https://www.checkpoint.com/press-releases/check-point-software-reports-2026-second-quarter-financial-results/) |

### Inferences
- **ITRN** is a narrow-moat compounder priced at a fair multiple (~16x EV/FCF), not a deep bargain. Upside requires the 20%+ growth seen in Q2 2026 to persist beyond FX effects.
- **The best cheap-plus-bulletproof pair for further work is ITRN (pass) and YALA (value, failed on runway).** NVMI and SIMO are the names to re-test if the screen ever relaxes the convertible-debt and ROIC rules: both have strong growth and net cash.

### Gaps
- Sources of ITRN's Q2 revenue growth (organic vs FX vs acquisition) were not decomposed.
- NICE's growth driver is not sourced from management commentary in this session.
