# JKHY sources (Jack Henry & Associates, Inc.), collected 2026-12-08

Market date 2026-12-07 (Monday; run on Tuesday 2026-12-08 before the open). Every number carries its source. Estimates are labelled. Research only, not advice.

## What the company is
Core processing, digital banking and payments technology for US community banks and credit unions. Segments FY2026 (10-K): Payments $936.0M, Core $768.5M, Complementary $752.2M, Corporate & Other $87.7M. Revenue is mostly recurring: Q1 FY2027 cloud plus processing ("key revenue") 73.3% of revenue (Q1 FY2027 release). Fiscal year ends June 30.

## Price and recent move (rule 10)
| Date | Close | Source |
|---|---|---|
| 2026-10-01 | $143.79 | MetricDuck get_stock_price (IEX) |
| 2026-11-03 | $161.45 | same |
| 2026-11-04 | $179.05 (+10.9% in one day, after the Q1 FY2027 release on 2026-11-03) | same |
| 2026-12-07 | $173.565 (MetricDuck/IEX); **$173.63** (Massive grouped bar, `watchlist/prices/2026-12-07.csv`, used in the model) | both |

The +20.7% since 2026-10-01 is the Q1 beat (GAAP revenue +8.8%, operating income +12.5%) and the raised FY2027 guide. 20-day move (2026-11-06 $173.26 to 2026-12-07): flat. 52-week range $123.42-$192.61 (MetricDuck overview).

