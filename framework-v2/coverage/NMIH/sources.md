# NMIH: sources (as of 2026-11-26)

NMI Holdings (National MI), US private mortgage insurer. Filings via MetricDuck (SEC, linked); prices Massive (2024-11-26 → 2026-11-25) and MetricDuck/IEX (2021-11-24 → 2024-11-25, no gap). $M unless stated. First valued in the 2026-11-25 "diamond" screen; re-run in full on 2026-11-26.

## Screen that found it
MetricDuck `screen_companies`, sector FIN: ROE > 14%, price ÷ book < 1.3, P/E 0–10, market value > $500M (11 matches, sorted by price ÷ book).
- Removed: FG and LNC (life insurers, poor model fit); TIPT (one-off gain); WTM (holding company); CARE (one-off, earlier screen).
- Removed, ROE at a peak: AXS (ROE 1.68x its 6-year average), HG.
- ZION and SPNT were not taken further.
- NMIH: the only name with steady ROE near book value.

## Price and trading (pulled 2026-11-26; markets closed for Thanksgiving)
| Figure | Value | Source |
|---|---|---|
| Price | **$39.46, close 2026-11-25** | Massive daily bars (`/v2/aggs/ticker/NMIH/range/1/day/2021-11-26/2026-11-25`, 501 rows from 2024-11-26) |
| Market value | $2,951.8M (74.805855M shares × $39.46) | computed; above the $500M floor |
| 20-day move | −6.3% ($42.11 on 2026-10-28 → $39.46): under 15%, no cause needed | Massive SQL (close 20 trading days back) |
| 20-day average trading | $28.688M a day (2026-10-29 → 2026-11-25) | Massive SQL, mean of volume × VWAP; above the $5M floor |
| Worst 2-year fall, 5 years | **−41.82%: $26.58 (2022-02-08) → $15.465 (2022-06-16)** | One Massive `query_data` over the Massive table plus the MetricDuck window extremes in `watchlist/drawdowns/NMIH.csv` (2026-11-26); `tools/drawdown.py coverage/NMIH/prices.csv` reproduces it |
| Other falls checked | From the 2024-09-16 high ($41.73) to $32.79 on 2025-04-07: −21.4%. Massive's 2 years alone: −18.8% ($40.38 on 2024-12-02 → $32.79 on 2025-04-07) | same query |

The first run (2026-11-25) used MetricDuck closes only to 2023-06-30, leaving 2023-07 → 2024-11 unchecked. The window 2023-06-01 → 2024-11-25 was pulled on 2026-11-26: its high ($41.73) produces only a −21.4% fall, so the figure is unchanged.

