# ADSK (Autodesk, Inc.): sources and build sheet

*Written 2026-12-21 (market date 2026-12-18; a Monday pre-market run, no new session) by the scheduled daily run. Research only, not advice. Model type `growth` (FCF after stock pay × year-3 EV/FCF). This file was written to disk before any engine run (2026-12-15 and 2026-12-20 lessons).*

Latest 10-Q: Q3 FY2027 (quarter to 2026-10-31), [0000769397-26-000071](https://www.sec.gov/Archives/edgar/data/769397/000076939726000071/adsk-20261031.htm) (filed 2026-11-25). Q3 FY2027 earnings release: 8-K [0000769397-26-000069](https://www.sec.gov/Archives/edgar/data/769397/000076939726000069/adsk-20261124.htm) (2026-11-24). Latest 10-K: FY2026 (year to 2026-01-31), [0000769397-26-000015](https://www.sec.gov/Archives/edgar/data/769397/000076939726000015/adsk-20260131.htm) (filed 2026-03-03). Statement figures from MetricDuck `get_financials` / `get_earnings` `raw_data` and the release tables (`get_filing_section`).

## Filings since the 10-K (2026-12-17 lesson: every one read or listed)
| Filed | Form | Accession | What | In the model? |
|---|---|---|---|---|
| 2026-04-24 | 8-K 5.02 | 0000769397-26-000024 | Officer/director change (84 words) | Not read this run (no financial term) |
| 2026-05-06 | DEF 14A | 0000769397-26-000030 | Proxy | Not read |
| 2026-05-28 | 8-K 1.01 | [0001213900-26-062125](https://www.sec.gov/Archives/edgar/data/769397/000121390026062125/0001213900-26-062125-index.htm) | MaintainX merger agreement, ~$3.575bn; **$150M of RSUs to MaintainX employees after closing** | Yes: deal in net debt; RSUs are stock pay (in the share-change and margin judgment) |
| 2026-05-28 / 05-29 | 8-K 2.02 / 10-Q | 0000769397-26-000041 / -000044 | Q1 FY2027 | Yes (9M figures) |
| 2026-06-15 | 8-K 1.01, 2.03 | 0001213900-26-068533 | Credit agreement amendment, 364-day $1bn term loan | Yes (debt note) |
| 2026-06-18 | 8-K 5.03, 5.07 | 0000769397-26-000050 | Officer exculpation charter amendment; annual meeting votes | No financial effect |
| 2026-07-13 | 8-K 8.01 | [0001213900-26-077574](https://www.sec.gov/Archives/edgar/data/769397/000121390026077574/0001213900-26-077574-index.htm) | $2.0bn commercial paper program | Yes (debt) |
| 2026-08-03 | 8-K 8.01 | 0001213900-26-084276 | MaintainX closing (date matches the 10-Q note) | Yes |
| 2026-08-27 / 08-28 | 8-K 2.02 / 10-Q | 0000769397-26-000059 / -000061 | Q2 FY2027 | Yes (9M figures) |
| 2026-09-10 | 8-K 1.01, 2.03 | 0001193125-26-387877 | $1.0bn senior notes (5.05% 2029, 5.65% 2033) | Yes (debt note) |
| 2026-11-24 / 11-25 | 8-K 2.02 / 10-Q | 0000769397-26-000069 / -000071 | Q3 FY2027 | Yes |
`list_recent_filings` for ADSK since 2026-12-18: none.

## What the company is
Design and make software sold by subscription (10-K; MetricDuck overview): AEC (architecture, engineering, construction) $1,097M of Q3 FY2027 revenue (51%, +19%), AutoCAD and AutoCAD LT $525M (+11%), Manufacturing $403M (+13%), Other products $135M (+35%, "primarily due to revenue from MaintainX", 10-Q MD&A). Q3 revenue $2,160M, +17% reported, **+14% constant currency** (release). Gross margin 90.6%.

**MaintainX** (maintenance and asset-operations software): bought 2026-08-03 for **$3,538M net of cash acquired** ($3,660M total; goodwill $3,120M), financed with cash, a $1bn 364-day term loan (since repaid by $1bn of notes) and commercial paper (10-Q Note "Business Combinations", "Borrowing Arrangements"). Pro forma results not given ("not material"). Its revenue is not disclosed: the Other products line grew $35M in Q3, so MaintainX was **at most ~$35M in Q3 (ESTIMATE, upper bound)**, about 1.6 points of the 17%. Organic growth in constant currency is therefore about **12-13% (ESTIMATE)**.

## Price history (rule 10)
MetricDuck `get_stock_price` 2025-06-20..2026-12-18 (IEX closes): 2-year-window high $326.56 (2025-09-08); low **$187.71 (2026-06-22)**; $222.77 on 2026-12-18. Massive grouped bar 2026-12-18: **$222.76** (`watchlist/prices/2026-12-18.csv`).
| Window | Move | Reported cause |
|---|---|---|
| 2026-01-07 → 2026-02-23 | $293.79 → $218.70, -26% | not checked this run |
| 2026-06-01 → 2026-06-22 | $248.28 → $187.71, -24% | not checked this run (the MaintainX deal was announced 2026-05-28) |
| 2026-09-03 → 2026-09-09 | $237.46 → $206.55, -13% | not checked |
| Last 20 sessions | $243.43 (2026-11-19) → $222.77, **-8.5%** | under rule 10's 15% trigger |

## Inputs (filed figures)
| Input | Value | Source |
|---|---|---|
| Price | **$222.76** (2026-12-18 close) | Massive grouped daily bar |
| Shares | **210M** diluted weighted, Q3 FY2027 (208M outstanding at 2026-10-31) | release income statement; MetricDuck overview |
| Debt | **$4,469M** = short-term (commercial paper) 993 + current notes 499 + long-term notes 2,977. Principal: notes $3,500M (3.50% 2027 $500M, 2.85% 2030 $500M, 2.40% 2031 $1,000M, 5.30% 2035 $500M, 5.05% 2029 $500M, 5.65% 2033 $500M) + CP $1,000M at 4.30% | release balance sheet; 10-Q debt note |
| Cash and marketable securities | $1,901M = 1,677 + 36 + 188 (long-term) | release balance sheet |
| **Net debt** | **$2,568M** = 4,469 - 1,901 | computed |
| Operating leases | $234M (53 + 181): operating, not in net debt | release balance sheet |
| Revenue FY2026 | $7,206M (+17.5%) | 10-K |
| **FY2027 guidance (2026-11-24)** | revenue **$8,360-8,375M**, FCF **$2,725-2,750M** (OCF less ~$70M capex), non-GAAP operating margin 39.2-39.3%; includes MaintainX | release, `earnings_guidance` |
| 9M FY2027 cash flow | OCF $1,986M; capex $44M; purchases of intangible assets $96M (9M FY2026: $27M); strategic investments $14M; business combinations $3,584M | release cash flow |
| Stock pay | Quarters: Q1-Q3 FY2027 155 / 184 / 186 (9M $525M); FY2026 $788M; FY2025 $683M. Q4 FY2027 guided SBC $0.86-0.93 a share | MetricDuck `get_metric_history`; release guidance reconciliation |
| Interest | Q3 FY2027 expense $46M, income $15M; 9M expense $90M, income $67M | 10-Q XBRL `InterestExpense`, `InvestmentIncomeInterestAndDividend` |
| Tax rate for interest | **21% (ESTIMATE: US statutory)**. GAAP rates are distorted by discrete items (a $105M Q3 benefit, a $163M Q4 reserve release, release note 2) | judgment |
| Dividends | none | cash flow statement |

### FCF history (OCF - capex - stock pay, $M)
| FY (to Jan) | Revenue | OCF - capex | Stock pay | FCF after stock pay | Margin |
|---|---|---|---|---|---|
| 2023 | 5,005 | 2,025 (MetricDuck fcf) | 657 | 1,368 | 27.3% |
| 2024 | 5,497 | 1,252 | 703 | 549 | 10.0% |
| 2025 | 6,131 | 1,505 | 683 | 822 | 13.4% |
| 2026 | 7,206 | 2,409 (2,452 - 43, release) | 788 | 1,621 | 22.5% |
| TTM to 2026-10-31 | 8,097 (MetricDuck TTM $8.10B) | 2,914 (OCF 2,975 - capex 61) | 706 | 2,208 | 27.3% |
FY2024-FY2025 were depressed by the move from multi-year upfront billing to annual billing (the 2024 internal investigation found the company had relied on upfront multi-year billing to meet FCF targets; [Construction Dive](https://www.constructiondive.com/news/autodesk-finances-investigation-sec-software/712347/)). The TTM includes Q4 FY2026, a strong billing quarter; the FY2027 guide implies Q4 FY2027 OCF of about $821M (2,737.5 + 70 - 1,986).

## fcf0 (ESTIMATE, FY2027 = year ending 2027-01-31, six weeks after the price date)
**$1,938.17M (23.16% of revenue0 $8,367.5M, the guidance midpoint)** =
- 2,737.5 FCF (guidance midpoint; 9 months filed, Q4 is company guidance: a claim)
- − 128 purchases of intangible assets (ESTIMATE: 9M 96 × 4/3; capex-like, subtracted per the 2026-12-15 lesson)
- − 712.95 stock pay (525 filed + 0.895 × 210 Q4 guided midpoint)
- + 41.62 after-tax net interest added back (FY2027 net interest: expense 90 + 44.69 Q4 run-rate − income 67 − 15 = 52.69, × 0.79; net debt is subtracted separately, and interest earned on cash counted in net debt comes out with it, rule 12).
- EV / fcf0 today: (222.76 × 210 + 2,568) / 1,938.17 = 49,347.6 / 1,938.17 = **25.5x**.

**Interest the company will pay comes out once, as an adjustment** (2026-12-20 lesson: the engine keeps unlevered FCF as cash): run-rate gross interest 178.75 a year (coupons above 135.75 + CP 1,000 × 4.30% = 43) − interest income 60 (Q3 15 × 4) = 118.75 pre-tax, 93.81 after tax; × 2.48423 (3-year annuity at 10.06%, computed) = **$233.05M**. Held at today's debt (ESTIMATE: CP and the 2027 notes refinanced at similar rates).

## Build sheet (judgment; inputs fixed in `model.json` before the first run)
| Scenario | Chance | Revenue growth y1 / y3 | FCF margin y3 | EV/FCF y3 | Share change a year | Arithmetic and reason |
|---|---|---|---|---|---|---|
| Bad | 25% | +6% / +3% | 20% | 14x | -1% | AI design tools compress seat-based pricing and AEC slows with construction: organic growth falls from ~12% to ~5%, MaintainX adds ~1 point in year 1 (ESTIMATE: ~$60-70M more revenue for its first full year). Margin falls from 23.2% as stock pay rises (MaintainX's $150M RSUs) and pricing gains stop; 20% is between FY2025 (13%, billing transition) and FY2026 (22.5%). 14x is what the market pays for a low-growth, contested franchise |
| Weak | 30% | +10% / +7% | 24% | 19x | -1.5% | Growth near the FY2027 constant-currency organic rate less a slowdown; margin roughly flat; multiple below today's 25.5x |
| Expected | 33% | +13% / +10% | 27% | 23x | -2% | FY2027 is +16% reported (+12-13% organic cc + MaintainX + FX); year 1 keeps ~12% organic + ~1 pt MaintainX; current RPO +10% (release) points to ~10% by year 3. Margin rises ~1.3 pts a year as non-GAAP operating margin (39.2% guided) expands and stock pay falls as a share of revenue (9.8% → ~8.5% ESTIMATE). Multiple a little below today's |
| Strong | 12% | +16% / +13% | 30% | 28x | -2% | AI features lift price and seats, AEC and construction keep compounding; multiple back toward the 8-quarter median EV/FCF (25.9x before stock pay, MetricDuck overview) on an after-stock-pay basis |
- **Multiples (judgment):** EV / FCF after stock pay with interest added back, the same basis as fcf0 (rule 22). Today 25.5x.
- **Share change:** TTM share count -1.89% on $1.58bn of buybacks (MetricDuck overview); the engine spends kept cash on buybacks at each year's modelled price.
- **Cost of equity:** beta 1.0 (default, not measured: no `bars_2y` file for ADSK), 10.06%. No premium. Tested as a lever after the first run.
- **Hand check (Expected, year 1):** revenue 8,367.5 × 1.13 = 9,455.3; margin 23.16% + (27% - 23.16%) / 3 = 24.44% → FCF ≈ 2,311; the engine's year rows give the rest.

## Eligibility and ethics (2026-12-21)
Not in `universe.never`: design software; no gambling, lending, tobacco or weapons. Searches (web, one regulator per search; rule 41):
| Search | Result |
|---|---|
| SEC: "Autodesk SEC enforcement investigation free cash flow non-GAAP operating margin practices" | Audit Committee internal investigation (March-May 2024) into FCF and non-GAAP operating margin practices; **no restatement**; Autodesk self-reported to the SEC on 2024-03-08 ([Law360](https://law360.com/articles/1846607), [Construction Dive](https://www.constructiondive.com/news/autodesk-finances-investigation-sec-software/712347/)) |
| SEC / DOJ status: "Autodesk SEC investigation concluded no enforcement action 2025" | **SEC closed its matter on 2025-08-19; the US Attorney's Office (N.D. Cal.) closed its matter on 2025-08-21** ([Q2 FY2026 release, 8-K](https://www.sec.gov/Archives/edgar/data/769397/000076939725000114/q226pressrelease.htm)). No finding |
| FTC: "Autodesk FTC complaint deceptive" | Only the 1997 Softdesk merger consent order (antitrust, older than 3 years). No deception finding |
| State AGs: "Autodesk attorney general settlement" | None found; private settlements only (ZWSoft 2015, licence audits) |
| CFPB / consumer protection: "Autodesk CFPB OR consumer protection regulator finding auto-renewal subscription" | None found; BBB complaints only (not findings) |
| Export (BIS / OFAC): "Autodesk Bureau of Industry and Security OR OFAC settlement export violation" | None found |
| Private litigation (10-Q Note 14, Item 1) | Securities class action over the 2024 investigation **dismissed with prejudice 2026-01-26**, on appeal (reply brief 2026-09-16); derivative suits stayed. Not regulator findings |
**Conclusion:** no regulator finding of deceptive practice in the last 3 years; no `hold_reason`. The 10-Q legal note names no foreign regulator. Controls: disclosure controls effective, no change in internal control (10-Q Item 4).

## Levers tested after the first run (rule 69; model unchanged)
Card: **44%** at correlation 0.6; 41% at 0 and 47% at 1, the verdict holds. Each lever alone, `python3 -m engine` on a scratch copy of `model.json`:
| Lever | Median fair value | Chance worth more than $222.76 |
|---|---|---|
| Model as filed | $210.04 | 44% |
| Every year-3 multiple -20% (rule 14) | $170.65 | 26% (one point above OVERVALUED) |
| Every year-3 multiple +20% | $249.56 | 59% |
| Beta 1.3 (cost of equity 11.56%; interest adjustment left at 10.06%) | $201.64 | 41% |
| Bad 15%, Expected 43% | $232.12 | 54% |
| Bad 35%, Expected 23% | $187.12 | 35% |
| fcf0 on the trailing 12 months instead of FY2027 guidance (revenue0 8,097, fcf0 2,208 + 41.62; rough: TTM interest not rebuilt) | $204.33 | 42% |
None reaches UNDERVALUED (75%). The year-3 multiple drives fair value most (rank correlation +0.91), then the year-3 margin (+0.83). The weakest input is the multiple: it stands in for how far the market thinks AI design tools threaten seat-based CAD pricing, which no filing measures.

## Changes after the first run
None.
