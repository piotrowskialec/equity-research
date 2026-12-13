# O sources (Realty Income Corporation), collected 2026-12-13

Market date 2026-12-11 (Friday; run Sunday 2026-12-13 ~08:30 New York). Every number carries its source. Estimates are labelled. Research only, not advice.

## What the company is
A net-lease REIT: 15,536 properties, 1,842 clients in 96 industries, all 50 US states, the UK (15.1% of ABR) and eight other European countries (5.3%). Annualized base rent (ABR) $5.357B: retail 77.0%, industrial 17.0%, gaming 3.1%, data centers 1.0%, other 1.9%. Occupancy 98.8%, weighted average lease term 8.5 years. It also makes credit investments ($1.92B in 9M 2026 at 8.3%) and runs third-party funds ($4.3B AUM). Source for this section: Q3 2026 release and supplemental, 8-K [0000726728-26-000056](https://www.sec.gov/Archives/edgar/data/726728/000072672826000056/o-20261102.htm) (2026-11-02).

## Is the name allowed? (rules 24, 32, 39-42)
- **Gambling exposure (the open question).** "Gaming" is 3.1% of ABR, $165.629M, from 2 properties: Encore Boston Harbor (client Wynn Resorts, 2.0% of ABR, rank 7) and Bellagio Las Vegas (client MGM, 1.1%, rank 15). Q3 2026 supplemental, pages 16-17. VICI (a pure casino landlord) was rejected as gambling on 2026-11-28 (`logs/2026-11-27/handoff.md`). There is no written threshold for a minority rent share. **`hold_reason` set; the decision goes to the user.** Other small exposures read and judged not excluded: theaters 1.8%, entertainment 1.8%, country clubs $28.5M ABR (none is gambling, lending, tobacco or weapons). Convenience stores (7-Eleven 3.0%, EG Group 1.9%) and drug stores sell tobacco as one product among many; the exclusion is read as tobacco companies, not their retailers (same reading as GAP and other retailers in coverage).
- Regulator findings: web search "Realty Income settlement SEC OR FTC OR attorney general deceptive 2024 2025 2026" (2026-12-13) found none; results were ordinary securities filings (e.g. the Spirit Realty merger 8-K, [2024-01](https://www.sec.gov/Archives/edgar/data/726728/000110465924006077/tm243768d1_8k.htm)).
- 10-Q Q3 2026 [0000726728-26-000059](https://www.sec.gov/Archives/edgar/data/726728/000072672826000059/o-20260930.htm), Commitments and Contingencies: routine legal actions, "will not have a material adverse effect". Commitments: $772.8M construction and forward takeouts, $286.6M unfunded loans, a guarantee of up to $135.6M on a JV's third-party debt (to March 2029).
- **Allowed, with `hold_reason` (gambling exposure).**

## Price
| Date | Close | Source |
|---|---|---|
| 2026-12-11 | **$58.79** | Massive grouped daily bar, `watchlist/prices/2026-12-11.csv` (used in the model) |
| 2026-12-11 | $58.80 | MetricDuck overview (IEX). 52-week range $53.35-$67.56 |
| 2y weekly closes (Massive `/v2/aggs/ticker/O/range/1/week`, adjusted, 105 weeks, sum of closes 6,189.54) | low $51.67 (week of 2025-01-05), high $67.00 (week of 2026-02-22); largest weekly-close drawdown -19.2% | `coverage/O/bars_2y_weekly.csv` (SPY column copied from `coverage/SPG/bars_2y_weekly.csv`; the last O week has no SPY row yet) |

## Inputs (filed figures)
| Item | Value | Source |
|---|---|---|
| AFFO per diluted share, quarterly | Q4 2025 $1.08, Q1 2026 $1.13, Q2 $1.09, Q3 $1.12 | Q3 2026 supplemental, Financial Highlights |
| **AFFO per share TTM** | **$4.42** = 1.08 + 1.13 + 1.09 + 1.12 | computed |
| AFFO 9M 2026 / 9M 2025 | $3,140.8M, $3.35 / $2,889.2M, $3.19 (total +8.7%, per share +5.0%) | Q3 2026 release |
| FY2026 guidance (management claim) | AFFO $4.45-$4.46 (raised from $4.44-$4.45); same-store rent +1.1-1.3%; investment $10.0B | Q3 2026 release |
| Stock pay added back in AFFO | $0.04 per share (2026 guidance reconciliation; YTD $0.03) | Q3 2026 release |
| AFFO per share growth history | 2022 +9.2%, 2023 +2.0%, 2024 +4.8%, 2025 +2.1%, YTD 2026 +5.0% | Q3 2026 supplemental, Total Operational Return chart |
| Dividend | $3.258 annualized (116 straight quarterly increases); monthly $0.813 in Q3 2026 (+0.7% y/y) | Q3 2026 release |
| Diluted shares | 948.797M weighted Q3 2026 (917.869M Q3 2025, +3.4%); 950.96M outstanding | release; MetricDuck overview |
| Equity issuance | Q3 2026: 7.8M shares at $60.49 ($472.5M); 18.5M forward shares unsettled at $60.61 (~$1.09B). August 2026: 3.0M shares bought back ($188.7M) with the convertible | release |
| Debt | Total debt $31,738.1M (ex deferred costs), cash $368.5M, net $31,369.5M | release, Adjusted EBITDAre reconciliation |
| Leverage | Net debt / annualized pro forma Adjusted EBITDAre **5.4x** (5.2x with forward equity); EBITDAre annualized pro forma $5,842.9M | release |
| New debt cost | $1.0B 3.750% convertible notes due 2031 (capped call to $83.55); EUR 600M 3.625% notes due 2032 (yield 3.716%) | release |
| Investment yields | 9M 2026 initial cash yield 7.1% (real estate 6.5%, credit 8.3%); Q3 spread ~170bp "leverage-neutral" (management claim) | release |
| Operating stats | Same-store rent +1.1% (9M); rent recapture 103.1%; occupancy 98.8% | release |
| Top clients (ABR) | Dollar General 3.3%, 7-Eleven 3.0%, Walgreens 2.9% (unrated), Family Dollar 2.5%, Life Time 2.1%, Kingfisher 2.0%, Wynn 2.0%; top 20 34.3%; investment-grade 34.9% | supplemental p.17 |

## AFFO used
- **affo_per_share0 = $4.38 = 4.42 - 0.04** (company AFFO less its stock-pay add-back, so stock pay is a cost, as in every other model). The company's AFFO deducts recurring capex; it adds back deferred financing cost amortization ($0.08), left in (as for SPG).
- P/AFFO at $58.79: **13.4x** (13.3x on company AFFO). 
- Payout: 3.258 / 4.38 = **74.4%** (`payout_ratio` 0.744).

## Cost of equity
- Risk-free 5.06% (`config/framework.yaml`), ERP 5.0%, **beta 1.0 (JUDGMENT, the framework default)**: Ke 10.06%.
- Measured beta, 103 weekly returns 2024-12 to 2026-12 vs SPY: **0.17** (correlation 0.16), `bars_2y_weekly.csv`. The fit is too weak to use: the stock moves with interest rates more than the equity market. Beta 0.6 (Ke 8.06%) is a lever, tested after the first run.

## Growth evidence
- Total AFFO grows by investing ~$10B a year at a ~7.1% cash yield, funded about 45/55 with new shares and debt. Shares rose 3.4% in a year. Per-share growth is the spread, not the total: 2023-2025 averaged +3.0% a year (2.0, 4.8, 2.1); 2026 is guided +4%.
- Same-store rent +1.1%: organic growth is small. Rent recapture above 100%.
- Funding cost: at 13.4x AFFO the equity costs ~7.5% (AFFO yield); new debt 3.7-5%. A lower share price narrows the spread and the growth (reflexive: the Bad case).
- Tenant risk: Walgreens 2.9% (unrated), Family Dollar 2.5%, AMC 0.8%, theaters 1.8%; cash-basis bad debt $2.5-10.9M a quarter.

## Multiples (JUDGMENT, with the evidence)
Price over trailing company AFFO per share:
| Point | Close | Trailing AFFO | P/AFFO |
|---|---|---|---|
| 2-year low, week of 2025-01-05 | $51.67 | FY2024 $4.19 | 12.3x |
| 2-year high, week of 2026-02-22 | $67.00 | FY2025 $4.28 | 15.7x |
| Today | $58.79 | TTM $4.42 ($4.38 after stock pay) | 13.3x (13.4x) |

## Scenario build sheet (written before the first run)
AFFO per share in year 3 = 4.38 x product over 3 years of (1 + total growth) / (1 + share_change); growth interpolates y1 to y3. Computed in code before the run.

| Scenario | Prob | Total AFFO growth y1 / y3 | Share change a year | AFFO/share y3 (per share a year) | P/AFFO y3 | Year-3 price | Why |
|---|---|---|---|---|---|---|---|
| **Bad** | 20% | +1% / +1% | +2% | $4.25 (-1.0%) | 11x | $46.78 | Tenant failures (pharmacy, dollar stores, theaters), refinancing at higher rates, the spread closes and issuance still runs; multiple below the 2-year low (12.3x) |
| **Weak** | 25% | +4% / +4% | +2.5% | $4.58 (+1.5%) | 12.5x | $57.19 | Same-store ~1%, thinner investment spread; multiple near the 2-year low |
| **Expected** | 40% | +7% / +6.5% | +3% | $4.88 (+3.6%) | 13.5x | $65.83 | The 2023-2026 per-share pace (+3-4%): $10B a year at ~7% funded at today's cost; multiple about today's |
| **Strong** | 15% | +9% / +9% | +3.5% | $5.12 (+5.3%) | 15.5x | $79.30 | Rates fall: cheaper equity, wider spread, multiple near the 2-year high (15.7x) |

Chances: Expected 40% because the per-share record is steady (+2% to +5% a year since 2023) and the lease book is long (8.5 years); Bad 20% because the company depends on issuing equity and its largest tenants include unrated pharmacy and discount retailers. Multiples are judgment anchored on the 2-year range above.

## Changes after the first run
| Date | Change | Reason |
|---|---|---|
| | none | |

## First run (2026-12-13) and levers (rule 69)
Card: **FAIRLY VALUED\*, $58.79 vs median fair value $53.86, 27% chance worth more, 80% range $44.29-$64.76.** Correlation 0 / 1: 21% / 30%: the verdict rests on the correlation judgment (OVERVALUED at 0). Top driver: `price_to_affo_y3` (rank correlation +0.94).

Levers, each one change to the frozen model (same seed, `engine.value.simulate`); none was adopted:
| Lever | P(worth more) | Median | Verdict |
|---|---|---|---|
| Base | 27% | $53.86 | FAIRLY VALUED |
| Beta 0.6 (Ke 8.06%) | 41% | $56.90 | FAIRLY VALUED |
| Every P/AFFO +1.5x | 52% | $59.17 | FAIRLY VALUED |
| Bad 10% / Expected 50% | 32% | $55.39 | FAIRLY VALUED |
| Beta 0.6 and P/AFFO +1.5x | 66% | $62.52 | FAIRLY VALUED |
| Company AFFO $4.42 (stock pay not deducted) | 29% | $54.35 | FAIRLY VALUED |

Reading: 27% sits 2 points above the OVERVALUED line; at correlation 0 it is 21%. The answer is the cost of equity against the yield: at 10.06% the 5.5% dividend plus ~3.6% per-share growth falls short, so even the Expected case ($57.27) is below the price. No tested lever reaches 75%; the combined beta and multiple lever gets to 66%. The weakest input is the exit multiple (judgment on a 2-year range, 12.3x-15.7x); the beta is the second (measured 0.17 with a 0.16 correlation, not usable).