## Book value and returns
| Figure | Value | Source |
|---|---|---|
| Shareholders' equity 2026-09-30 | 2,702.668 | [10-Q Q3 2026](https://www.sec.gov/Archives/edgar/data/1547903/000154790326000045/nmih-20260930.htm) |
| Goodwill and intangibles | **3.634** at 2026-09-30 (goodwill 3.244 per the FY2025 10-K; intangibles 0.39). The first run used goodwill alone | [10-Q Q3 2026, `IntangibleAssetsNetIncludingGoodwill`](https://www.sec.gov/Archives/edgar/data/1547903/000154790326000045/nmih-20260930.htm#f-44) |
| Shares | 74.805855M (−3.0% in 12 months: 77.095871M at 2025-09-30) | 10-Qs |
| **Tangible book per share** | **$36.08** | computed: (2,702.668 − 3.634) ÷ 74.805855 = 36.0805; price ÷ tangible book **1.094x** at $39.46 |
| Book value per share excluding bond-price swings (AOCI) | $38.13 (+14% in a year; GAAP $36.13) | [8-K Q3 2026](https://www.sec.gov/Archives/edgar/data/1547903/000154790326000042/nmih-20261105.htm) (Issuer-published non-GAAP). The $2.00 gap should close as bonds mature (not modelled: conservative) |
| Net income TTM | 392.807 (93.472 + 105.788 + 99.330 + 94.217) | 10-Qs / 10-K |
| ROE TTM | 15.06% | computed on average equity 2,608.770 |
| ROE FY2018–2025 | 17.8%, 21.1%, 14.9%, 15.7%, 18.4%, 18.2%, 17.4%, 16.2% | MetricDuck `roe` FY |
| ROE 6-year average, FY2020–2025 | **16.81%** (14.92, 15.75, 18.42, 18.20, 17.38, 16.17); TTM 15.06% is 0.9x the average, not a peak | computed from MetricDuck `roe` FY |
| One-offs | Adjusted net income $93.7M vs GAAP $93.5M in Q3 2026 ($106.0M vs $105.8M in Q2): no one-offs to remove | 8-K Q3 2026 |
| Q3 2026 ROE (annualized) | 13.8%; loss ratio 18.7% (8.3% Q2 2026; 12.3% Q3 2025) | 8-K Q3 2026 |
| Insurance in force | $229.7bn (+5.2% in a year) | 8-K Q3 2026 |
| Capital above the regulator's minimum (PMIERs) | available $3.8bn vs required $2.2bn: **$1.6bn** above (computed: 3.8 − 2.2) | 8-K Q3 2026 |
| Dividends to shareholders | **none** (`payout_ratio` 0): the consolidated cash flow statement shows $0 dividends paid in each of the last 4 quarters. MetricDuck's FY `dividends_paid` (98.4 in FY2025) is the 10-K fact `PaymentsOfOrdinaryDividends` tagged to the legal entity "NMIC and Re One Combined": the insurance subsidiaries paying the parent, not shareholders (confirmed 2026-11-26; it was an inference before) | [10-K FY2025](https://www.sec.gov/Archives/edgar/data/1547903/000154790326000011/nmih-20251231.htm#f-1453); MetricDuck `get_financials` cash flow, Q4 2025–Q3 2026 |
| Buybacks | $117.664M in the last 4 quarters (27.11 + 32.29 + 27.675 + 30.589), 30% of net income; 626,383 shares for $27.1M in Q3 2026 | MetricDuck cash flow; 8-K Q3 2026 |
| Price ÷ book, quarter-ends 2021 Q4 → 2026 Q3 | 0.92x (2022 Q2) to 1.49x (2024 Q3); 1.03x at 2026-09-30 | MetricDuck `pb_ratio` Q |

## Risks named in the 10-Q (2026-11-06)
- Changes at Fannie Mae and Freddie Mac (the GSEs), including a reduced role for private mortgage insurance.
- **Executive Order of 2026-10-22, "Decreasing Housing Costs for the American People":**
  - allows a pilot letting borrowers cancel mortgage insurance on equity tests;
  - applies to new mortgages only;
  - details not issued.
  - Shorter policy lives would cut future premiums.
- Claims severity rising on recent loan years (filing index).

## Next event
| Event | Date | Basis |
|---|---|---|
| Q4 2026 results | ~2027-02-09 (est.) | the Tuesday one year after last year's Q4 8-K (filed Tuesday 2026-02-10, 0001547903-26-000004; the year before it was Thursday 2025-02-06). 76 days after the price date; measure implied move by 2027-01-10 |

## Earnings history
Diluted EPS, 12 quarters Q4 2023 → Q3 2026 (MetricDuck `eps_diluted` Q; 10-Qs and 10-Ks): 1.01, 1.08, 1.13, 1.15, 1.07, 1.28, 1.21, 1.22, 1.20, 1.28, 1.38, 1.23. Year-on-year changes: +0.058, +0.2, +0.08, +0.07, +0.136, 0.0, +0.17, +0.01. `engine.earnings.surprise_score` = **0.14** (the latest quarter's change is small against its own history). GAAP and adjusted EPS match within $0.01, so there is no second score.

## Scenario build sheet (written before the first engine run)
ROE on tangible equity; no dividend; buybacks at market price (engine).

| Scenario | Chance | ROE y1 → y3 | Price ÷ tangible book y3 | Shares / yr | Story and arithmetic |
|---|---|---|---|---|---|
| **Bad** | 20% | 2% → 6% | 0.55 | 0% | Housing downturn (claims spike, buybacks stop) and GSE reform or wide MI cancellation shrinks the business. 0.55x is below the 5-year low of 0.92x: the market prices a shrinking franchise |
| **Weak** | 25% | 12% → 10% | 0.95 | −2% | Loss ratio settles near 25% (from 18.7%); the cancellation pilot shortens policy lives |
| **Expected** | 40% | 14% → 13% | 1.10 | −3% | ROE keeps drifting down from 15% as losses normalize; price ÷ book stays near today's 1.09x (5-year range 0.92–1.49x); buybacks at the last 12 months' pace (−3.0%) |
| **Strong** | 15% | 15.5% → 15% | 1.35 | −4% | Losses stay low, reform passes without hurting private MI; price ÷ book back to the 2024–25 level |

Checks: Bad has falling ROE and a collapsing multiple together; Expected ROE (14% → 13%) is below the 8-year range of 14.9–21.1% because losses are rising now.

## Ethics (searched 2026-11-26)
| Where (search words) | Finding | Date | Deceptive practice? | Counts until |
|---|---|---|---|---|
| 1. 10-Q Q3 2026 legal proceedings ([10-Q](https://www.sec.gov/Archives/edgar/data/1547903/000154790326000045/nmih-20260930.htm)) | Ordinary-course suits only; no material accrual; no regulator named | 2026-11-06 | — | — |
| 2. SEC: `"NMI Holdings" site:sec.gov litigation OR "administrative proceeding"` | No administrative proceeding. Private suit on refunds of mortgage insurance premiums under the Homeowners Protection Act: dismissed September 2023, dismissal affirmed on appeal June 2025 ([10-Q Q2 2025](https://www.sec.gov/Archives/edgar/data/1547903/000154790325000094/nmih-20250630.htm)). PMI receiver's suit dismissed with prejudice 2014-07-28 ([424B3](https://www.sec.gov/Archives/edgar/data/0001547903/000154790314000128/nmihq32014424b3.htm)) | 2025-06 | No: private suits, dismissed; not regulator findings | — |
| 3. FTC: `"National Mortgage Insurance" OR "NMI Holdings" site:ftc.gov cases` | None | — | — | — |
| 4. CFPB: `"National Mortgage Insurance Corporation" OR "NMI Holdings" site:consumerfinance.gov enforcement` | None. The CFPB's 2013 mortgage-insurer kickback actions named Genworth, United Guaranty, Radian and MGIC, not NMI ([CFPB](https://www.consumerfinance.gov/about-us/newsroom/the-cfpb-takes-action-against-mortgage-insurers-to-end-kickbacks-to-lenders/)) | — | — | — |
| 5. State attorneys general: `"National Mortgage Insurance" OR "NMI Holdings" "attorney general" settlement deceptive` | None | — | — | — |
| 6. FDA | Not applicable (not a drug or device company) | — | — | — |
| 7. Home-state insurance regulator (Wisconsin OCI; the legal note names none): `"National Mortgage Insurance Corporation" Wisconsin Office of the Commissioner of Insurance examination stipulation order` and `... market conduct examination OR consent order OR fined insurance department 2023 OR 2024 OR 2025 OR 2026` | Wisconsin examination report as of 2016-12-31 ([OCI](https://oci.wi.gov/Documents/Companies/FinNtnlMortgInsCo.pdf)); no order found against NMIC. Missouri lists no market regulation actions and no consumer complaints ([Missouri DOI](https://insurance.mo.gov/insurance-company/national-mortgage-insurance-corporation)) | 2016 | No | — |

Result: no finding of deceptive practice in the last 3 years. Mortgage insurance protects lenders on low-down-payment loans; NMIH does not lend, so the predatory-lending ban does not apply.

## Changes after the first run
| Date | Field | Old → new | Why | Effect |
|---|---|---|---|---|
| 2026-11-26 | `tangible_book_per_share` | 36.09 → 36.08 | Data error: the first run subtracted goodwill (3.244) only; the 10-Q tags goodwill and intangibles together at 3.634 | Bad price 22.32 → 22.31; buy below 32.89 → 32.88 (with the new price); WATCH both times |
| 2026-11-26 | `price`, `price_date` | 39.33 (2026-11-24) → 39.46 (2026-11-25) | Fresh close | Expected 8.3% → 8.2%/yr; compounded 6.0% → 5.8%/yr; WATCH both times |
| 2026-11-26 | `next_event_basis` | "+ 1 year" → "the Tuesday one year after" | The old basis gave 2027-02-10, not the 2027-02-09 in the model | Date unchanged |

No scenario input changed.
