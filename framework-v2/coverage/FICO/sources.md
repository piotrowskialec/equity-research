# FICO (Fair Isaac Corporation): sources and build sheet

*Written 2026-12-20 (market date 2026-12-18; a Sunday run, no new session) by the scheduled daily run. Research only, not advice. Model type `growth` (FCF after stock pay × year-3 EV/FCF).*

Latest 10-K: FY2026 (year to 2026-09-30), [0000814547-26-000042](https://www.sec.gov/Archives/edgar/data/814547/000081454726000042/fico-20260930.htm) (filed 2026-11-06). Q4 FY2026 earnings release: 8-K [0000814547-26-000037](https://www.sec.gov/Archives/edgar/data/814547/000081454726000037/fico-20261104.htm) (2026-11-04). Statement figures from MetricDuck `get_financials` `raw_data` and the release tables.

## What the company is
Two segments (10-K): **Scores** (FICO Score licensed business-to-business through the credit bureaus and, from FY2026, a Mortgage Direct License Program; plus consumer royalties) $1,652.222M, 65% of FY2026 revenue; **Software** (decisioning platform, fraud, analytics) $882.651M, 35%. Scores segment operating margin 90% (10-K results of operations). US revenue $2.0bn of $2,534.873M.

## Why the price fell (rule 10)
$1,750.53 on 2025-06-02, $1,874.30 on 2025-10-07 (2-year high in the pulled window), **$632.60 on 2026-12-18 (MetricDuck) / $633.16 (Massive)**, -66% from that high. MetricDuck `get_stock_price` 2025-06-02..2026-12-18. Big days, each with its reported cause (web, secondary sources, linked):
| Date | Close | Move | Reported cause |
|---|---|---|---|
| 2026-03-10..12 | 1,440.96 → 1,093.76 | -24% in 3 sessions | not checked this run |
| 2026-07-30 | 1,374.83 → 1,139.03 | -17% | Q3 FY2026 results day (8-K 0000814547-26-000031); cause not checked |
| 2026-09-04 | 1,118.69 → 934.60 | -16% | not checked; on 2026-09-09 FHFA expanded VantageScore 4.0 access to all approved GSE lenders ([HousingWire](https://www.housingwire.com/articles/gses-broaden-vantagescore-4-0-access-rocket-uwm-dominate-volume/)) |
| **2026-09-29** | 841.75 → 617.29 | **-27%** | FHFA Director Pulte said on 2026-09-28 that Fannie Mae and Freddie Mac will use **one pricing grid** for FICO Classic and VantageScore 4.0, removing the 20-point adjustment that priced VS4 loans worse; no effective date given ([HousingWire](https://www.housingwire.com/articles/fhfa-unified-llpa-grid-fico-vantagescore/), [TIKR](https://www.tikr.com/blog/fico-sinks-27-as-trump-admin-announces-plans-to-end-its-mortgage-scoring-monopoly)) |
| 2026-10-26 | 814.77 → 706.82 | -13% | not checked |
Last 20 sessions: $677.10 (2026-11-17) → $632.60, -6.6%, under rule 10's 15% trigger.

## Inputs (filed figures)
| Input | Value | Source |
|---|---|---|
| Price | **$633.16** (2026-12-18 close) | Massive grouped daily bar 2026-12-18 (`watchlist/prices/2026-12-18.csv`) |
| Shares | **21.559M** diluted weighted Q4 FY2026 (21.381M outstanding at 2026-09-30) | earnings release income statement; 10-K balance sheet (MetricDuck) |
| Debt | **$5,259.104M** = current 337.500 + long-term 4,921.604 (term loan principal $1,185.0M, senior notes $3,400.0M, rest the revolver; $1.0bn revolving line) | 10-K balance sheet; `table_debt_maturities`; MD&A liquidity |
| Cash and marketable securities | $217.599M + $51.714M (of the cash, $165.9M is held abroad) | release balance sheet; MD&A |
| **Net debt** | **$4,989.791M** = 5,259.104 - 217.599 - 51.714 | computed |
| Revenue FY2026 | **$2,534.873M** (+27.3%; Scores +41%, Software +7%) | 10-K |
| Operating cash flow FY2026 | $1,072.065M | release cash flow |
| Capex incl. capitalized software | $37.690M = 2.140 + 35.550 | release (company FCF $1,034.375M) |
| Stock pay FY2026 | $185.457M (plus $112.564M paid for net share settlement taxes, a financing flow, not subtracted again) | release |
| Interest expense | FY2026 $223.314M; quarters 42.006 / 44.579 / 59.877 / **76.852** (debt rose from $3.06bn to $5.26bn to fund buybacks of $3,045.991M) | MetricDuck `get_metric_history` (10-K, 10-Qs) |
| Tax rate | 24.10% = 265.083 / 1,100.050 (FY2026 provision / pretax) | release |
| One-offs in Q4 FY2026 | $65M accrual, proposed antitrust class-action settlement (cash still to pay); $47.9M gain on an equity investment (non-operating, not in FCF); $27.3M restructuring | release |
| Dividends | none | 10-K |

### FCF history (company FCF - stock pay, $M)
| FY | Revenue | OCF | Capex (PP&E only, MetricDuck) | Stock pay | FCF after stock pay | Margin |
|---|---|---|---|---|---|---|
| 2022 | 1,377.270 | 509.450 | 6.029 | 115.355 | 388.1 | 28.2% |
| 2023 | 1,513.557 | 468.915 | 4.237 | 123.847 | 340.8 | 22.5% |
| 2024 | 1,717.526 | 632.964 | 8.884 | 149.439 | 474.6 | 27.6% |
| 2025 | 1,990.869 | 778.807 | 8.922 | 156.667 | 613.2 | 30.8% |
| 2026 | 2,534.873 | 1,072.065 | 2.140 | 185.457 | 884.5 | 34.9% |
These history margins use PP&E capex only and are before the interest add-back; fcf0 below uses capitalized software too.

## fcf0 (ESTIMATE)
**$1,018.42M (40.18% of revenue)** = 1,034.375 (company FCF) - 185.457 (stock pay) + 169.50 (after-tax interest: 223.314 × (1 - 24.10%); net debt is subtracted separately, so interest is added back).
- **Interest paid is taken out once, as an adjustment** (the engine keeps unlevered FCF as cash, which would credit FICO with cash it pays as interest): run-rate after-tax interest 76.852 × 4 × (1 - 24.10%) = $233.33M a year; present value over 3 years at 10.06% = 233.33 × 2.48423 = **$579.65M**. Held flat at today's debt (ESTIMATE: refinancing at other rates and further debt-funded buybacks are not modelled).
- EV / fcf0 today: (633.16 × 21.559 + 4,989.791) / 1,018.42 = 18,640.1 / 1,018.42 = **18.3x**.

## Mortgage exposure (the decisive input)
- Mortgage originations revenue: 51% of B2B scores and 42% of Scores revenue in Q1 FY2026, up 60% YoY (company, Q1 FY2026 call, 8-K 0000814547-26-000010 transcript; **machine-transcribed**, a claim).
- Q4 FY2026: 67% of B2B and 58% of Scores revenue, up 72% on unit price, volumes down high single digits ([Zacks](https://zacks.com/stock/news/3024757/fico-q4-earnings-beat-on-scores-pricing-and-software-growth); secondary source, not checked against a transcript: the Q4 transcript is not in MetricDuck).
- FY2026 mortgage revenue **ESTIMATE ≈ $826M** (50% of Scores, between the Q1 and Q4 shares). At a ~90% segment margin, every 10% cut in mortgage price is about $83M of revenue and ~$56M of after-tax FCF (ESTIMATE, 24% tax, before any volume change).
- Pricing: no FY2027 guidance. "We are transitioning to bespoke mortgage originations pricing ... programs that will cover calendar-year 2027 ... we are not providing fiscal year 2027 guidance at this time" (release, 2026-11-04). FICO Score 10T approved by FHFA for future GSE use (April 2026, 10-K); Mortgage Direct License Program launched in FY2026 (10-K). Senator Hawley's letter (2026-03-23) cites a per-score mortgage royalty of $10.00 for 2026 ([letter](https://www.hawley.senate.gov/wp-content/uploads/2026/03/2026-03-23-Hawley-Oversight-Letter-to-FTC.pdf)); not checked against a FICO filing.

## Build sheet (judgment; inputs fixed in `model.json` before the first run)
| Scenario | Chance | Revenue growth y1 / y3 | FCF margin y3 | EV/FCF y3 | Share change a year | Arithmetic and reason |
|---|---|---|---|---|---|---|
| Bad | 25% | -14% / +3% | 32% | 12x | -2% | Single grid lets lenders switch; FICO cuts mortgage price ~45% and loses share: mortgage revenue -$370M to -$450M (ESTIMATE from $826M), Software +6%: 2,534.9 - 410 + 53 ≈ 2,178, -14%. Lost revenue at ~90% margin: FCF ≈ 1,018 - 410 × 0.9 × 0.76 ≈ 738 on 2,178 = 34%, a little lower in year 3 with legal and lobbying costs = 32%. Market pays 12x for a contested toll road with 4x leverage |
| Weak | 30% | -6% / +5% | 36% | 16x | -3% | Bespoke programs cut the effective mortgage price ~20-25%; volumes flat; Software +8% |
| Expected | 33% | +6% / +9% | 40% | 20x | -3.5% | Price roughly held through 2027 programs, VantageScore takes a little volume; mortgage volumes recover slowly; Software ARR +14% (2026-09-30) carries growth; margin at today's 40.2% |
| Strong | 12% | +15% / +12% | 43% | 25x | -4% | Price rises stick, refinancing recovers, 10T and direct licensing widen the lead; multiple still far below the 2025 level (EV/FCF above 40x at $1,750) |
- **Multiples (judgment):** EV / FCF after stock pay with interest added back. Today 18.3x on a price that already embeds the FHFA decision.
- **Share change:** FY2026 diluted shares -6.4% on $3.0bn of debt-funded buybacks; the model assumes slower buybacks from kept cash (no new debt).
- **Cost of equity:** beta 1.0 (default, not measured), 10.06%. No premium.
- **Hand check (Bad, year 1):** revenue 2,534.9 × 0.86 = 2,180.0; margin interpolates from 40.2% toward 32% → 37.4% in year 1 → FCF ≈ 815; the engine's year-by-year rows give the rest.

## Eligibility and ethics (2026-12-20)
Not in `universe.never`: analytics software and credit scores; no gambling, lending, tobacco or weapons. Searches (web, one regulator per search):
| Search | Result |
|---|---|
| "Fair Isaac Corporation SEC enforcement action settlement" | No SEC action found. A 2009 securities class action was dismissed with no payment by FICO (older 10-Q) |
| "Fair Isaac FICO CFPB consent order" | No CFPB action against FICO found; results are CFPB orders against Experian (2017, deceptive consumer-score marketing) and Equifax (2025), not FICO |
| "Fair Isaac FTC complaint deceptive" | No FTC action found. Senator Hawley asked the FTC to investigate FICO's pricing (letter 2026-03-23): a request, not a finding |
| "Fair Isaac attorney general settlement FICO score" | No AG settlement. **Florida AG civil investigative demand (2026-07-01)** under the Florida Antitrust Act on pricing and licensing ([PYMNTS](https://www.pymnts.com/cpi-posts/florida-opens-antitrust-probe-into-fico-over-credit-scoring-market-practices/), [GCR](https://globalcompetitionreview.com/gcr-usa/article/florida-ag-launches-fico-probe-demanding-nonpublic-data)): an open investigation |
| "FICO Department of Justice antitrust investigation credit scores 2026" | DOJ Antitrust Division civil investigation opened 2020-03-13 ([FICO statement](https://marketplace.fico.com/blogs/fico-statement-regarding-antitrust-investigation)); no 2026 DOJ action found. Hawley letters to DOJ (2024, 2025) |
| Private antitrust class actions (N.D. Illinois) | $65M term sheet 2026-09-29, no admission of wrongdoing, subject to court approval ([summary](https://openclassactions.com/news/fico-65-million-antitrust-settlement-term-sheet.php); release) |
**Conclusion:** no regulator finding of deceptive practice in the last 3 years. The open matters are antitrust (pricing power), not deception, so no `hold_reason`. If the Florida AG or the FTC makes a finding framed as deception, re-check.

## Levers tested after the first run (rule 69; model unchanged)
Card: 36% at correlation 0.6; 28% at 0 and 40% at 1, the verdict holds. Each lever alone, `python3 -m engine` on a scratch copy of `model.json`:
| Lever | Median fair value | Chance worth more than $633.16 |
|---|---|---|
| Model as filed | $498.46 | 36% |
| Every year-3 multiple -20% | $375.61 | 23% (OVERVALUED) |
| Every year-3 multiple +20% | $621.40 | 49% |
| Beta 1.3 (cost of equity 11.56%; interest adjustment left at 10.06%) | $477.43 | 34% |
| Bad 15%, Expected 43% | $585.02 | 44% |
| Bad 35%, Expected 23% | $415.68 | 29% |
None reaches UNDERVALUED (75%). The year-3 multiple drives fair value most (rank correlation +0.89), then year-1 growth (+0.83): both stand in for the one unknown, the calendar-2027 mortgage price.

## Changes after the first run
None. Process note: the build sheet was fixed in `model.json` before the first run, but this file was written after it (see the 2026-12-20 lessons entry).
