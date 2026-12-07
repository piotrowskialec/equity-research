# KRT sources (Karat Packaging Inc.), collected 2026-12-07

Market date 2026-12-04 (Friday; run on Monday 2026-12-07 before the open). Every number carries its source. Estimates are labelled. Research only, not advice.

## What the company is
Specialty distributor and manufacturer of disposable foodservice products (containers, cups, lids, bags, gloves), mostly sold to US restaurant chains and online. Most products are imported: sourcing in Q3 2026 was Taiwan 39.1%, China 14.4%, Indonesia/Malaysia/South America 19.4% (10-Q Q3 2026 MD&A). One reportable segment. Operating subsidiary: Lollicup USA Inc.

## Why the stock fell (rule 10)
| Date | Close | Source |
|---|---|---|
| 2026-10-05 | $54.55 | MetricDuck get_stock_price (IEX) |
| 2026-11-05 | $51.37 | same |
| 2026-11-06 | $33.465 (-34.9% in one day) | same |
| 2026-11-20 | $29.605 (low of the window) | same |
| 2026-12-04 | $36.62 (MetricDuck/IEX); **$36.65** (Massive grouped bar, `watchlist/prices/2026-12-04.csv`, used in the model) | both |

Cause: the Q3 2026 release (8-K [0001758021-26-000033](https://www.sec.gov/Archives/edgar/data/1758021/000175802126000033/krt-20261105xpressrelease.htm), 2026-11-05, after the close). Q3 operating margin 3.6% vs 6.9% a year earlier, adjusted EBITDA margin 6.6% vs 10.5%, net income $4.7M vs $7.6M, "results below our expectations" (management) on ocean freight (+17.0% container rate), resin and online shipping costs. Q4 guide: sales +9-11%, gross margin 33-35%, adjusted EBITDA margin "high-single digits". The Q2 2026 quarter (gross margin 56.6%) had carried the one-off IEEPA tariff refund, so trailing figures overstated the run rate.

## Inputs (filed figures)
| Item | Value | Source |
|---|---|---|
| Revenue TTM to 2026-09-30 | $503.61M = Q4 2025 115.6 (467.743 - 9M 2025 352.1) + 9M 2026 388.0 | 10-K FY2025 [0001758021-26-000010](https://www.sec.gov/Archives/edgar/data/1758021/000175802126000010/krt-20251231.htm); 10-Q Q3 2026 [0001758021-26-000037](https://www.sec.gov/Archives/edgar/data/1758021/000175802126000037/krt-20260930.htm); MetricDuck overview TTM 503.61 |
| Cash | $33.444M | 10-Q Q3 2026 balance sheet |
| Short-term investments (certificates of deposit, Level 2) | $10.000M | 10-Q Q3 2026 (XBRL ShortTermInvestments) |
| Debt (term loan, all current) | $23.071M | 10-Q Q3 2026 balance sheet |
| Net cash at 2026-09-30 | $20.373M = 33.444 + 10.000 - 23.071 | computed |
| Buybacks after 2026-09-30 | program-to-date $10.5M at 2026-11-30 vs $5.0M at 2026-09-30 ($3.0M FY2025 + $2.0M 9M 2026) -> **$5.5M in Oct-Nov 2026 (ESTIMATE)** | 8-K 2026-11-30 [0001758021-26-000040](https://www.sec.gov/Archives/edgar/data/1758021/000175802126000040/0001758021-26-000040-index.htm); Q3 release |
| **net_debt_mn** | **-14.87 = -20.373 + 5.5 (ESTIMATE)** | computed |
| Shares | 20,004,228 at 2026-11-03 (cover); 19,995,478 at 2026-09-30 | 10-Q Q3 2026 |
| **shares_mn** | **19.847 = 20.004 - 5.5 / $35 (ESTIMATE: average buyback price assumed $35, closes $29.6-$54.6 in the window)** | computed |
| Options / RSUs | 222,110 options at $18.53; 143,250 RSUs | 10-Q Q3 2026 XBRL |
| Dividend | $0.47 a quarter (declared 2026-11-03), $1.88 a year | Q3 release |
| IEEPA refund receivable | $1.530M (prepaid and other current assets) | 10-Q Q3 2026, Note 14 |
| CBP AD/CVD reserve (EAPA 7796) | $0.927M; paid $1.909M (2025), $0.273M (9M 2026), $0.788M (Oct 2026) | 10-Q Q3 2026, Note 14 |

### Owner FCF history (OCF - capex purchases - stock pay; 10-Ks, MetricDuck get_financials annual)
| Year | OCF | Capex | Stock pay | Owner FCF $M | % of revenue |
|---|---|---|---|---|---|
| FY2021 | 8.679 | 4.175 | 2.026 | 2.48 | 0.68% |
| FY2022 | 29.474 | 2.657 | 2.047 | 24.77 | 5.86% |
| FY2023 | 53.379 | 2.835 | 0.770 | 49.77 | 12.27% |
| FY2024 | 47.982 | 0.934 | 2.065 | 44.98 | 10.64% |
| FY2025 | 33.815 | 0.756 | 1.182 | 31.88 | 6.82% |

Dividends paid: FY2023 $20.909M, FY2024 $31.016M, FY2025 $36.100M (42%, 69%, 113% of owner FCF).

## fcf0 (ESTIMATE)
| Step | $M | Source / basis |
|---|---|---|
| TTM OCF | 65.382 = Q4 2025 15.357 (33.815 - 9M 2025 18.458) + 9M 2026 50.025 | 10-K FY2025; Q3 release cash-flow table |
| less IEEPA refund cash received | -25.192 | 10-Q Note 14 (one-off: recovery of tariffs paid in 2025 and Jan-Feb 2026) |
| less capex incl. equipment deposits | -3.943 = 9M 2026 2.807 (release FCF basis) + Q4 2025 purchases 0.236 + Q4 2025 deposits 0.9 (**ESTIMATE**: average quarterly deposits, 9M 2025 3.244 and 9M 2026 2.129) | release; MetricDuck capex Q |
| less stock pay | -1.631 = 9M 2026 1.493 + Q4 2025 0.138 (1.182 - 1.044) | 10-Q XBRL ShareBasedCompensation |
| less noncontrolling interest (Global Wells VIE) | -1.3 (**ESTIMATE**: 9M 2026 net income 41.5 less 40.5 attributable = 1.0, annualized) | Q3 release |
| = owner FCF ex refund | 33.32 | computed |
| less after-tax interest on net cash | -0.46 = 14.87 x 4.0% x (1 - 23.5%) (yield is an ESTIMATE; tax = 9M 2026 effective rate) | skill "Traps" |
| **fcf0** | **32.86 (6.53% of revenue)** | |

- Bias: if the $6.6M tax on the refund (10-Q MD&A) was paid in cash inside the TTM, removing the full $25.192M understates ex-refund FCF by up to $6.6M. Not measured.
- Cross-check, earnings basis: TTM net income attributable 47.28 (MetricDuck) - refund after tax 20.2 + D&A ~10.6 - capex 3.9 = 33.8 before working capital. Agrees within $1M.
- Run-rate check: Q3 2026 adjusted EBITDA $8.9M (6.6%); Q4 guide high-single-digit EBITDA margin. Today's run-rate owner FCF is below fcf0 (about 4-5% of sales, ESTIMATE).
- EV / fcf0 at $36.65: (36.65 x 19.847 - 14.87) / 32.86 = 21.7x. MetricDuck 8-quarter median EV/FCF (headline FCF) 18.0x.
- Dividend at $1.88 x 19.847M = $37.3M = 113% of fcf0. `dividend_payout_of_fcf` 0.9 (**ESTIMATE**, between the FY2023-25 average of 75% and today's 113%: the rate is not covered at today's FCF).

## Growth
- Q3 2026 sales +8.2% (volume +7.4%); 9M 2026 +10.2%; online sales +38% in Q3. FY2026 guide +9-11% (management claim).
- Eight new chain accounts won in Q2-Q3 2026; the largest (Gosh Enterprises) about $10-12M annualized from Feb 2027; another about $3.0M (8-K 2026-11-30, management claims). New Florida distribution center (Nov 2026).
- Organic: goodwill flat at $3.51M (10-Q), no acquisitions.
- Costs: Section 301 tariffs of 10%-12.5% on ~60 countries since 2026-07-24 replaced the IEEPA tariffs (10-Q MD&A); price increases planned Nov 2026 and Jan 2027 (claim).

## Build sheet (judgment, written before the first run; inputs frozen after it)
Year-3 values use owner FCF margin x revenue x EV/owner-FCF multiple. Base revenue $503.61M.

| Scenario | Chance | Growth y1 / y3 | Year-3 revenue | Margin y3 | Year-3 FCF | Multiple | Why |
|---|---|---|---|---|---|---|---|
| Bad | 20% | +2% / 0% | ~519 | 4.0% | ~20.8 | 10x | Freight, resin and tariff costs stay; price rises don't stick; margin at today's run rate (Q3 adj. EBITDA 6.6%). FY2021 shows 0.7% is possible; 4% is the Q3 run rate held for 3 years. 10x = a no-growth distributor with an uncovered dividend (cut assumed through the payout). |
| Weak | 30% | +6% / +3% | ~561 | 5.5% | ~30.9 | 13x | Chain wins arrive, margins recover only part-way (FY2022 5.9%). |
| Expected | 35% | +9% / +6% | ~626 | 7.0% | ~43.8 | 15x | Guide-level growth in 2027 from the new chains, slowing; margin near FY2025 (6.8%) and the 2022-TTM average ex the peak (7.3% for 2022, 2025, TTM). 15x = below the 18x 8-quarter median: the mix shift to online costs margin. |
| Strong | 15% | +12% / +8% | ~681 | 9.5% | ~64.7 | 18x | Price rises and sourcing shift restore FY2024-type margins (10.6%), not the FY2023 peak (12.3%). |

Share change: 0% (Bad: buybacks stop) to -0.8% a year (Strong), net of RSU grants. Cost of equity 10.06% = 5.06% + 1.0 x 5% (house defaults; beta not measured).
Adjustments today: IEEPA receivable after tax +$1.17M; EAPA reserve -$0.93M.

## Eligibility and ethics (2026-12-07)
Industry: disposable foodservice packaging, not in any excluded category.

| Search | Result |
|---|---|
| FTC (web, "Karat Packaging FTC complaint OR consent order") | Nothing on Karat |
| SEC enforcement (web) | None. A plaintiff law firm (Glancy Prongay Wolke & Rotter, July 2026) announced a fiduciary-duty investigation of the board: private, not a regulator |
| California Attorney General (web) | Only a 2015 Prop 65 settlement (Karat vinyl gloves), outside 3 years |
| Greenwashing / compostable claims (web) | No suit against Karat found. Lollicup is the plaintiff in a class action against Oregon DEQ (EPR law) |
| U.S. Customs and Border Protection (web, then the decision) | **Finding, read in full: CBP final administrative determination H338101 (2024-06-11), EAPA Consolidated Case 7796**, [PDF](https://cbp.gov/sites/default/files/2024-09/h338101_eapa_fad_lollicup_pv_aak.pdf) |
| 10-Q legal proceedings and Note 14 | Only the EAPA matter and the IEEPA refunds |

EAPA 7796, what it says: CBP affirmed (de novo review) its 2024-02-05 determination that Lollicup entered Chinese lightweight thermal paper converted in Taiwan "by evasion". Quote: "Lollicup entered covered merchandise by means of material and false documents or electronically transmitted data or information, written statements, or material omissions that resulted in AD cash deposits not being applied". The falsity rests on entering the goods as type "01" entries instead of type "03" AD/CVD entries and omitting the AD/CVD case numbers; CBP "explicitly do[es] not rely on Lollicup's country of origin designations". No finding of intent; the matter is between the importer and the government, not consumers. Cost so far about $3.0M paid plus a $0.927M reserve.

Classification: the 3-year exclusion covers "a regulator finding of deceptive practice". This is a regulator finding of material false statements to a regulator, inside 3 years, but not a consumer deception finding and not covered by the 2026-11-26 precedent (rule 42). **Not the analyst's call (rules 24, 32): `hold_reason`, question for the user.**

Other governance notes (not exclusions): auditor change 8-K (Item 4.01, 2026-03-17, text not extracted by MetricDuck: not yet read); purchases from Keary Global, owned by a family member of a stockholder, $31.8M in 9M 2026; leases from and a $12M loan to Global Wells (related-party VIE, eliminated in consolidation).

## Levers tested after the first run (rule 69; model unchanged)
First run 2026-12-07: **OVERVALUED, 18% chance worth more than $36.65, median fair value $23.74** (8% at correlation 0, 23% at 1: the verdict holds). Each lever alone, same seed:

| Lever | Chance | Verdict |
|---|---|---|
| Every year-3 multiple +3x | 27.9% | FAIRLY VALUED |
| Every year-3 margin +1.5 points | 29.7% | FAIRLY VALUED |
| Upside weight (Bad 10%, Weak 30%, Expected 35%, Strong 25%) | 26.4% | FAIRLY VALUED |

No single lever gets near the 75% UNDERVALUED line. The price asks for roughly FY2024 margins (10.6%) at an 18x multiple.

## Changes after the first run
| Date | Input | Old -> new | Why | Effect |
|---|---|---|---|---|
| | | | | |
