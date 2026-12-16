# ZION: sources (as of 2026-12-16, market date 2026-12-15)

Zions Bancorporation, N.A.: regional bank, Salt Lake City, seven affiliate banks in 11 Western states. Total assets $90.92bn (2026-09-30). Filings via MetricDuck (SEC, linked); prices Massive. $M unless stated. Model type `financial` (tangible book × year-3 P/TBV). Candidate from the 2026-11-25 screen (`screens/2026-11-25-candidates/README.md`; also passed over in the NMIH screen of 2026-11-26).

## Price and trading
| Figure | Value | Source |
|---|---|---|
| Price | **$53.42, close 2026-12-15** | Massive grouped daily bar 2026-12-15 (`watchlist/prices/2026-12-15.csv`) |
| Day value traded | $109.69M | same bar (volume × VWAP) |
| 2-year weekly range | $41.39 low close to $72.27 high close (2024-12-22 → 2026-12-14) | Massive weekly bars, `query_data` |
| 20-day move | about −19% (weekly close $66.34 for the week of 2026-11-08 → $53.42). **Over 15%: cause checked (rule 10)** | Massive weekly bars |
| Sector move, same window | Regional bank ETF KRE $72.74 (2026-11-13) → $60.24 (2026-12-15): **−17.2%** | Massive `/v2/aggs/ticker/KRE/range/1/day/2026-11-13/2026-12-15` |
| Company filings in the window | None since the 10-Q of 2026-11-05 | MetricDuck `list_recent_filings` (since 2026-11-01) |
| Cause | **Sector-wide fall** (ZION fell about as much as KRE). The cause of the sector fall: not enough evidence (web search 2026-12-16 found no news item; JPMorgan cut its target $70 → $68 on 2026-12-01, [MarketBeat](https://www.marketbeat.com/instant-alerts/analyst-jpmorgan-chase-co-issues-pessimistic-forecast-for-zions-bancorporation-na-nasdaq-zion-stock-price-2026-12-01/), comparison only) | — |

## Book value (10-Q Q3 2026, [0000109380-26-000127](https://www.sec.gov/Archives/edgar/data/109380/000010938026000127/zions-20260930.htm), filed 2026-11-05)
| Figure | Value | Source |
|---|---|---|
| Total shareholders' equity | 7,684 | 10-Q balance sheet |
| Goodwill and intangibles | 1,313 (1,091 at 2025-12-31; +222 from the Basis Multifamily Finance agency-lending acquisition, Q3 2026, cash paid $238M net) | `IntangibleAssetsNetIncludingGoodwill` [#f-63](https://www.sec.gov/Archives/edgar/data/109380/000010938026000127/zions-20260930.htm#f-63); 10-Q cash flow "Acquisitions, net of cash acquired (238)" |
| Preferred stock | 66 (Series A, 66,139 shares, $1,000 liquidation) | `PreferredStockValue` [#f-91](https://www.sec.gov/Archives/edgar/data/109380/000010938026000127/zions-20260930.htm#f-91) |
| Tangible common equity | 6,305 | computed 7,684 − 1,313 − 66; matches the 10-Q non-GAAP table |
| Common shares | 144.943M | 10-Q non-GAAP table; balance sheet |
| **Tangible book per share** | **$43.50** | 6,305 ÷ 144.943 = 43.50; the 10-Q reports $43.50 (Issuer non-GAAP, reconciled in the filing). Price ÷ tangible book **1.228x** at $53.42 |
| AOCI inside that book | **−1,989** (−$13.72 a share) | `AccumulatedOtherComprehensiveIncomeLossNetOfTax` [#f-105](https://www.sec.gov/Archives/edgar/data/109380/000010938026000127/zions-20260930.htm#f-105) |

**AOCI is not modelled.** As the securities behind the −$1,989M mature, tangible book rises without any earnings. MISSING: the accretion schedule (how much comes back by 2029). Leaving it out makes the model conservative; it is a lever, not an input.

## Earnings and returns
| Figure | Value | Source |
|---|---|---|
| Net income, last 4 quarters | Q4 2025 263, Q1 2026 233, Q2 2026 453, Q3 2026 263 = 1,212 | MetricDuck `get_financials` (10-K FY2025, 10-Qs) |
| One-off | Q2 2026: **$252M pre-tax net gains ($191M after tax)**, mainly the sale of Visa Class B-1 shares and unrealized SBIC gains, net of success-fee accruals | 10-Q Q3 2026 MD&A executive summary and non-GAAP note |
| Adjusted earnings to common, 9 months 2026 | 755 (262 + 452 + 232 − 191) | computed |
| Return on average tangible common equity | Q3 2026 **16.2%**; Q2 2026 28.6% reported, about 17.1% without the gains; Q3 2025 16.0% | 10-Q non-GAAP table (Issuer non-GAAP) |
| ROE (GAAP, total equity) FY2018–2025 | 11.6%, 10.9%, 7.1%, 14.7%, 14.7%, 12.9%, 13.3%, 13.5% | MetricDuck `roe` FY |
| Six-year average ROE FY2020–2025 | **12.68%**. On tangible common equity this is about 15.5% (× equity ÷ TCE, 7,684 ÷ 6,305 = 1.22; ESTIMATE). Today's 16.2% is about 1.05x: not a peak by rule 7 | computed |
| Credit now | Q3 2026 provision: an **$8M benefit**; net charge-offs $3M, **0.02%** of loans annualized (Q3 2025: $56M, 0.37%, of which $50M from two related commercial borrowers) | 10-Q MD&A |
| Net interest margin | 3.23% (3.28% a year earlier) | 10-Q MD&A |
| Efficiency ratio | 61.9% | 10-Q MD&A |
| Loans | +$2.2bn (+4%) year on year | 10-Q MD&A |

Today's ROTCE rests on near-zero credit losses. That is the main thing the Bad and Weak cases test.

## Capital returned
| Figure | Value | Source |
|---|---|---|
| Dividends paid, 9 months 2026 | 208 common and preferred; preferred 3; common **205** | `PaymentsOfDividends` [#f-471](https://www.sec.gov/Archives/edgar/data/109380/000010938026000127/zions-20260930.htm#f-471); `DividendsPreferredStockCash` |
| **Payout ratio** | **0.27** = 205 ÷ 755 (common dividends ÷ adjusted earnings to common, 9 months) | computed from the consolidated cash flow statement (rule 34) |
| Share count | 147.640M (2025-09-30) → 144.943M (2026-09-30): **−1.83%** in 12 months | 10-Q non-GAAP table |

## Cost of equity
Beta **1.01**, measured: weekly returns vs SPY, 104 weeks (2024-12-22 → 2026-12-14), Massive weekly bars (`/v2/aggs/ticker/ZION|SPY/range/1/week/...`, three pages each), slope 1.008. Cost of equity 10.11% = 5.06% + 1.01 × 5.0%.

## Price-to-book history (for the multiples)
MetricDuck `pb_ratio` (GAAP book, quarter-ends): 2021 Q4 1.28x; 2022 1.36–1.62x; 2023 0.75x (Q2, the regional-bank crisis) to 1.14x; 2024 1.06–1.31x; 2025 1.16–1.22x; 2026 1.16–1.32x; 1.03x at the 2026-12-14 close. On tangible book the multiples are higher by about the equity ÷ TCE ratio (1.22 today; ESTIMATE, the ratio moved with AOCI): roughly **0.9x (2023 low) to 2.0x (2022 high); 1.3–1.6x in 2024–2026**. Today 1.23x.

Sanity check (engine docstring): a bank earning 14% on tangible equity, growing 4%, at a 10.11% cost of equity deserves (0.14 − 0.04) ÷ (0.1011 − 0.04) = 1.64x. The Expected multiple (1.35x) is below that: the market has not paid that for ZION outside 2022.

## Scenario build sheet
ROE on tangible common equity; payout 27%; buybacks at market price (engine). Starting point: adjusted earnings about 1,007 a year (755 × 12 ÷ 9) on 6,305 of TCE, about 16%. Loans about $62bn (ESTIMATE from the 10-Q loan growth note; the exact figure is in the 10-Q balance sheet, not pulled). Tax about 22% (ESTIMATE: $252M pre-tax gains taxed to $191M after, 24%).

| Scenario | Chance | ROTCE y1 → y3 | P/TBV y3 | Shares / yr | Story and arithmetic |
|---|---|---|---|---|---|
| **Bad** | 20% | 6% → 10% | 0.90 | 0% | A Western CRE and commercial credit cycle. Charge-offs about 1% of loans (~$600M pre-tax, ~$470M after tax) take earnings from ~1,007 to ~540 (8.6%), with margin pressure on top: 6% in year 1, recovering to 10%. Buybacks stop. 0.90x is the 2023 crisis low on tangible book |
| **Weak** | 25% | 13% → 12% | 1.10 | −1% | Credit normalises to ~0.35% (~$220M pre-tax, ~$170M after tax: ~840, 13.3%) and the margin keeps slipping as rates fall. Multiple at the bottom of the 2024–26 range |
| **Expected** | 40% | 14.5% → 14% | 1.35 | −1.8% | Normal credit cost ~0.2% (~$125M pre-tax, ~$100M after tax: ~910, 14.4%); loan growth and the Basis agency-lending fees roughly offset a lower margin. Multiple a little below the 2024–26 middle (~1.4x). Buybacks at the last 12 months' pace |
| **Strong** | 15% | 16.5% → 16.5% | 1.65 | −2.5% | Credit stays benign, fee income keeps growing (customer fees +18% in Q3), AOCI recovery lets capital return rise. Multiple near the fair multiple for 16% ROTCE and the 2022 level |

Checks: Bad has falling earnings and a collapsing multiple together; Expected ROTCE (14.5% → 14%) is below today's 16.2% because credit costs are near zero now; every multiple is inside the 5-year tangible range (0.9x–2.0x).

**Process note:** this sheet was drafted before the first engine output but saved to this file after a print-only run (`python3 -m engine ZION`). No input was changed after that run. Logged in the lessons file.

## Ethics (searched 2026-12-16)
| Where (search words) | Finding | Date | Deceptive practice? | Counts until |
|---|---|---|---|---|
| 1. 10-Q Q3 2026 legal matters (MD&A "Legal Matters") | Two civil cases (Lifescan/J&J and Roche v. Smith et al., D.N.J., filed 2017 and 2019): manufacturers allege the bank is liable for a bankrupt borrower's fraud. Trial April 2027. Private suits, not regulator findings | 2026-11-05 | No | — |
| 2. Web: `Zions Bancorporation consent order OR enforcement action OR settlement CFPB OR SEC OR OCC OR attorney general 2024 2025 2026` | Nothing from 2024–2026. Older: OCC/FinCEN BSA penalty $8M (2011, [OCC](https://www.occ.gov/news-issuances/news-releases/2011/nr-occ-2011-16.html)); DOJ E.D. Pa. FIRREA settlement $3.6M over payment processing for fraudulent telemarketers (2017, [DOJ](https://www.justice.gov/usao-edpa/pr/us-attorney-announces-36-million-settlement-bank-accused-consumer-fraud)) | 2011, 2017 | The 2017 matter concerned facilitating others' consumer fraud, but it is outside the 3-year window | 2020 |
| 3. Web: `"Zions" bank deceptive practices regulator finding penalty` | Same two old matters; no CFPB or FTC finding | — | — | — |
| 4. Web, affiliates by name (rule of 2026-12-15): `"Amegy Bank" OR "California Bank & Trust" OR "Nevada State Bank" OR "Vectra Bank" OR "National Bank of Arizona" consent order OR penalty OR settlement regulator 2024 OR 2025 OR 2026` | No 2024–2026 action against any affiliate. Closest hit: a 2006 OCC order against First National Bank of Arizona / Nevada, a different bank ([OCC EA 2006-63](https://occ.gov/static/enforcement-actions/ea2006-63.pdf)). Zions Bank, TCBNW not searched by name | — | — | — |
| Not checked directly | The OCC and CFPB enforcement databases (searched only through the web) | — | — | — |

Result: no regulator finding of deceptive practice in the last 3 years found. A commercial bank, not a payday or predatory lender. Note: Q3 2026 retail fees rose "primarily due to higher overdraft service fees" (10-Q MD&A): not an exclusion under the rules, recorded for the user.

## Next event
| Event | Date | Basis |
|---|---|---|
| Q4 2026 results | ~2027-01-19 (est.) | `watchlist/master.csv` (from the 2026-11-25 screen) |

## Changes after the first run
None.