## Inputs (filed figures)
| Item | Value | Source |
|---|---|---|
| Revenue FY2026 | $2,544.339M | 10-K FY2026 [0000779152-26-000067](https://www.sec.gov/Archives/edgar/data/779152/000077915226000067/jkhy-20260630.htm) |
| Revenue Q1 FY2026 / Q1 FY2027 | $644.738M / $701.547M | Q1 FY2027 release 8-K [0000779152-26-000095](https://www.sec.gov/Archives/edgar/data/779152/000077915226000095/jkhy-20261103.htm) |
| **revenue0_mn (TTM to 2026-09-30)** | **2,601.148 = 2,544.339 - 644.738 + 701.547** | computed |
| Cash | $25.356M | 10-Q Q1 FY2027 [0000779152-26-000098](https://www.sec.gov/Archives/edgar/data/779152/000077915226000098/jkhy-20260930.htm) |
| Debt (revolver, long-term) | $85.000M | same |
| **net_debt_mn** | **59.644 = 85.000 - 25.356** | computed. Buybacks after 2026-09-30 not yet filed (Q2 10-Q due ~Feb 2027): not adjusted |
| **shares_mn** | **69.618713** (balance sheet 2026-09-30) | 10-Q Q1 FY2027; diluted weighted Q1 70.262M. Dilution from awards is inside `share_change` (net) |
| Dividend | $0.61 a quarter ($2.44 a year); dividends paid TTM $171.03M | Q1 FY2027 cash flow; MetricDuck overview |
| Stock pay (quarterly) | Q1 FY26 6.317, Q2 8.438, Q3 8.196, Q4 9.509, Q1 FY27 4.914 ($M) | MetricDuck get_metric_history stock_comp (10-Q/10-K) |
| Buybacks | FY2026 $448.17M; Q1 FY2027 $70.90M; share count -3.81% a year | 10-K FY2026; 10-Q Q1 FY2027; MetricDuck overview |

### Free cash flow, the company's own definition (rule 12)
Jack Henry capitalizes software development (about $184M in FY2026), which sits in investing cash flow. The headline FCF in data feeds (OCF - capex, $717M TTM) leaves it out; the company's own FCF takes it out. Owner FCF here = company FCF - proceeds from asset sales - stock pay.

| Year | Company FCF | Proceeds from asset sales | Stock pay | Owner FCF $M | % of revenue | Source |
|---|---|---|---|---|---|---|
| FY2024 | 336.522 | 0.904 | 28.873 | 306.75 | 13.85% | FY2025 release 8-K [0000779152-25-000053](https://www.sec.gov/Archives/edgar/data/779152/000077915225000053/0000779152-25-000053-index.htm) |
| FY2025 | 410.341 | 0.003 | 28.392 | 381.95 | 16.08% | same |
| FY2026 | 539.333 | 32.827 | 32.460 | 474.05 | 18.63% | FY2026 release 8-K [0000779152-26-000057](https://www.sec.gov/Archives/edgar/data/779152/000077915226000057/jkhy-20260818.htm) |
| TTM to 2026-09-30 | 552.788 = 539.333 - 69.477 + 82.932 | 25.348 = 32.827 - 7.479 + 0 | 31.057 = 32.460 - 6.317 + 4.914 | 496.38 | 19.08% | FY2026 and Q1 FY2027 releases (FCF reconciliation tables) |

FY2026 company FCF lines: OCF 761.960, capital expenditures -67.103, internal-use software -4.108, proceeds +32.827, capitalized software -184.243. Q1 FY2027: OCF 161.253, capex -26.960, internal-use software -1.577, capitalized software -49.784, FCF 82.932 (Q1 FY2026: 69.477, with 7.479 of proceeds).

## fcf0 (ESTIMATE)
| Step | $M | Basis |
|---|---|---|
| Owner FCF TTM | 496.38 | above |
| less deconversion income above the FY2027 guide, after tax | -11.67 = (38.10 - 23) x (1 - 22.7%) | Deconversion fees (paid when a bank client is acquired and leaves) were about $38.1M of operating income TTM (**ESTIMATE**: FY2026 guide-table revenue 43 - costs 13 = 30, less Q1 FY2026 7.101, plus Q1 FY2027 15.199); the FY2027 guide is 30 - 7 = 23. Tax rate 22.7% = TTM average effective rate (Q1 FY2027 release, ROIC table). They recur every year but are lumpy, so the guide level is kept, not zero |
| **fcf0** | **484.71 (18.63% of revenue)** | |

- No interest strip: the company has net debt, not net cash.
- EV / fcf0 at $173.63: (173.63 x 69.619 + 59.64) / 484.71 = **25.0x**. Same basis cross-check: TTM P/E 23.3x (MetricDuck); FCF conversion of net income 100.7% in FY2026 (company).
- Headline-basis multiples are not comparable (rule 22): MetricDuck EV/FCF 16.9x uses FCF before capitalized software. Its 5-year P/E history (median 31.6x, p25 28.1x, p75 33.9x) is the nearest like-for-like history, since owner FCF tracked net income in FY2026.
- Dividend $2.44 x 69.619M = $169.9M = 35% of fcf0, so `dividend_payout_of_fcf` 0.35.

## Growth
- GAAP revenue growth: FY2023 +6.9%, FY2024 +6.6%, FY2025 +7.2%, FY2026 +7.1% (10-Ks via MetricDuck). Q1 FY2027 +8.8% GAAP, +7.2% adjusted (ex deconversions and the acquisition).
- FY2027 guide (management claim, 2026-11-03 release): GAAP revenue $2,698-2,718M (+6.0-6.8%), adjusted revenue +6.6-7.4%, GAAP operating margin 24.7-24.9%, GAAP EPS $7.47-7.51.
- Mix: cloud +11.3% and processing +10.7% in Q1 FY2027; non-key revenue (licences, hardware, implementation) +3.3%.
- Goodwill flat at $827.74M across FY2026 and Q1 FY2027 (10-Q). A small acquisition contributed $1.451M of Q1 revenue (release): growth is organic.
- Risk to the base: bank consolidation removes clients (that is where deconversion fees come from); larger core competitors and new cloud cores compete for the same community banks. Not quantified here: not enough evidence.

## Build sheet (judgment, written before the first run; inputs frozen after it)
Year-3 value = owner FCF margin x revenue x EV/owner-FCF multiple, plus kept cash, plus dividends (35% of FCF). Base revenue $2,601.1M, base margin 18.63%, starting multiple 25.0x.

| Scenario | Chance | Growth y1 / y3 | Year-3 revenue | Margin y3 | Year-3 FCF | Multiple | Shares a year | Why |
|---|---|---|---|---|---|---|---|---|
| Bad | 20% | +4% / +3% | ~2,790 | 15.0% | ~419 | 17x | -1.0% | Bank M&A and competitive losses push growth below every year since FY2022; capitalized software and cloud migration costs bring the margin back between FY2024 (13.9%) and FY2025 (16.1%). 17x = fintech de-rating to a market multiple, about 40% below the 5-year P/E median. |
| Weak | 30% | +5.5% / +5% | ~3,045 | 17.0% | ~518 | 21x | -1.5% | Growth a point below the guide; margin between FY2025 and FY2026. Multiple below today's 25x. |
| Expected | 35% | +6.5% / +6.5% | ~3,142 | 19.0% | ~597 | 24x | -2.0% | Guide-level growth held (four years of 6.6-7.2%); margin a little above TTM as capitalized software grows slower than revenue (FY2024-TTM trend). Multiple near today's 25x, below the 5-year P/E p25 (28.1x). Buybacks at about half the FY2026 pace. |
| Strong | 15% | +7.5% / +8% | ~3,251 | 20.5% | ~666 | 28x | -2.5% | Cloud and payments mix lifts growth; margin keeps rising at the FY2025-26 pace, then slows. 28x = the 5-year P/E p25. |

Cost of equity 10.06% = 5.06% + 1.0 x 5% (house defaults; beta not measured). No adjustments, no contingent costs.

## Eligibility and ethics (2026-12-08)
Industry: bank and credit-union technology, not in any excluded category. Not in `never_tickers`.

| Search (one regulator per search, rule 41) | Result |
|---|---|
| CFPB (web, "Jack Henry & Associates CFPB consent order OR enforcement action") | None naming Jack Henry. Results were CFPB actions against other processors (ACI Worldwide 2023) |
| FTC (web) | None. Only a private 401(k) fee class action ($1.6M settlement, final approval Feb 2026, company denies wrongdoing): private ERISA suit, not a regulator, not deception |
| SEC (web) | Settled administrative proceeding 2016-12-21 (File No. 3-17742): revenue recognition misstatements FY2013-2014, $780,000 penalty. Outside the 3-year window (about 10 years old). Not an exclusion |
| State attorneys general (web) | None found |
| Primary regulators of a bank service provider: OCC, FDIC, Federal Reserve (rule 40; web) | Only the 2013 formal agreement on disaster recovery after Hurricane Sandy (OCC [EA 2013-181](https://occ.gov/static/enforcement-actions/ea2013-181.pdf)), terminated 2016-03-29 ([Federal Reserve](https://www.federalreserve.gov/newsevents/press/enforcement/20160426a.htm)). Nothing in 2024-2026 found |
| 10-Q Q1 FY2027 legal proceedings | "Various routine legal proceedings"; none material |
| 10-Q Q1 FY2027 commitments note (lessons 2026-12-07: read it, not only legal proceedings) | Only the $1.0B revolver ($85M drawn, covenants met) and an expired $50M line. No regulator matter |

Classification: no regulator finding of deceptive practice in the last 3 years. Eligible. Limit: web search, not a full database pull of each regulator's enforcement list.

## Levers tested after the first run (rule 69; model unchanged)
First run 2026-12-08 (2026-12-07 close): **FAIRLY VALUED, 28% chance worth more than $173.63, median fair value $148.63**, 80% range $102.64-$203.91. At correlation 0 it is 19% (OVERVALUED), at 1 it is 31%: the verdict rests on the correlation judgment. Each lever alone, same seed:

| Lever | Chance | Verdict |
|---|---|---|
| Every year-3 multiple +4x (Expected 28x = 5-year P/E p25) | 49.4% | FAIRLY VALUED |
| Every year-3 margin +1.5 points | 38.6% | FAIRLY VALUED |
| Upside weight (Bad 10%, Weak 30%, Expected 35%, Strong 25%) | 38.7% | FAIRLY VALUED |
| Beta 0.8 instead of 1.0 (cost of equity 9.06%) | 31.7% | FAIRLY VALUED |
| No deconversion normalization (fcf0 496.38) | 28.2% | FAIRLY VALUED |

No single lever reaches 75%. Read: the price asks for roughly the Expected case (fair value $172.65 at 24x and a 19% margin). Only a return to the old 28x-34x multiples makes it cheap. Top driver: the year-3 multiple (+0.91). Weakest input: the multiple itself (judgment; owner-basis history exists only as P/E).

## Changes after the first run
| Date | Input | Old -> new | Why | Effect |
|---|---|---|---|---|
| | | | | |
