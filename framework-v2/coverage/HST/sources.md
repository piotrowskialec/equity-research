# HST sources (Host Hotels & Resorts, Inc.), collected 2026-12-14

Market date 2026-12-11 (Friday; run Monday 2026-12-14 ~08:30 New York, before the open). Every number carries its source. Estimates are labelled. Research only, not advice.

Q3 2026 release: 8-K [0001070750-26-000152](https://www.sec.gov/Archives/edgar/data/1070750/000107075026000152/hst-20261104.htm) (2026-11-04), "Q3 release" below. FY2025 release: 8-K [0001070750-26-000038](https://www.sec.gov/Archives/edgar/data/1070750/000107075026000038/hst-20260218.htm) (2026-02-18), "FY2025 release".

## What the company is
The largest US lodging REIT: 72 US and 5 international hotels, ~41,800 rooms, luxury and upper-upscale, run by third-party managers (Marriott, Ritz-Carlton, Hyatt, Fairmont, 1 Hotels, Hilton and others) under management agreements; non-controlling interests in seven US joint ventures. Host owns the hotels' full operating results (not leases), so revenue and margins move with room rates and occupancy. 2025 room sales: transient 61%, group 34%, contract 5%. Source: Q3 release.

## Is the name allowed? (rules 24, 32, 39-42)
- Business: hotel ownership. No casino, lending, tobacco or weapons business. No hotel in the comparable set is a casino resort (Q3 release, results by location: 24 domestic markets, none Las Vegas). Allowed.
- Regulator findings: web searches (2026-12-14) "Host Hotels & Resorts settlement SEC OR FTC OR attorney general deceptive fees 2024 2025 2026" and "\"Host Hotels\" resort fee lawsuit OR settlement attorney general" found **no action against Host**. They found resort-fee ("junk fee") settlements against hotel *operators and brands*: Hyatt and the Texas AG, $1.25M under the Texas Deceptive Trade Practices Act ([Fox 26, 2026-01-09](https://www.fox26houston.com/news/hyatt-hotels-1-25-million-settle-texas-ag-lawsuit-junk-fees-01-09-2026); [Texas AG](https://www.texasattorneygeneral.gov/news/releases/attorney-general-ken-paxton-secures-125-million-settlement-hyatt-hotels-forcing-company-stop-hiding)); Marriott and the Pennsylvania and Texas AGs ([Texas AG](https://texasattorneygeneral.gov/news/releases/paxton-secures-agreement-marriott-end-hidden-hotel-fees-and-ensure-transparency)). Hyatt and Marriott manage many of Host's hotels and set their pricing and fee display. **Judged not excluding:** the finding is against the manager, not the owner, and the exclusion applies to the company with the finding. Recorded in the handoff for the user in case they read it differently.
- 10-Q Q3 2026 [0001070750-26-000156](https://www.sec.gov/Archives/edgar/data/1070750/000107075026000156/hst-20260930.htm), Commitments and Contingencies: ordinary-course hotel, employment, ADA and tax disputes; "immaterial accruals"; no reasonably possible loss requiring disclosure.
- **Allowed.** No `hold_reason`.

## Price
| Date | Close | Source |
|---|---|---|
| 2026-12-11 | **$25.06** | Massive grouped daily bar, `watchlist/prices/2026-12-11.csv` (used in the model) |
| 2026-12-11 | $25.05 | MetricDuck overview (IEX). 52-week range $17.72-$26.11; +38.0% in a year |
| 2y weekly closes (Massive `/v2/aggs/ticker/HST/range/1/week`, adjusted, 105 weeks, sum of closes 2,006.165, checked at the source and on disk) | low $13.14 (week of 2025-03-30), high $25.80 (week of 2026-11-29); largest weekly-close drawdown -29.3% | `coverage/HST/bars_2y_weekly.csv` (SPY column copied from `coverage/O/bars_2y_weekly.csv`; the last HST week has no SPY row) |

Closes are not adjusted for dividends: the $0.72 special in Q2 2026 is not taken out of earlier prices.

## Inputs (filed figures)
| Item | Value | Source |
|---|---|---|
| Adjusted FFO per diluted share | FY2024 $2.00, FY2025 $2.07 (+3.5%); Q4 2025 $0.51; 9M 2026 $1.69 (9M 2025 $1.56, +8.3%); Q3 2026 $0.39 | FY2025 release; Q3 release |
| FY2026 guidance (management claim, raised 2026-11-04) | Adjusted FFO $2.21 (was $2.16); NAREIT FFO $2.17; Adjusted EBITDAre $1,865M; comparable RevPAR +6.75%, Total RevPAR +6.0%; comparable hotel EBITDA margin 30.0% (+80bp) | Q3 release, guidance table |
| What the guidance includes | ~$18M net contribution from condominium sales (Four Seasons Orlando development; the rest of the sales shift to 2027); $7M business-interruption gain (hurricane claims, received in 2026); $6M EBITDA from the two October acquisitions | Q3 release, forecast assumptions |
| Stock pay | Non-cash stock-based compensation $29M TTM (Adjusted EBITDAre reconciliation); added back in Adjusted FFO | Q3 release, credit-facility EBITDA table; Notes to Financial Information |
| Capex, FY2026 forecast | Renewals and replacements (R&R) $285-305M (9M actual $213M); ROI projects $255-280M (Marriott and Hyatt transformational programs $180-195M); property-damage reconstruction $10-15M (Hawaii storm, expected to be mostly insured); total $550-600M | Q3 release, capital expenditures table |
| Capex, FY2025 actual | R&R $287M, ROI $282M, property damage $75M, total $644M | FY2025 release |
| Diluted shares | 688.0M weighted 9M 2026 (694.5M 9M 2025); 685.1M outstanding 2026-09-30 (687.8M at 2025-12-31) | Q3 release, EPS table and balance sheet |
| Buybacks / issuance | 13.1M shares bought in 2025 at $15.68 ($205M); $480M authorization left at 2025-12-31. New $600M at-the-market equity programme with forward option, 2026-11-12 (replaces an unused $600M programme), "to fund future potential acquisitions" | FY2025 release; 8-K [0001628280-26-073508](https://www.sec.gov/Archives/edgar/data/1070750/000162828026073508/hst-20261112.htm) |
| Dividends | Regular $0.20 a quarter ($0.80 a year). Specials: $0.15 (paid 2026-01-15, in the FY2025 total $0.95); Q2 2026 dividend $0.92 per share (MetricDuck `dividends_per_share`, 10-Q Q2 2026), i.e. ~$0.72 special after the $1.1B Four Seasons sale | FY2025 release; MetricDuck |
| Debt and cash | Debt $5,084M (senior notes $3,992M, credit facility $999M, mortgage $93M); cash $1,492M at 2026-09-30, **$991M after** the two acquisitions ($162M + $202M) and the Q3 dividend ($137M); lease liabilities $561M; weighted rate 4.8%, maturity 5.2 years after the recast; no significant maturity before December 2028; Moody's Baa2 | Q3 release |
| Leverage | (5,084 - 991) / FY2026 Adjusted EBITDAre guide 1,865 = **2.2x** (2.5x with lease liabilities). Credit-facility leverage ratio 2.0x (2.3x as adjusted) | computed; Q3 release covenant tables |
| Portfolio changes | Sold in 2026: Four Seasons Orlando and Jackson Hole ($1.1B, February), St. Regis Houston ($51M), Sheraton Parsippany ($15M). Bought October 2026: 1 Hotel Brooklyn Bridge ($202M), Renaissance Dallas Plano ($172M) | FY2025 release; Q3 release |
| Operating trend | Comparable RevPAR: FY2025 +3.8%, 9M 2026 +6.6%, Q3 2026 +8.8% (World Cup boost), October 2026 ~+6.5%. Wages are the main cost pressure | releases |

## AFFO used
Host does not publish AFFO after capex. Built from its Adjusted FFO, per diluted share (688.0M):

| Step | $ per share | Source |
|---|---|---|
| FY2026 Adjusted FFO guidance (9M actual $1.69; TTM to Q3 $2.20 = 0.51 + 1.69) | 2.210 | Q3 release |
| less stock pay added back ($29M) | -0.042 | as in every other model |
| less condominium contribution ($18M, one-off development) | -0.026 | Q3 release |
| less business-interruption gain ($7M) | -0.010 | Q3 release |
| less R&R capex, FY2026 midpoint ($295M) | -0.429 | Q3 release |
| **affo_per_share0** | **1.70** (1.703) | computed |

- Deferred financing cost amortization is left in (as for SPG and O). Interest income on the elevated cash ($47M in 9M 2026) is left in: the cash falls to $991M after the acquisitions, so part of it will not recur (estimate up to ~$0.03 a share; not deducted).
- **ROI capex ($255-280M, ~$0.39 a share) is not deducted**: it is growth investment (transformational renovations with operator guarantees). But Adjusted FFO per share was $2.00 in 2024 and $2.07 in 2025 after ~$280M a year of ROI spend and buybacks, so part of it maintains the hotels' position. AFFO after all capex would be ~$1.31: tested as a lever.
- P/AFFO at $25.06: **14.7x** (11.3x on the company's $2.21).
- Payout: 0.80 / 1.70 = **47%** (`payout_ratio` 0.47), regular dividend only; specials follow asset sales and are not modelled.

## Cost of equity
- Risk-free 5.06% (`config/framework.yaml`), ERP 5.0%, **beta 1.0 (JUDGMENT, framework default)**: Ke 10.06%.
- Measured beta, 103 weekly returns 2024-12 to 2026-12 vs SPY: **0.57** (correlation 0.37), `bars_2y_weekly.csv`. The window has no recession; hotel owners carry operating leverage (a fall in RevPAR passes to EBITDA several times over). Beta 0.6 (Ke 8.06%) is a lever, tested after the first run.

## Growth evidence
- Per share Adjusted FFO: +3.5% in 2025, +6.8% guided for 2026 (the 2026 figure includes the condo sales and the World Cup).
- 2027 starts against a World Cup comparison (Q3 2026 comparable RevPAR +8.8%) and continued wage growth; the October acquisitions add ~$35M of annual EBITDA (credit-facility pro forma, Q3 release), about +2% of EBITDA.
- Cyclicality: the business owns hotel operating results, not leases. A recession cuts RevPAR and margins together (estimate: AFFO -20% or more in year 1 of a downturn; the 2025 tariff scare took the stock to a -29% weekly-close drawdown with no fall in AFFO). Low leverage (2.2x) and $3.1B liquidity mean a downturn is an earnings problem, not a solvency one.
- Capital: the ATM programme and the buyback authorization point both ways; share count modelled from -1% (buybacks in a downturn, as in 2025) to +1% (equity-funded acquisitions in the Strong case).

## Multiples (JUDGMENT, with the evidence)
Price over the company's trailing Adjusted FFO, then on this model's AFFO basis (x 1/0.769, the ratio 1.70 / 2.21, assumed constant):
| Point | Close | Trailing Adjusted FFO | P/Adj. FFO | P/AFFO (model basis) |
|---|---|---|---|---|
| 2-year low, week of 2025-03-30 | $13.14 | FY2024 $2.00 | 6.6x | 8.5x |
| 2-year high, week of 2026-11-29 | $25.80 | TTM $2.20 | 11.7x | 15.2x |
| Today | $25.06 | FY2026 guide $2.21 (model $1.70) | 11.3x | 14.7x |

Today's multiple sits near the top of the 2-year range, after a +38% year.

## Scenario build sheet (written before the first run)
AFFO per share in year 3 = 1.70 x product over 3 years of (1 + total growth) / (1 + share_change); growth interpolates y1 to y3. Dividends = 47% of each year's AFFO. Computed in code before the run (Ke 10.06% for the discounted column).

| Scenario | Prob | Total AFFO growth y1 / y3 | Share change a year | AFFO/share y3 (per share a year) | P/AFFO y3 | Year-3 price | 3-yr dividends | Discounted value | Why |
|---|---|---|---|---|---|---|---|---|---|
| **Bad** | 20% | -20% / +5% | -1% | $1.36 (-7.1%) | 9x | $12.25 | $1.89 | $10.61 | A recession inside 3 years: RevPAR and margins fall together (operating leverage), partial recovery by year 3; multiple near the 2-year low (8.5x) |
| **Weak** | 25% | -4% / +2% | -0.5% | $1.67 (-0.5%) | 11.5x | $19.24 | $2.32 | $16.17 | 2027 against the World Cup comparison and wage growth, no recession; multiple at the middle of the 2-year range |
| **Expected** | 40% | +2% / +4% | 0% | $1.86 (+3.0%) | 13x | $24.15 | $2.53 | $20.01 | RevPAR grows with inflation, the October acquisitions and ROI projects add 1-2 points; multiple eases from the top of the range |
| **Strong** | 15% | +6% / +6% | +1% | $1.97 (+5.0%) | 15.5x | $30.46 | $2.64 | $24.83 | Luxury demand stays strong, accretive acquisitions funded partly by the ATM; multiple at/above the 2-year high |

Chances: Bad 20% because a hotel owner's earnings are the most cyclical in real estate and the cycle is 6 years old; Expected 40% on the steady 2024-2026 record. Multiples are judgment anchored on the 2-year range above (no longer history sourced).

## Changes after the first run
| Date | Change | Reason |
|---|---|---|
| | none | |

## First run (2026-12-14) and levers (rule 69)
Card: **OVERVALUED, $25.06 vs median fair value $18.02, 1% chance worth more, 80% range $11.69-$23.53.** Correlation 0 / 1: 1% / 0%: the verdict holds. Top driver: `price_to_affo_y3` (rank correlation +0.90), then `affo_growth_y1` (+0.85).

Levers, each one change to the frozen model (same seed, `engine.value.simulate`); none was adopted. Median = price x (1 + upside to median):
| Lever | P(worth more) | Median | Verdict |
|---|---|---|---|
| Base | 1% | $18.02 | OVERVALUED |
| Beta 0.6 (Ke 8.06%, near the measured 0.57) | 9% | $19.05 | OVERVALUED |
| Every P/AFFO +1.5x | 14% | $20.02 | OVERVALUED |
| Expected P/AFFO at today's 14.7x | 1% | $18.87 | OVERVALUED |
| Bad 10% / Expected 50% | 1% | $18.87 | OVERVALUED |
| Milder Bad (-8% / +3%, 10.5x) | 1% | $18.17 | OVERVALUED |
| Beta 0.6 and P/AFFO +1.5x | 21% | $21.15 | OVERVALUED |
| AFFO after all capex ($1.31, payout 61%) | 0% | $14.31 | OVERVALUED |

Reading: at $25.06 the stock prices in about 14.7x AFFO after maintenance capex (a 6.8% AFFO yield) near the top of its 2-year range, after +38% in a year. At a 10.06% cost of equity the 3.2% regular dividend yield plus ~3% per-share growth falls short even with a flat multiple; even the Strong case ($24.83) is below the price. No tested lever, alone or combined, leaves OVERVALUED. The weakest input is the exit multiple (2-year range only, 8.5x-15.2x, on a ratio-converted basis); the second is the AFFO basis (ROI capex not deducted: deducting it makes the answer worse).
