# NMIH: sources (as of 2026-11-25)

NMI Holdings (National MI), US private mortgage insurer. Filings via MetricDuck (SEC, linked); prices Massive (2024-11-25 → 2026-11-24) and MetricDuck/IEX (2021-11-24 → 2023-06-30). $M unless stated. First pass from the 2026-11-25 "diamond" screen.

## Screen that found it
MetricDuck `screen_companies`, sector FIN: ROE > 14%, price ÷ book < 1.3, P/E 0–10, market value > $500M (11 matches, sorted by price ÷ book).
- Removed: FG and LNC (life insurers, poor model fit); TIPT (one-off gain); WTM (holding company); CARE (one-off, earlier screen).
- Removed, ROE at a peak: AXS (ROE 1.68x its 6-year average), HG.
- ZION and SPNT were not taken further.
- NMIH: the only name with steady ROE near book value.

## Price and trading
| Figure | Value | Source |
|---|---|---|
| Price | $39.33, close 2026-11-24 | Massive daily bars |
| 20-day move | −7.6% ($42.58 → $39.33) | Massive SQL |
| 20-day average trading | 28.73 a day | Massive, volume × VWAP |
| Worst 2-year fall, 5 years | **−41.82%: $26.58 (2022-02-08) → $15.465 (2022-06-16)** | MetricDuck/IEX closes 2021-11-24 → 2023-06-30. Massive's 2 years alone: −18.8% ($40.38 2024-12-02 → $32.79 2025-04-07) |

## Book value and returns
| Figure | Value | Source |
|---|---|---|
| Shareholders' equity 2026-09-30 | 2,702.668 | [10-Q Q3 2026](https://www.sec.gov/Archives/edgar/data/1547903/000154790326000045/nmih-20260930.htm) |
| Goodwill | 3.244 (FY2025; no other intangibles tagged) | 10-K FY2025 |
| Shares | 74.805855M (−3.0% in 12 months: 77.095871M at 2025-09-30) | 10-Qs |
| **Tangible book per share** | **$36.09** | computed: (2,702.668 − 3.244) ÷ 74.805855; price ÷ tangible book **1.09x** |
| Book value per share excluding bond-price swings (AOCI) | $38.13 (+14% in a year; GAAP $36.13) | [8-K Q3 2026](https://www.sec.gov/Archives/edgar/data/1547903/000154790326000042/nmih-20261105.htm) (Issuer-published non-GAAP). The $2.00 gap should close as bonds mature (not modelled: conservative) |
| Net income TTM | 392.807 (93.472 + 105.788 + 99.330 + 94.217) | 10-Qs / 10-K |
| ROE TTM | 15.06% | computed on average equity 2,608.770 |
| ROE FY2018–2025 | 17.8%, 21.1%, 14.9%, 15.7%, 18.4%, 18.2%, 17.4%, 16.2% | MetricDuck `roe` FY |
| Q3 2026 ROE (annualized) | 13.8%; loss ratio 18.7% (8.3% Q2 2026; 12.3% Q3 2025) | 8-K Q3 2026 |
| Insurance in force | $229.7bn (+5.2% in a year) | 8-K Q3 2026 |
| Capital above the regulator's minimum (PMIERs) | available $3.8bn vs required $2.2bn: **$1.6bn** above (computed: 3.8 − 2.2) | 8-K Q3 2026 |
| Dividends to shareholders | none: no common-dividend fact in the 10-Q. MetricDuck `dividends_paid` (98.4 in FY2025) matches the subsidiary's statutory dividend capacity to its parent (101.0), so it is treated as internal (inference) | 10-Q XBRL `StatutoryAccountingPracticesStatutoryAmountAvailableForDividendPayments` |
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
| Q4 2026 results | ~2027-02-09 (est.) | last year's Q4 8-K filed 2026-02-10 (`list_filings 8-K-earnings`, 0001547903-26-000004) + 1 year; measure implied move by 2027-01-10 |

## Scenario build sheet (written before the first engine run)
ROE on tangible equity; no dividend; buybacks at market price (engine).

| Scenario | Chance | ROE y1 → y3 | Price ÷ tangible book y3 | Shares / yr | Story and arithmetic |
|---|---|---|---|---|---|
| **Bad** | 20% | 2% → 6% | 0.55 | 0% | Housing downturn (claims spike, buybacks stop) and GSE reform or wide MI cancellation shrinks the business. 0.55x is below the 5-year low of 0.92x: the market prices a shrinking franchise |
| **Weak** | 25% | 12% → 10% | 0.95 | −2% | Loss ratio settles near 25% (from 18.7%); the cancellation pilot shortens policy lives |
| **Expected** | 40% | 14% → 13% | 1.10 | −3% | ROE keeps drifting down from 15% as losses normalize; price ÷ book stays near today's 1.09x (5-year range 0.92–1.49x); buybacks at the last 12 months' pace (−3.0%) |
| **Strong** | 15% | 15.5% → 15% | 1.35 | −4% | Losses stay low, reform passes without hurting private MI; price ÷ book back to the 2024–25 level |

Checks: Bad has falling ROE and a collapsing multiple together; Expected ROE (14% → 13%) is below the 8-year range of 14.9–21.1% because losses are rising now.

## Ethics (searched 2026-11-25)
| Where (search words) | Finding | Deceptive? |
|---|---|---|
| 10-Q Q3 2026 legal proceedings | No material matter; no regulator named | — |
| Web: `"NMI Holdings" OR "National Mortgage Insurance" CFPB OR "attorney general" OR SEC enforcement settlement penalty` | None found; Wisconsin routine exam (2016) | — |
| FTC, FDA | Not searched individually (FTC: not its regulator; FDA not applicable) | `MISSING` (FTC) |

Result: no finding of deceptive practice found.
