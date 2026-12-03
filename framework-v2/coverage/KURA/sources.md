# KURA sources (Kura Oncology, Inc.), collected 2026-12-03 (market date 2026-12-02)

Research only, not advice. Filing: 10-Q Q3 2026, [0001193125-26-455455](https://www.sec.gov/Archives/edgar/data/1422143/000119312526455455/kura-20260930.htm) (filed 2026-11-10), read through MetricDuck.

## Is the name allowed?
| Check | Result | Source |
|---|---|---|
| Category | Oncology drug developer (menin inhibitor ziftomenib / KOMZIFTI). Not a banned category; biotech is allowed. | 10-Q |
| Regulator finding of deceptive practice, last 3 years | **None found.** Searches (2026-12-03): "Kura Oncology SEC FTC FDA warning letter OR untitled letter OR settlement deceptive". Found: an FDA CDER letter (ref. CDER-2024-127, [fda.gov](https://www.fda.gov/media/177634/download)) on possible late clinical-trial results reporting for an older Phase 2 tipifarnib study (a registration-reporting matter, not a finding of deception); an earlier FDA partial clinical hold on KO-539 (safety). 10-Q legal proceedings: none material. | web, 10-Q `legal_proceedings` |
| Limit | No dedicated search of the FDA OPDP untitled-letter database was run. Re-check at the next refresh. | |

## Filed figures
| Item | Value | Source |
|---|---|---|
| Close | $8.61 on 2026-12-02 | Massive `/v2/aggs/ticker/KURA/prev` and grouped daily bar 2026-12-02 |
| Shares outstanding | 91.873M at 2026-09-30 | 10-Q balance sheet (MetricDuck `get_financials` raw_data) |
| Shares sold after quarter end | 687,758 to TPC (Oberland affiliate) at $7.27 on 2026-11-09 ($5.0M) | 10-Q `mda_liquidity` |
| **shares_mn** | **92.56M** = 91.873 + 0.688 | computed |
| Options, RSUs, PSUs, warrants, ESPP rights | ~23.661M excluded from diluted EPS (anti-dilutive); split by strike not read. Hercules warrants: 26,078 at $14.38. Proxy: `share_change` 4%/yr | 10-Q `footnote_eps`, `footnote_equity` |
| Cash, equivalents and short-term investments | $492.1M at 2026-09-30 | 10-Q `mda_liquidity` |
| Debt after quarter end | Oberland loan $50.0M drawn 2026-11-09; Hercules $10.0M repaid the same day; royalty participation on US ziftomenib sales from 2028-10-01, capped at 20% of principal funded ($10M on $50M) | 10-Q `mda_liquidity` |
| Operating cash used | $202.847M in 9M 2026 (Q1 $85.85M, Q2 $62.55M, Q3 $54.44M) | 10-Q, MetricDuck raw_data |
| Revenue Q3 2026 | Product (KOMZIFTI, US) $13.922M; collaboration $8.917M. 9M product $28.81M | 10-Q `mda_results_operations` |
| R&D Q3 2026 | $66.878M (ziftomenib $37.16M, darlifarnib $8.853M) | 10-Q |
| Kyowa Kirin deal | $595.8M received to date; US profits and losses shared 50/50; ex-US exclusive licence with tiered double-digit royalties; $693.0M further milestones possible in the existing field, $228.0M more if the field is expanded | 10-Q `footnote_revenue` |
| Anticipated milestones | "the anticipated $180.0 million in collaboration milestone payments" (company statement, not yet earned) | 10-Q `mda_liquidity` |
| Runway (company) | Cash funds the plan "into 2028"; with the milestones and Oberland capacity, beyond KOMET-017 topline in 2028 | 10-Q `mda_liquidity` |
| ATM | Shelf expired 2026-11-02; amended agreement removes the $150M cap; new $150M shelf planned | 10-Q `footnote_equity` |
| KOMET-017 | Two Phase 3 trials (intensive 7+3, non-intensive ven/aza), newly diagnosed NPM1-m / KMT2A-r AML; topline (MRD-negative CR, intensive) **2028** | 10-Q `mda_overview` |
| Phase 1 evidence (KOMET-007, 7+3, n=99, cutoff 2026-04-10) | CRc 96% NPM1-m, 90% KMT2A-r; 12-month OS 94% / 71% (single-arm, company-reported) | 10-Q `mda_overview` |
| Coverage | Parity coverage for >95% of US covered lives (company claim) | 10-Q |
| ASH 2026 | KOMET-007 long-term update poster on 2026-12-14 (10-Q); eight abstracts incl. two orals on FLT3 combinations (KOMET-008 with gilteritinib; KOMET-007 with quizartinib + 7+3) per the Q3 release ([finviz](https://finviz.com/news/420473/kura-oncology-reports-third-quarter-2026-financial-results-and-corporate-update)). The 2026-12-12 date in `master.csv` is not confirmed. | |
| Competitor | Syndax Revuforj (revumenib) Q3 2026 net revenue $60.7M, NPM1 "over 35%" of it (company claim) ([Syndax 8-K ex. 99.1](https://www.sec.gov/Archives/edgar/data/0001395937/000119312526443613/sndx-ex99_1.htm); call summaries). So the US relapsed NPM1 menin market was roughly $35M a quarter in Q3 (≈ $21M Revuforj + $13.9M KOMZIFTI; estimate). | |

## Build sheet (judgment, set before the first run on 2026-12-03)
Model: `biotech`. The engine values each drug at year 3 as peak sales × 3 × Kura's share × chance of approval, adds year-3 cash, and discounts at the cost of equity (risk-free 5.06% + 1.0 × 5.0%).

| Input | Value | How |
|---|---|---|
| cash_mn | 427.1 | 492.1 + 5.0 (TPC) + 50.0 (Oberland) − 10.0 (Hercules) − 50.0 (Oberland debt) − 10.0 (royalty cap, treated as debt) − 50.0 (Oct-Nov burn at ~$25M/month; estimate) |
| burn_per_year_mn | 270 | 9M 2026 operating cash use $202.8M × 4/3. Rising R&D for KOMET-017 is assumed offset by growing KOMZIFTI sales (estimate) |
| planned_raise_mn / raise_price | 400 at $7.30 | 3-year burn 810 > cash 427 + milestones. Equity via the ATM, Oberland tranches or partners; priced about 15% below the 2026-12-02 close (estimate). Treating debt as equity is a simplification |
| share_change | 4%/yr | Stock pay ~ $8M a quarter ≈ 4-5M shares a year at today's price (estimate) |
| Adjustment | +$90M | Half of the $180M anticipated milestones (timing and conditions unknown; estimate) |
| KOMZIFTI R/R peak | $250M US, Kura share 50% | Q3 run-rate $56M; class ~$140M/yr and growing; frontline success would shrink the relapsed pool (estimate) |
| Frontline peak | $2,300M (US 1,500 + ex-US 800), Kura share 38% | US 50% profit share (750) + ~15% royalty on ex-US (120) = 870 / 2,300. Remaining $693M milestones not counted (conservative) |
| Frontline chance | 52.4% approval, 57.8% to pass KOMET-017 | Industry Phase 3 defaults (BIO/Informa/QLS 2021). Strong single-arm Phase 1 data argues higher; oncology base rates and an approved competitor argue lower. No override |
| Frontline cost after year 3 | $150M | Kura's share of the OS follow-up and launch build (estimate) |
| Darlifarnib | $500M peak, Phase 1, 6 years, $60M cost after year 3 | Small; wholly owned (estimate) |
| Market | Bad 0.6× (25%), Normal 1.0× (50%), Good 1.3× (25%) | Repo default spread for sector sentiment (judgment) |

Not modelled: the equity-method stake in Caspian (value not read), the expanded-field option ($228M), royalty participation cash costs beyond the cap.

## Changes after the first run
None.
