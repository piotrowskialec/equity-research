# QNST sources (QuinStreet, Inc.), collected 2026-12-15 (market date 2026-12-14)

Research only, not advice. Every figure from MetricDuck (SEC filings) or Massive (prices) unless marked ESTIMATE or JUDGMENT. Every input was computed in code (rule 59).

## Inputs

| Item | Value | Source |
|---|---|---|
| Close | $20.71 on 2026-12-14 | Massive grouped daily bar 2026-12-14 (`watchlist/prices/2026-12-14.csv`) |
| Shares | 57.293M (cover, 2026-10-31); 57.229M at 2026-09-30; diluted weighted 58.85M Q1 FY2027 | 10-Q [0001193125-26-451376](https://www.sec.gov/Archives/edgar/data/1117297/000119312526451376/qnst-20260930.htm) (`EntityCommonStockSharesOutstanding`) |
| Revenue TTM to 2026-09-30 | $1,424.511M = FY2026 $1,293.712M - Q1 FY2026 $285.853M + Q1 FY2027 $416.652M | 10-K [0001193125-26-367160](https://www.sec.gov/Archives/edgar/data/1117297/000119312526367160/qnst-20260630.htm); 10-Q 0001193125-26-451376 MD&A table |
| OCF TTM | $134.954M (Q2 FY26 21.623, Q3 36.932, Q4 53.147, Q1 FY27 23.252) | MetricDuck `get_financials` quarterly, raw_data |
| Investing TTM excluding the HomeBuddy purchase | -$11.413M = sum of investing (-117.438) + 106.025 (ESTIMATE: HomeBuddy cash paid $114.814M less cash acquired $8.789M, Q3 FY2026). Capex plus internal software development (Q1 FY2027: $0.155M + $2.793M) | MetricDuck quarterly cash flow; 10-Q Note 6; release 8-K [0001193125-26-447260](https://www.sec.gov/Archives/edgar/data/1117297/000119312526447260/qnst-20261104.htm) cash-flow table |
| FCF TTM (company definition: OCF less capex and internal software) | $123.541M | computed |
| Stock pay TTM | $39.207M (9.552, 8.490, 10.187, 10.978) | MetricDuck quarterly cash flow |
| FCF after stock pay | $84.334M | computed |
| Full-tax adjustment | -$9.774M (ESTIMATE) = 25% x pretax TTM $47.410M (operating income $53.931M less net interest $6.521M) - cash taxes paid FY2026 $2.078M | operating income from 10-K and 10-Q; `IncomeTaxesPaid` FY2026 $2.078M (10-K XBRL) |
| **fcf0 (owner FCF, full tax)** | **$74.56M** (5.23% of revenue) | computed |
| Why full tax | Valuation allowance released in Q2 FY2026; deferred tax assets for NOLs $20.277M and tax credits $19.531M at 2026-06-30 (CA R&D credits $15.2M still under allowance). At ~$12-20M a year of full-rate tax the federal shield is used up in about 1-2 years, inside the horizon | 10-K XBRL; 10-Q Note 9 |
| Cash | $141.512M at 2026-09-30 | 10-Q balance sheet |
| Debt | $70.0M credit facility | 10-Q |
| Acquisition liabilities | $81.202M = contingent and post-closing consideration current $25.814M + noncurrent $55.388M (HomeBuddy anniversary payments $75M nominal, $18.75M a year from 2027-01; AquaVida contingent $11.508M level 3) | 10-Q XBRL `BusinessCombinationContingentConsiderationLiability*` |
| GetTheReferral (closed 2026-10-01) | $8.0M = $4.0M cash at closing + $4.0M post-closing payments; earn-out up to $12.0M NOT included | 10-Q Note 14 |
| **Net debt** | **$17.69M** = 70 + 81.202 + 8 - 141.512 | computed |
| EV / owner FCF today | 16.15x (EV $1,204.2M) | computed |
| FY2027 outlook (management claim) | Revenue $1.5-1.6B (+20% at midpoint), adjusted EBITDA $155-165M (+42%); Q2 revenue $360-380M | release 8-K 0001193125-26-447260 |
| History (FCF after stock pay, company FCF basis, approx.) | FY2023 and FY2024 negative (OCF $11.8M and $12.0M vs stock pay $18.8M and $23.7M); FY2025 about 3.9% of revenue; TTM 5.9% before the tax fix | 10-Ks via MetricDuck annual |
| Concentration | One financial-services client 19% of Q1 FY2027 revenue (21% a year earlier); auto insurance is the largest end market | 10-Q MD&A |
| Inorganic growth | HomeBuddy (closed 2026-01-02, $179.7M purchase price, goodwill $134.4M). Q1 FY2027 growth of 46% includes it; HomeBuddy revenue not disclosed: organic growth is MISSING | 10-Q Note 6 |

## Beta
2-year weekly closes, Massive `/v2/aggs/ticker/{QNST,SPY}/range/1/week/2024-12-08/2026-12-14` (adjusted, 105 rows each, one table per ticker, sum of QNST closes 1,695.85, checked on disk): `coverage/QNST/bars_2y_weekly.csv`. Measured beta **0.93**, correlation 0.29 (104 weekly returns). Range $11.25-$24.10, largest weekly-close drawdown -53.3%. The window includes no recession and no auto-insurance budget cut. Beta 1.0 used (cost of equity 10.06%); 0.93 is a lever.

## Eligibility (searches 2026-12-15)
- Not gambling, lending, tobacco or weapons. QuinStreet is a marketer paid per click, lead or call; its financial-services clients include insurers and personal-loan lenders (AmOne). It is not a lender. Not enough evidence to call any client book predatory; noted, not held.
- Web search "QuinStreet FTC OR attorney general OR CFPB settlement deceptive": the 2012 multistate Assurance of Voluntary Compliance (GIBill.com, $2.5M, no admission) is outside the 3-year window. No FTC or CFPB action found.
- Web search "QuinStreet Modernize lawsuit regulator order telemarketing": **NY Department of State consent order 2025-C-052902** ([PDF](https://dos.ny.gov/system/files/documents/2026/08/modernize_consentorder_signed-0681926.pdf), text read with `pdftotext`): QuinStreet d/b/a Modernize settles "alleged violations of New York General Business Law §399z(5)", "unsolicited telemarketing sales calls to consumers who registered telephone numbers on the national do-not-call registry"; $110,000 civil penalty due 2026-08-27; "to resolve a disputed matter". The order does not call the conduct deceptive. Also a pending TCPA class action, Hudson v. QuinStreet (C.D. Cal. 2:26-cv-13447, filed 2026-11-18; secondary source, not verified on the docket).
- 10-Q Legal Proceedings: nothing material.
- **Result: `hold_reason`** (question for the user). A do-not-call finding is a consumer-protection settlement in the last 3 years, but the precedent of 2026-11-26 (rule 42) covers only claims-handling and data-protection findings.

## Build sheet (JUDGMENT, written before the first run)
Owner FCF margin today 5.2% of revenue at full tax. The business is cyclical and was FCF-negative after stock pay in FY2023-24, when auto insurers cut ad budgets after their loss ratios rose. Multiples are EV / owner FCF in year 3.

| Scenario | Chance | Revenue growth y1 -> y3 | Owner FCF margin y3 | EV/FCF y3 | Shares a year | Why |
|---|---|---|---|---|---|---|
| Bad | 25% | -15% -> -5% | 1.5% | 18x (on trough FCF) | +1% | A repeat of 2022-24: carriers cut budgets, or AI answers take search traffic; margin back near FY2023-24 levels. A high multiple because trough FCF is depressed. Chance 25%: it happened in 2 of the last 4 years |
| Weak | 25% | +8% -> 0% | 3.5% | 13x | 0% | Misses the FY2027 guide (+20%), growth stalls, margin near FY2025 |
| Expected | 35% | +17% -> +8% | 5.5% | 15x | 0% | Roughly the guide less HomeBuddy's half-year of bought revenue; margin about today's at full tax |
| Strong | 15% | +22% -> +14% | 7.0% | 18x | -1% | Beats the guide; adjusted EBITDA margin expands as management claims; buybacks |

## Changes after the first run
None.

## First run (2026-12-15) and levers
FAIRLY VALUED: $20.71 vs median fair value $17.10, 40% chance worth more, 80% range $5.45-$35.55. Correlation 0 / 1: 35% / 41% (holds). Top driver: year-3 owner FCF margin (rank correlation +0.94).
Levers (model restored after each; not adopted): measured beta 0.93: 40%; fcf0 without the full-tax fix ($84.33M): 40%; both: 41%. Nothing leaves FAIRLY VALUED. The weakest input is organic growth (HomeBuddy revenue not disclosed, MISSING), which sets how much of the +20% FY2027 guide is bought.
