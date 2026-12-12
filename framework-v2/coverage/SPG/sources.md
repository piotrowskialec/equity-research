# SPG sources (Simon Property Group, Inc.), collected 2026-12-12

Market date 2026-12-11 (Friday; run Saturday 2026-12-12 ~08:30 New York). Every number carries its source. Estimates are labelled. Research only, not advice.

## What the company is
A self-managed REIT that owns malls, Premium Outlets and The Mills: 254 properties, 206 million square feet in North America, Asia and Europe, plus a 20.7% stake in Klépierre (Paris-listed) at 2026-09-30. It bought the rest of The Taubman Realty Group (TRG) on 2025-10-31, partly for 4,980,693 new Operating Partnership units (Q3 2026 and FY2025 releases, below). Fiscal year = calendar year.

## Is the name allowed? (rules 24, 32, 39-42)
- Not gambling, lending, tobacco or weapons; not on `never_tickers`. A mall landlord.
- Regulator findings: web search "Simon Property Group settlement attorney general OR FTC OR SEC deceptive 2024 2025 2026" (2026-12-12) found none in 2024-2026. The only results are older: the 2017 New York AG antitrust assurance (radius restrictions at Woodbury Common, $945,000, no admission; [NAAG](https://www.naag.org/multistate-case/in-the-matter-of-investigation-of-simon-property-group-assurance-no-17-154-aug-21-2017/)) and the 2004 gift-card suits (settled with no payment; FY2006 10-K). Both outside the 3-year window and not deceptive-practice findings against the company.
- 10-Q Q3 2026 [0001104659-26-123591](https://www.sec.gov/Archives/edgar/data/1063761/000110465926123591/spg-20260930x10q.htm): Item 4, disclosure controls effective, no change in internal control; Note 10, ordinary-course litigation "will not have a material adverse effect"; Operating Partnership guarantees $128.4M of JV mortgage debt; all ground and office leases are operating leases (liability $724.961M).
- **Allowed. No `hold_reason`.**

## Price
| Date | Close | Source |
|---|---|---|
| 2026-12-11 | **$227.78** | Massive grouped daily bar, `watchlist/prices/2026-12-11.csv` (used in the model) |
| 2026-12-11 | $227.91 | MetricDuck overview (IEX). 52-week range $178.15-$236.67 |
| 2y weekly closes (Massive `/v2/aggs/ticker/SPG/range/1/week`, adjusted) | low $146.05 (week of 2025-03-30), high $235.27 (week of 2026-11-22); largest weekly-close drawdown -21.5% | `coverage/SPG/bars_2y_weekly.csv` |

## Inputs (filed figures)
| Item | Value | Source |
|---|---|---|
| Real Estate FFO FY2025 | $4,812M, $12.73 per diluted share (FY2024 $4,597M, $12.24) | FY2025 release 8-K [0001104659-26-009209](https://www.sec.gov/Archives/edgar/data/1063761/000110465926009209/0001104659-26-009209-index.htm) |
| Real Estate FFO 9M 2026 / 9M 2025 | $3,733M, $9.82 / $3,484M, $9.24 | Q3 2026 release 8-K [0001104659-26-123325](https://www.sec.gov/Archives/edgar/data/1063761/000110465926123325/tm2627777d1_8k.htm) |
| **Real Estate FFO TTM to 2026-09-30** | **$5,061M = 4,812 + 3,733 - 3,484; $13.31 per share = 12.73 + 9.82 - 9.24** | computed. Implied diluted shares plus units 380.2M |
| FY2026 guidance (management claim) | Real Estate FFO $13.30-$13.40 per share (raised $0.10 on 2026-11-05) | Q3 2026 release |
| Shares and OP units 2026-09-30 | 322,470,211 shares + 55,755,703 units = 378,225,914 (2025-12-31: 380,913,584; -0.71% in 9 months) | Q3 2026 supplemental |
| Buybacks | Q3 2026: 1,137,182 shares at $207.98 ($236.5M); H1 2026: 1,758,373 shares | Q3 2026 supplemental and release |
| Dividend | $2.20 (Q1 2026), $2.25 (Q2), $2.25 (Q3), $2.30 declared for Q4 2026 (+4.5% y/y) | MetricDuck `dividends_per_share` (10-Qs); Q3 2026 release |
| Consolidated debt 2026-09-30 | $28,423.903M (unsecured $21,261.867M at 3.76%, 8.4 years; mortgages $7,383.287M at 4.95%) | Q3 2026 supplemental, debt table |
| Our share of total debt incl. JVs | $35,352.154M, 4.27%, 6.4 years; 94.8% fixed | same |
| Cash and short-term investments | $569.94M (consolidated); $1.3B incl. share of JV cash | MetricDuck overview (10-Q); Q3 2026 release |
| EBITDA TTM (consolidated) | $5,131.597M | MetricDuck `ebitda` TTM, 10-Q Q3 2026 |
| New debt cost | Q3 2026 notes $800M at 5.45% (7.7 years); secured loans ~$970M at 6.33% | Q3 2026 release |
| Operating stats | Occupancy 96.5% (96.4%); base rent $62.75 psf (+6.1%); retailer sales $852 psf (+14.8%) | Q3 2026 release |
| Top tenants (share of US base rent) | The Gap 2.5%, Knitwell 1.6%, Tapestry, Kering, American Eagle 1.5% each | Q3 2026 supplemental |

## AFFO (ESTIMATE: Simon does not publish AFFO)
AFFO here = Real Estate FFO - recurring capex - non-cash rent. Real Estate FFO already deducts stock pay (GAAP expense) and excludes the Other Platform Investments (retail brand stakes) and mark-to-market items.

| Step | $M | Basis |
|---|---|---|
| Real Estate FFO TTM | 5,061.00 | above |
| less recurring capex | -688.01 | FY2025 capital expenditure table (accrual): tenant allowances, operational capex (CAM and non-CAM) and redevelopment with no added square footage. Consolidated 285.767 + 234.459 + 46.271, plus our share of JVs 49.602 + 63.488 + 8.423 (FY2025 supplemental). The 9M 2026 table gives 462.884, or 617.18 a year (x 4/3); the larger FY2025 figure is used. Consolidated column includes partners' share of consolidated JVs (small; ESTIMATE). Leasing commissions are not broken out: MISSING |
| less consolidated straight-line rent | -49.42 | XBRL `StraightLineRent`: FY2025 27.790 + 9M 2026 39.419 - 9M 2025 17.786 (10-K FY2025, 10-Qs). Sign read as rent recognized above cash (deducted in the cash flow statement); ESTIMATE on sign |
| less JV straight-line and lease FMV amortization, our share | -59.30 | releases footnote D: straight-line Q4 2025 10.3 + 9M 2026 45.7; FMV 0.3 + 3.0 |
| **AFFO TTM** | **4,264.27 = 84.3% of Real Estate FFO** | computed in code |
| **affo_per_share0** | **11.21 = 4,264.27 / 380.2** | |

- Not adjusted (small, left out): debt discount and issuance-cost amortization, consolidated lease FMV amortization.
- Left out of value (upside not modelled): the Other Platform Investments (carrying value not found in this pull: MISSING) and anything above Klépierre's income in FFO.
- P/AFFO at $227.78: **20.3x**. P/Real Estate FFO 17.1x TTM, 17.1x on the 2026 guide midpoint ($13.35).
- Payout: $2.30 x 4 = $9.20 / $11.21 = **82%** (`payout_ratio` 0.82).
- Net debt / EBITDA: (28,423.9 - 569.9) / 5,131.6 = **5.43x** consolidated. On our share of JV debt (35,352 - 1,300) over consolidated EBITDA it is 6.64x, an upper bound because JV EBITDA is not in the denominator.

## Cost of equity
- Risk-free 5.06% (`config/framework.yaml`), ERP 5.0%, **beta 1.0 (JUDGMENT, the framework default)**: Ke 10.06%.
- Measured beta, 104 weekly returns 2024-12 to 2026-11 vs SPY: **0.64** (correlation 0.49), `bars_2y_weekly.csv`. The window has no recession and the company is levered 5.4x, so the default is kept; beta 0.64 (Ke 8.26%) is a lever, tested after the first run.

## Growth evidence
- Real Estate FFO per share: FY2024 $12.24, FY2025 $12.73 (+4.0%), 9M 2026 +6.3%, FY2026 guide $13.30-$13.40 (+4.5% to +5.3%). Part of 2026 is TRG, bought partly with new units (bought growth, not organic).
- Domestic property NOI +6.6% in Q3 2026, +7.3% in 9M 2026 (release).
- Refinancing drag: unsecured notes carry 3.67% (fixed) against 5.45% on the latest issue; each $1B refinanced at +1.8 points costs about $18M a year, 0.4% of AFFO (ESTIMATE). Maturity ladder not read this run.

## Multiples (JUDGMENT, with the evidence)
Price over trailing Real Estate FFO, converted to AFFO at today's 84.3% ratio (ESTIMATE: the ratio is assumed constant):
| Point | Close | P/RE FFO | P/AFFO est |
|---|---|---|---|
| 2-year low, week of 2025-03-30 (tariff sell-off) | $146.05 | 11.9x (FY2024 $12.24) | 14.2x |
| 2-year high, week of 2026-11-22 | $235.27 | 17.7x (TTM $13.31) | 21.0x |
| Today | $227.78 | 17.1x | 20.3x |

## Scenario build sheet (written before the first run)
AFFO per share in year 3 = 11.21 x product over 3 years of (1 + total growth) / (1 + share_change); growth interpolates y1 to y3.

| Scenario | Prob | Total AFFO growth y1 / y3 | Share change a year | P/AFFO y3 | Why |
|---|---|---|---|---|---|
| **Bad** | 25% | -6% / 0% | 0% | 14x | Consumer recession: tenant failures among the apparel names (Gap 2.5%, Knitwell 1.6% of rent), occupancy back toward the low 90s, refinancing at +1.5-2 points; multiple back to the 2025 trough (14.2x). Buybacks stop |
| **Weak** | 25% | +1% / +2% | -0.3% | 17x | Retail sales cool from +14.8%; NOI growth ~2-3% less refinancing drag; multiple near the middle of the 2-year range |
| **Expected** | 35% | +4% / +4% | -0.5% | 20x | Guide-like NOI growth (+5% 2026 Real Estate FFO) less ~1 point of refinancing drag; buybacks at the 9M 2026 pace (-0.7%); multiple about today's (20.3x) |
| **Strong** | 15% | +6% / +6% | -1.0% | 23x | Redevelopment pipeline ($1.15B at 9% expected yield) delivers, rents keep rising 6%; multiple above the 2-year high |

Chances: Bad 25% because a mall REIT at 5.4x leverage and an 82% payout has a real cyclical downside, and its tenants are discretionary retailers. Multiples are judgment anchored on the 2-year range above.

## Changes after the first run
| Date | Change | Reason |
|---|---|---|
| | none | |

## First run (2026-12-12) and levers (rule 69)
Card: **OVERVALUED, $227.78 vs median fair value $186.25, 20% chance worth more, 80% range $134.21-$244.69.** Correlation 0 / 1: 11% / 24% (verdict holds). Top driver: `price_to_affo_y3` (rank correlation +0.95).

Levers, each one change to the frozen model (same seed, `engine.value.simulate`); none was adopted:
| Lever | P(worth more) | Median | Verdict |
|---|---|---|---|
| Base | 20% | $186.25 | OVERVALUED |
| Measured beta 0.64 (Ke 8.26%) | 27% | $195.70 | FAIRLY VALUED |
| Every P/AFFO +3x | 39% | $213.60 | FAIRLY VALUED |
| Bad 15% / Expected 45% | 24% | $196.77 | OVERVALUED |
| Beta 0.64 and P/AFFO +3x | 47% | $224.43 | FAIRLY VALUED |
| Recurring capex at the 9M 2026 run-rate (AFFO $11.40) | 22% | $189.41 | OVERVALUED |

Reading: OVERVALUED at 20% is close to the 25% line and rests on two judgments, the beta (1.0 vs a measured 0.64) and the exit multiples. No lever gets near 75%: the price already sits at the top of the 2-year P/AFFO range (20.3x vs 21.0x high), so the stock is not undervalued on any tested input. The weakest input is AFFO itself (an ESTIMATE: Simon publishes no AFFO, leasing commissions are MISSING).
