# GNTX sources (Gentex Corporation), collected 2026-11-28

Market date 2026-11-27 (Friday, half-day session). Every number below carries its source. Estimates are labelled.

## Price, size and trading
| Item | Value | Source |
|---|---|---|
| Close | $19.87 on 2026-11-27 | Massive grouped daily bar 2026-11-27 (`screens/2026-11-28-watchlist-expansion/grouped-closes-2026-11-27.csv`); same as the last row of the 2-year daily pull (`watchlist/bars_2y/GNTX.csv`) |
| Shares outstanding | 205,342,546 at 2026-09-30 (215.45M at 2025-12-31, 10-K balance sheet: 215,445,024) | 10-Q Q3 2026, [0000355811-26-000065](https://www.sec.gov/Archives/edgar/data/355811/000035581126000065/gntx-20260930.htm) (balance sheet) |
| Market value | $4,080.16M = 205.342546M x $19.87 | computed |
| 20-day average trading | $54.01M a day (2026-10-30..2026-11-27) | Massive daily bars, mean of volume x VWAP (`screens/2026-11-28-watchlist-expansion/massive-2y-summary.csv`) |
| 20-day price move | $19.87 vs $20.07 on 2026-10-28: -1.0% | Massive daily bars (`watchlist/bars_2y/GNTX.csv`); under 15%, no cause needed |

## Balance sheet (10-Q Q3 2026, 2026-09-30)
| Item | Value | Source |
|---|---|---|
| Cash and equivalents | $136,444,273 | 10-Q balance sheet |
| Short-term investments | $9,225,472 = corporate bonds 7,848,553 + municipal bonds 489,154 + other debt obligations 887,765 | 10-Q fair-value table (XBRL InvestmentsFairValueDisclosure) |
| Long-term investments (debt securities) | $103,412,883 = asset-backed 30,467,188 + corporate bonds 56,750,064 + municipal bonds 16,195,631 | same |
| Debt | $0 (short-term debt $0; no long-term debt) | 10-Q balance sheet |
| Debt securities | $112.64M = 9.225472 + 103.412883 | computed |
| Net cash | **$249.08M** = 136.444273 + 9.225472 + 103.412883 - 0 (venture and equity stakes not counted: estimate leaves them out) | computed |
| Enterprise value | $3,831.08M = 4,080.16 - 249.08 | computed |
| Goodwill / intangibles | $360.85M / $180.79M (goodwill $357.21M at 2025-12-31, after the VOXX acquisition of 2025-04-01) | 10-Q; 10-K FY2025 legal and acquisition notes |

## Income and cash flow (10-Ks and the Q3 2026 10-Q)
| Year | Revenue $M | Operating margin | FCF $M (OCF - capex) | Stock pay $M | FCF after stock pay $M | margin |
|---|---|---|---|---|---|---|
| FY2023 | 2,299.22 | 21.56% | 353.57 = 537.25 - 183.68 | 39.20 | 314.37 | 13.67% |
| FY2024 | 2,313.31 | 19.87% | 353.54 = 498.21 - 144.67 | 39.54 | 314.00 | 13.57% |
| FY2025 | 2,534.27 | 18.70% | 458.04 = 587.13 - 129.09 | 36.65 | 421.39 | 16.63% |
| TTM to 2026-09-30 | 2,618.85 | 19.10% (MetricDuck TTM) | 449.39 = 531.29 - 81.90 | 39.83 | 409.56 | 15.64% |

- Sources: FY2023 10-K [0000355811-24-000011](https://www.sec.gov/Archives/edgar/data/355811/000035581124000011/gntx-20231231.htm), FY2024 10-K [0000355811-25-000009](https://www.sec.gov/Archives/edgar/data/355811/000035581125000009/gntx-20241231.htm), FY2025 10-K [0000355811-26-000010](https://www.sec.gov/Archives/edgar/data/355811/000035581126000010/gntx-20251231.htm), Q3 2026 10-Q [0000355811-26-000065](https://www.sec.gov/Archives/edgar/data/355811/000035581126000065/gntx-20260930.htm). TTM = FY2025 + 9M 2026 - 9M 2025: OCF 587.126291 + 405.787072 - 461.627573 = 531.285790; capex 129.088778 + 56.229828 - 103.418837 = 81.899769; stock pay 36.649818 + 29.776398 - 26.596685 = 39.829531; revenue 2,534.268965 + 1,974.452482 - 1,889.867355 = 2,618.854091.
- Earlier FCF (OCF - capex): FY2020 $412.79M, FY2021 $293.33M, FY2022 **$191.77M** (338.20 - 146.43, the 5-year trough), MetricDuck get_metric_history fcf FY (10-Ks).
- TTM capex ($81.90M, 3.1% of revenue) is below the 2026 guidance of $100-115M: the year-3 margins below assume capex back near 4% of revenue.
- Dividends: $0.48 a share in each of FY2023-2025; FY2025 dividends paid $105.45M; buybacks $315.50M (FY2025 cash flow statement).
- Interest on net cash (estimate): 249.08 x 4.0% x (1 - 16%) = $8.37M after tax, removed from FCF so cash is not counted twice (skill, "Traps"): **fcf0 = 409.56 - 8.37 = $401.19M**. The 4.0% yield is an estimate; the 16% tax rate is the low end of the 2026 guidance (16%-16.5%).
- EV / FCF after stock pay today: 3,831.08 / 409.56 = 9.35x (9.55x on fcf0).
- Dividend share of FCF: $0.48 x 205.34M = $98.56M / 401.19 = 0.246 -> `dividend_payout_of_fcf` 0.25 (estimate).

## Growth: organic and guidance
- TTM revenue growth +7.71% (2,618.85 vs 2,431.50 TTM to 2025-09-30), but VOXX was acquired on 2025-04-01 (10-K FY2025 legal note): the TTM to 2025-09-30 holds 2 quarters of VOXX and the latest TTM holds 4, so organic growth is lower than 7.7% (not measured separately: **estimate**).
- Q3 2026 release (8-K 2026-10-23, [0000355811-26-000060](https://www.sec.gov/Archives/edgar/data/355811/000035581126000060/gntx-20261023.htm), Issuer-published):
  - Q3 net sales $647.7M vs $655.2M a year earlier; about $35M below the company's beginning-of-quarter forecast (customer issues, delayed launches); gross margin 33.4% vs 34.4% (precious-metal costs).
  - Headwinds named: China, the VW program loss ($37.5M year to date), precious metals, memory and electronic component supply.
  - **2026 guidance:** revenue about $2.65B (was $2.65-2.75B); gross margin 34.0%-34.5% (was 34.5%-35.5%); operating expenses $395-410M; tax 16%-16.5%; capex $100-115M; D&A $100-105M.
  - **2027 revenue outlook kept at $2.80-2.90B**, assuming light-vehicle production in its primary markets down about 1%.
  - Buybacks: 5.7M shares in Q3 at $23.44 ($132.6M); 11.6M shares year to date at $23.28 ($270.2M); 24.3M shares left on the authorization.
  - New products named: dimmable visor (launch late 2027), large area device, first PCBA award (production 2029). What management says is a claim, not a fact.

## Peers (MetricDuck compare_companies, latest close 2026-11-27; headline FCF before stock pay)
| | GNTX | ALV | APTV | BWA | LEA | VC |
|---|---|---|---|---|---|---|
| FCF yield at close | 11.01% | 8.45% | 5.06% | 11.35% | 13.93% | n/a |
| Price / FCF (1 / yield) | 9.1x | 11.8x | 19.8x | 8.8x | 7.2x | n/a |
| EV/EBITDA at close | 6.53x | 7.20x | 4.86x | 8.36x | 4.64x | 6.01x |
| Operating margin (TTM) | 19.10% | 9.05% | 8.68% | 5.41% | 3.68% | 5.22% |
| ROIC | 16.70% | 15.41% | 6.53% | 5.78% | 8.95% | 9.17% |
| Debt / equity | 0.00x | 0.79x | 0.61x | 0.53x | 0.55x | 0.23x |

GNTX's own history (estimate from the anchors in `prices.csv` and FCF after stock pay of the prior fiscal year): at the 2024-03-05 high of $37.10 the market value was about 27x FY2023 FCF after stock pay; at the 2025-04-08 low of $20.83 about 15x FY2024; today 9.35x EV / TTM.

## Insiders (Massive, 2026-11-28; `screens/2026-11-28-watchlist-expansion/GNTX-insiders.md`)
- No open-market purchases since 2025-11-27; sales of $2.16M (2026-02-17, 5 sellers) and $0.63M (2026-04-30..05-15).
- Current officers and directors hold small stakes (CEO 255,162 shares, 0.12%; CFO 73,310 shares, 0.03%).

## 5-year drawdown (`prices.csv`, `watchlist/drawdowns/GNTX.csv`, `screens/2026-11-28-watchlist-expansion/drawdowns-5y.md`)
- MetricDuck windows 2021-11-26..2023-05-26 and 2023-05-27..2024-11-28 (IEX closes), Massive 2024-11-29..2026-11-27.
- `python3 tools/drawdown.py coverage/GNTX/prices.csv`: **worst_drawdown_2y -0.4385**, i.e. -43.85% ($37.10 on 2024-03-05 to $20.83 on 2025-04-08), drawdown_since 2021-11-26 (5.0 years). The 2-year window alone shows -39.81% ($31.15 on 2024-12-10 to $18.75 on 2026-11-20).

## Market risk (`python3 tools/portfolio_stress.py`, 2026-11-28; daily closes in `watchlist/bars_2y/`)
- Beta to SPY 0.62 (499 days); downside beta 0.53 (59 days with SPY down 1% or more).
- Correlation with the 12 other valued names: highest AX 0.38, TROW 0.37, SEIC 0.30, NMIH 0.27; no pair at 0.60 or above, so GNTX joins no cluster.
- Crisis templates (beta / downside beta): 1973-74 -27% / -23%, 2008 -32% / -27%, 2022 -13% / -11%; engine Bad case -33%; real worst 2-year fall -44%.

## Next event
- Q4 FY2026 results, **2027-01-29 (est.)**: last year's FY2025 results 8-K 2026-01-30 (MetricDuck get_company_events) + 52 weeks (the Friday one year after). Outside 30 days: no implied move needed yet.

## Ethics searches (2026-11-28; one search per regulator)
| Where (search words, date) | Finding | Date | Deceptive practice? | Counts until |
|---|---|---|---|---|
| 10-Q Q3 2026 legal note (points to 10-K Item 3) and 10-K FY2025 Item 3 | No material pending proceedings; VOXX legacy matters and royalty audits carried as acquisition liabilities; no regulator named | 2026-02-24 | No | — |
| SEC: `"Gentex Corporation" site:sec.gov litigation OR "administrative proceeding"` (web, 2026-11-28) | Settled cease-and-desist order, Release 34-96819, File 3-21296: bonus-accrual reductions in 2015-2018 let reported EPS meet analyst estimates; books-and-records, internal-controls and reporting violations; $4.0M penalty (company) and $75,000 (Kevin Nash, then chief accounting officer, now CFO); neither admitted nor denied ([AP summary](https://www.sec.gov/enforce/34-96819-s), [order](https://www.sec.gov/files/litigation/admin/2023/34-96819.pdf), [8-K 2023-02-07](https://www.sec.gov/Archives/edgar/data/355811/000035581123000005/gntx-20230207.htm)) | 2023-02-07 | Not classified: it is outside the 3-year lookback either way (it would count until 2026-02-07). Recorded as a governance flag: the officer named is still CFO | 2026-02-07 (expired) |
| FTC: `"Gentex" site:ftc.gov cases` (web, 2026-11-28) | None found | — | — | — |
| CFPB: `"Gentex" site:consumerfinance.gov enforcement` (web, 2026-11-28) | None found (results were other companies) | — | — | — |
| State attorneys general: `"Gentex Corporation" "attorney general" settlement deceptive` (web, 2026-11-28) | None found | — | — | — |
| Industry regulator, NHTSA (vehicle safety): `"Gentex Corporation" NHTSA recall OR "consent order" OR penalty 2024 2025 2026` (web, 2026-11-28) | None found | — | — | — |
| Foreign regulators | None named in the 10-K or 10-Q legal notes | — | — | — |

Banned categories: none (auto-dimming mirrors and electronics, premium audio, aerospace dimmable windows, fire protection, biometrics; no weapons business named in the 10-K revenue categories).

## Scenario build sheet (written before the first engine run, 2026-11-28)
Base: revenue $2,618.85M (TTM), fcf0 $401.19M after stock pay and interest. Year-3 margin = FCF after stock pay / revenue = OCF margin - capex - stock pay. Multiples are EV / FCF after stock pay (our basis). Chances and multiples are judgment.

| Scenario | Chance | Revenue path | Year-3 margin build | Year-3 multiple (why) | Shares a year |
|---|---|---|---|---|---|
| Bad | 25% | -6% in year 1 (a global production fall plus more program losses like VW and China), 0% by year 3 | OCF 14.5% - capex 4.0% - stock pay 1.5% = **9.0%**, the FY2022 trough level (FY2022 FCF $191.77M before stock pay) with precious-metal costs not recovered | **8x**: LEA 7.2x and BWA 8.8x price / headline FCF today | -2% (buybacks slow) |
| Weak | 25% | +3% in year 1 (below the $2.80B low end of the 2027 outlook), +3% by year 3 | OCF 18.5% - capex 4.0% - stock pay 1.5% = **13.0%**, below FY2023-2024 (13.6%-13.7%) | **11x**: near ALV's 11.8x | -3% |
| Expected | 35% | +7% in year 1 = the $2.80B low end of the 2027 outlook (guidance was cut once in 2026 and Q3 missed the company's forecast), +5% by year 3 | OCF 20.5% - capex 4.0% - stock pay 1.5% = **15.0%**, below TTM 15.64% and FY2025 16.63% (metals, capex back to guidance) | **13x**: between today's 9.35x and the 2025-04 low of about 15x | -3.5% (2026 year to date: 11.6M shares, about 5% of the count in 9 months) |
| Strong | 15% | +9% in year 1 (2027 outlook midpoint $2.85B), +8% by year 3 (dimmable visor from late 2027, large area devices, PCBA from 2029) | OCF 22.5% - capex 4.0% - stock pay 1.5% = **17.0%**, near FY2025 | **16x**: at the low end of the 15x-27x range of the last 3 years (2025 low to 2024 high) | -4% |

Checks: the Bad case cuts both margin and multiple while capex falls with revenue (it stays 4% of revenue, so a $96M-a-year spend on $2.40B of revenue); the Expected case does not beat the company's 2027 outlook (it takes its low end).

## Engine run 1 (2026-11-28), inputs frozen
`python3 -m engine coverage/GNTX/model.json`: WATCH. Expected 16.7%/yr, compounded 12.6%/yr, buy-below 20.76 (price 19.87 passes gates 2 and 3); gate 4 fails: Bad case -33% vs the real -44%; no buy window (the Bad case is as bad as history only at 23.87 or above). With year-3 multiples 20% lower: expected 10.2%/yr, buy below 17.47.

`python3 tools/base_rates.py GNTX`: exit FCF yields 12.50% / 9.09% / 7.69% / 6.25% (all above r_f - 1%); Expected revenue CAGR 6.0% nominal, 65.7% of its size class at or above (not top-decile); **FLAG skew**: 16.7%/yr with the Strong case, 11.5%/yr without (Strong is 26% of E[V]). Answer: the hurdle does depend on Strong; this is one more reason the engine's WATCH is right, and no input is changed for it.

## Compounder score evidence (2026-11-28; judgment from the figures above)
| Subscore | Points | Evidence |
|---|---|---|
| ROIIC and runway (of 30) | 15 | ROIC 16.70% (best of 6 peers) but operating income fell from $495.73M (FY2023) to $473.94M (FY2025) on more revenue: incremental returns are weak; capex about 4% of revenue |
| FCF quality (of 20) | 15 | FCF after stock pay positive every year FY2020-FY2025 (trough FY2022 $191.77M before stock pay); stock pay 1.5% of revenue; FY2025 FCF $458.04M vs net income $384.84M |
| Moat trajectory (of 20) | 11 | Operating margin 19.10% vs peers 3.68%-9.05%, but falling (21.56% -> 18.70%) with program losses (VW) and China pressure |
| Owner alignment (of 15) | 5 | Insiders hold small stakes and only sold in the last year; the 2023 SEC accrual order names the current CFO; buybacks are large ($315.50M in FY2025) |
| Variant and catalyst (of 15) | 9 | The price assumes FCF -3.0% a year for 10 years at a 10% discount (engine) against a kept 2027 outlook of $2.80-2.90B; dated test: Q4 results 2027-01-29 (est.) |

Kill switches: (1) FCF after stock pay below 12% of revenue over 4 trailing quarters (TTM now 15.64%); (2) the 2027 revenue outlook cut below $2.80B, or 2027 revenue below $2.70B; (3) gross margin below 32% in two straight quarters (Q3 2026: 33.4%).

## Changes after the first run
None.

## v2.1 migration (2026-12-02; user decision: GNTX is the first legacy model moved to the v2.1 Gate 4)
No scenario input changed (chances, growth, margins, multiples, share changes and the dividend share are the frozen 2026-11-28 build sheet). New: `historical_trough`, `fmv_config`, `mc_config`; the price moves to the latest close, **$19.89 on 2026-12-01** (Massive grouped daily bar, `watchlist/prices/2026-12-01.csv`; added to `prices.csv`, which leaves the drawdown unchanged: −0.4385 since 2021-11-26).

### Trough multiple, from primary filings (`historical_trough`)
| Item | Value | Source |
|---|---|---|
| Trough close | $20.83 on 2025-04-08 (the low of the worst 2-year fall) | `prices.csv` (Massive daily bars) |
| Shares | 224,817,117 at 2025-03-31 (balance sheet) | 10-Q Q1 2025, [0000355811-25-000029](https://www.sec.gov/Archives/edgar/data/355811/000035581125000029/gntx-20250331.htm), filed 2025-05-06 |
| Cash and equivalents | $286,558,598 at 2025-03-31 | same |
| Debt securities | short-term $9,512,428 = 2,879,688 asset-backed + 750,500 CDs + 4,174,845 corporate + 903,473 municipal + 803,922 other; long-term $100,165,221 = 32,523,142 asset-backed + 42,793,418 corporate + 24,848,661 municipal (the $48,478,560 VOXX common stock left out, as equity stakes are) | same, XBRL InvestmentsFairValueDisclosure |
| Debt | $0 | same |
| VOXX paid on 2025-04-01 | cash consideration $148,256,998 less cash acquired $9,077,136 = $139,179,862 | 10-Q Q2 2025, [0000355811-25-000041](https://www.sec.gov/Archives/edgar/data/355811/000035581125000041/gntx-20250630.htm), XBRL PaymentsToAcquireBusinessesGross, CashAcquiredFromAcquisition |
| Net cash on the trough date (estimate) | $257.056385M = 286.558598 + 9.512428 + 100.165221 − 139.179862 (cash flow and buybacks between 2025-04-01 and 2025-04-08 not known) | computed |
| Market value and EV | $4,682.94M = 20.83 × 224.817117; EV $4,425.88M | computed |
| FCF after stock pay the market knew | FY2024 $314.00M = 498.21 − 144.67 − 39.54 (Q1 2025 was filed on 2025-05-06, after the trough) | FY2024 10-K, table above |
| **Trough EV / FCF after stock pay** | **14.10x** = 4,425.88 ÷ 314.00 (13.65x on the pre-deal net cash, $396.24M: 4,286.70 ÷ 314.00) | computed; the model's own basis |
| Net cash per share then and now | 1.1434 = 257.056385 ÷ 224.817117; now 1.2130 = 249.08 ÷ 205.342546; change +0.0696 | computed |
| Floor | (20.83 + 0.0696) × 1.05 = 21.94; the Bad case's year-3 value $13.40 passes; Bad 8x vs trough 14.1x passes too | engine |
This replaces the rough "about 15x FY2024" in Peers above (market value, not EV, on an estimated share count).

### FMV_0 inputs (`fmv_config`)
| Input | Value | Basis |
|---|---|---|
| Cash; other cash | $136.444273M; $112.638355M of debt securities (9.225472 + 103.412883) | 10-Q Q3 2026 (Balance sheet above); with no debt the waterfall's net cash is the model's $249.08M |
| Cash haircut | **0%** base (0% / 40% / 60% shown) | JUDGMENT: no controlling holder, and FY2025 buybacks $315.50M plus dividends $105.45M = $420.95M returned 99.9% of FCF after stock pay ($421.39M): no trapped cash |
| Tax rate | 16% | low end of the 2026 guidance (16%-16.5%, 8-K 2026-10-23) |
| EBIT margins | Bad 10.99%, Weak 15.88%, Expected 18.32%, Strong 20.76% | JUDGMENT: each scenario's FCF margin × 1.2212, today's ratio of operating margin to FCF-after-stock-pay margin (19.10% ÷ 15.64%), held constant; Expected 18.32% sits near FY2025's 18.70%, Strong near FY2023's 21.56% |
| EV / EBIT | multiple × (1 − 16%): 6.72x, 9.24x, 10.92x, 13.44x | engine/fmv.py default |
| Contingent reserve, warrants | none | 10-K FY2025 Item 3: no material pending proceedings; no warrants |
| Ke | **9.93%** = r_f 4.93% (2026-11-30) + beta 1.0 × ERP 5.0% + small-cap premium 0 (not applicable: Core Tier, $4,080.16M) + governance 0bp | beta 1.0 is the house JUDGMENT floor (measured 0.62 would give 8.03%); governance 0bp is JUDGMENT (no control or related-party pricing; the 2023 SEC accrual order is in the report's management section) |
| 5-year DCF | terminal growth 2.0% (JUDGMENT, below the 2.67% 10-year inflation expectation); ROIC now 16.70%; sector median ROIC **8.95%** = median of ALV 15.41, APTV 6.53, BWA 5.78, LEA 8.95, VC 9.17 (Peers above) | MetricDuck `compare_companies` |

### Monte Carlo inputs (`mc_config`; JUDGMENT)
Centred on the engine's probability-weighted inputs: year-1 growth 3.05% (triangular −10% / +7% / +12%, mean 3.0%), year-3 growth 3.70% (triangular −3% / +4% / +10%, mean 3.67%), year-3 margin 13.3% (truncated normal sd 3% on 7%-19%: below FY2022's 9% trough level and above FY2025's 16.63%), year-3 multiple 11.7x (sd 2.8x on 6x-18x: below LEA's 7.2x, under the 2025 trough's 14.1x and 2024's 27x), share change −3.075% a year (−3% ± 1% on −5% to 0%; 11.6M shares, 5.38% of the 2025-12-31 count, bought in 9 months of 2026); correlations as SBC's (growth with margin 0.6, with multiple 0.4); no FX (US dollar reporter); seed 42, 10,000 paths. Values on the engine's basis: year-3 price plus dividends paid (`engine/montecarlo.py` carries the 25% payout since 2026-12-02).

### Engine and Monte Carlo (2026-12-02)
`python3 terminal.py value GNTX --mc --pdf`: **BUY**: every gate passes (v2.1 floor $13.40 vs $21.94; loss budget 5% × −33% = −1.63% vs −2.5%; event 2027-01-29 is 59 days out). Buy window: at or below $20.76. FMV_0 $29.21 deterministic base, $24.38 weighted; Monte Carlo FMV_0 P50 $22.24, mean $23.17.
- Cross-check arithmetic: the Monte Carlo mean year-3 value $29.858 gives (29.858 ÷ 19.89)^(1/3) − 1 = **14.5% a year**, under the 15% hurdle; its buy-below equivalent $19.63 is 1.3% under the price (19.89 ÷ 19.632136 − 1 = 0.0131); the FMV buy-below at the P50 ($19.42) is 2.4% under it (19.89 ÷ 19.422612 − 1 = 0.0241). The Expected case sits at percentile 79.4 (CALIBRATION WARNING).
- 20-day price move: $20.56 (2026-11-02) to $19.89 (2026-12-01) = −3.3% (`watchlist/bars_2y/GNTX.csv`): under 15%, no cause needed.
- Bad case vs the trough: 13.40 ÷ 20.83 − 1 = −35.7% (about 36% below). Engine buy-below vs price: 20.76 ÷ 19.89 − 1 = +4.4%.
- VOXX's first quarter inside Gentex (2025-04-01..2025-06-30): revenue $78.8M, net loss $4.0M (10-Q Q2 2025, [0000355811-25-000041](https://www.sec.gov/Archives/edgar/data/355811/000035581125000041/gntx-20250630.htm), XBRL BusinessCombinationProFormaInformationRevenueOfAcquireeSinceAcquisitionDateActual and ...EarningsOrLossOfAcquireeSinceAcquisitionDateActual).

### Changes after the first run
2026-12-02: price 19.87 (2026-11-27) → 19.89 (2026-12-01), a re-pricing at the latest close; v2.1 blocks added. No scenario input changed; the rating moves from WATCH to BUY only because Gate 4 changed (user decision).

### v3 (2026-12-02): fair value vs price
The system now has one measurement (user brief, 2026-12-02): fair value today = the model's 3-year value per share ÷ (1 + cost of equity)³, with one Monte Carlo (`engine/value.py`). The v2.1 blocks (`historical_trough`, `fmv_config`, `mc_config`) were removed from `model.json` (the trough multiple of 14.10x above stays as research, not as an input); the cost of equity is the default 9.93% (4.93% + 1.0 × 5.0%). No scenario input changed. Result at $19.89 (2026-12-01): median fair value $22.42, 80% range $11.86–$35.95, 60% chance worth more than the price, **FAIRLY VALUED** (`fair_value.md`).
