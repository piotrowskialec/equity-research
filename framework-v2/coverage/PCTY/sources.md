# PCTY (Paylocity Holding Corporation): sources and build sheet

*Written 2026-12-25 (market date 2026-12-24, a half-day session; Friday 2026-12-25 is a market holiday) by the scheduled daily run. Research only, not advice. Model type `growth` (FCF after stock pay × year-3 EV/FCF). This file was written to disk before any engine run (2026-12-15 and 2026-12-20 lessons).*

Latest 10-Q: Q1 FY2027 (quarter to 2026-09-30), [0001591698-26-000153](https://www.sec.gov/Archives/edgar/data/1591698/000159169826000153/pcty-20260930.htm) (filed 2026-11-06). Q1 FY2027 release: 8-K [0001591698-26-000152](https://www.sec.gov/Archives/edgar/data/1591698/000159169826000152/pcty-20261105xex991.htm) (2026-11-05). Latest 10-K: FY2026 (year to 2026-06-30), [0001591698-26-000069](https://www.sec.gov/Archives/edgar/data/1591698/000159169826000069/pcty-20260630.htm) (filed 2026-08-05). Figures from MetricDuck `get_financials` / `get_earnings` `raw_data` and the release tables (`get_filing_section`, `earnings_full_text`).

**Fiscal year check (2026-12-24 lesson):** the fiscal year ends 2027-06-30, six months after the price date, with 3 months filed. Not the ADSK/NFLX case: fcf0 is the trailing 12 months to 2026-09-30; FY2027 guidance is used only for year-1 growth.

## Filings since the 10-K (2026-12-17 lesson: every one read or listed)
| Filed | Form | Accession | What | In the model? |
|---|---|---|---|---|
| 2026-08-21 | 8-K 5.02 | 0001591698-26-000127 | Officer/director change (136 words) | Not read (no financial term) |
| 2026-09-17 | 8-K 1.01 | [0001591698-26-000131](https://www.sec.gov/Archives/edgar/data/1591698/000159169826000131/pcty-20260917.htm) | Amended and restated revolving credit agreement | Yes: drawn balance in net debt ($131.25M at 2026-09-30) |
| 2026-10-22 | DEF 14A | 0001591698-26-000144 | Proxy | Not read |
| 2026-11-05 / 11-06 | 8-K 2.02 / 10-Q | 0001591698-26-000152 / -000153 | Q1 FY2027 | Yes |
| 2026-12-04 | 8-K 5.02, 5.07 | [0001591698-26-000187](https://www.sec.gov/Archives/edgar/data/1591698/000159169826000187/0001591698-26-000187-index.htm) | Equity plan: +1,230,000 shares authorized (2.4% of 52.307M outstanding) | Yes: stock pay is a cost in fcf0; the share-change judgment |
`list_recent_filings` for PCTY since 2026-12-23: none.

## What the company is
Cloud payroll, HR (HCM), finance and IT software for US employers (release "About"). Two revenue lines (release income statement, Q1 FY2027): recurring and other $424.47M (+12.0%) and **interest income on funds held for clients $27.20M** (Q1 FY2026: $29.31M), total $451.67M (+10.7%). Funds held for clients $2,888.6M against client fund obligations $2,899.3M at 2026-09-30: client money, not the company's. Changes in client fund obligations run through **financing**, not operating, cash flow (release cash flow statement: −$309.7M in Q1), so OCF is not inflated by the float (trap checked). The float's interest is real income but moves with short rates: TTM $117.85M, 6.5% of revenue, falling (TTM to 2025-09-30: $122.88M).

**Bought growth (rule 2):** goodwill $108.9M (FY2024) → $343.1M (FY2025) → $379.0M (FY2026) → $386.5M (2026-09-30) (MetricDuck balance sheet; release). The FY2025 jump is an acquisition in FY2025 (not read this run: name and revenue contribution `not yet checked`); Aidora Inc. (July 2026, $10.6M cash, release cash flow) is small. Q1 FY2027 growth of 10.7% laps both FY2025 deals, so organic growth is about **10-11% (ESTIMATE)**.

## Price history (rule 10)
MetricDuck `get_stock_price` 2025-06-24..2026-12-24 (IEX closes): high $190.41 (2025-07-29), **low $95.16 (2026-04-10)**, a **-50.0%** fall in 8.5 months; then back to $179.24 (2026-12-24, IEX). Massive grouped bar 2026-12-24: **$179.185** (`watchlist/prices/2026-12-24.csv`).
| Window | Move | Reported cause |
|---|---|---|
| 2025-07-29 → 2026-04-10 | $190.41 → $95.16, -50% | not checked this run |
| 2026-04-10 → 2026-10-22 | $95.16 → $177.79, +87% | not checked this run |
| Last 20 sessions | $179.33 (2026-11-25) → $179.185, **-0.1%** | under rule 10's 15% trigger |

## Inputs (filed figures)
| Input | Value | Source |
|---|---|---|
| Price | **$179.185** (2026-12-24 close) | Massive grouped daily bar |
| Shares | **53.721M** diluted weighted, Q1 FY2027 (52.307M outstanding at 2026-09-30) | release income statement and balance sheet |
| Debt | **$131.25M** revolving credit facility | release balance sheet |
| Cash | $194.523M (corporate; funds held for clients excluded) | release balance sheet |
| **Net debt** | **-$63.273M** (net cash) = 131.25 - 194.523 | computed |
| Revenue | FY2026 $1,771.326M (+11.0%); TTM to 2026-09-30 **$1,814.823M** = 1,771.326 + 451.669 - 408.172 | 10-K; release |
| FY2027 guidance (2026-11-05) | total revenue **$1,910-1,925M (~+8%)**, recurring $1,792-1,807M (~+9%); adjusted EBITDA $711.5-721.5M; ex float interest $593.5-603.5M. Q2: total $452.5-457.5M (~+9%) | release "Business Outlook" (a claim) |
| Company FCF (OCF - capitalized software - PP&E) | TTM **$416.734M** = OCF 526.486 - 74.292 - 35.460; FY2026 $427.8M | release reconciliation table |
| Stock pay | TTM **$144.065M** (FY2026 138.657 + Q1 FY2027 43.254 - Q1 FY2026 37.846); FY2025 142.82; FY2024 146.03 | MetricDuck `get_metric_history` TTM |
| Deferred income tax (cash flow add-back) | FY2023 13.540; FY2024 27.835; FY2025 -3.208; **FY2026 82.947**; Q1 FY2026 22.101; Q1 FY2027 2.655 → TTM **63.501** | MetricDuck cash flow `raw_data`; release |
| Tax law | "On July 4, 2025, the One Big Beautiful Bill Act ... included significant provisions such as accelerated tax deductions for qualified property and research expenditures" (10-K income tax note) | 10-K |
| Interest | Q1 FY2027 interest expense $1.242M; other income $0.378M; cash paid for interest $1.085M | release |
| Dividends | none | cash flow statement |
| Buybacks | Q1 FY2027 $152.5M (1.1M shares); $850.2M (5.7M shares) since May 2024; FY2026 $398.1M | release; MetricDuck cash flow |

## fcf0 (ESTIMATE, trailing 12 months to 2026-09-30)
**$220.696M (12.16% of revenue0 $1,814.823M)** =
- 416.734 company FCF (capitalized software counted as capex)
- − 144.065 stock pay
- − 50.779 deferred-tax add-back above its normal level (**ESTIMATE**: TTM 63.501 less the FY2023-FY2025 average 12.722). The FY2026 jump coincides with the Act's accelerated deductions for research expenditures and property; Q1 FY2027's 2.655 (vs 22.101 a year earlier) suggests the catch-up is mostly behind. Treated as one-off (rule 25: a tax shield running out). Kept as a lever.
- − 1.194 after-tax interest on corporate cash (other income 0.378 × 4 × (1 - 21%)); net cash is counted in net debt (rule 12). Interest paid on the revolver ($1.24M a quarter) is left in fcf0 and the debt is in net debt: a small double count against the company (ESTIMATE ~$3.9M a year after tax), not adjusted.
- EV / fcf0 today: (179.185 × 53.721 - 63.273) / 220.696 = 9,562.7 / 220.696 = **43.3x** (35.2x without the deferred-tax strip, fcf0 271.475, 14.96%).

## Build sheet (judgment; inputs fixed in `model.json` before the first run)
| Scenario | Chance | Revenue growth y1 / y3 | FCF margin y3 | EV/FCF y3 | Share change a year | Arithmetic and reason |
|---|---|---|---|---|---|---|
| Bad | 25% | +6% / +3% | 11% | 18x | -1.5% | Small-business hiring weakens and AI agents compress per-employee HCM pricing; rate cuts take float interest down (each 100 bp on ~$3.0bn of client funds is ~$30M, ESTIMATE, ~1.6% of revenue at near-full margin). Margin slips below today's 12.2% as the float shrinks. 18x is a low-growth payroll processor's multiple. Year-3 price ≈ $95-100 (hand check below), near the stock's real 2025-2026 low ($95.16): the -50% real fall is matched |
| Weak | 30% | +8% / +6% | 14% | 25x | -2% | Growth at the FY2027 guide (+8% total) then slowing; margin up ~0.6 pts a year as stock pay falls as a share of revenue (7.9% TTM) |
| Expected | 33% | +9% / +8% | 17% | 30x | -2.5% | Year 1 at the Q2 guide (+9%) and recurring revenue +9-12%; operating leverage (adjusted EBITDA ex float guided $598.5M = 33% of recurring revenue midpoint) lifts the after-stock-pay FCF margin ~1.6 pts a year; buybacks continue near the TTM pace (diluted shares 55.859M → 53.721M, -3.8%) but slower as the price is higher. Multiple well below today's 43x as growth stays near 8% |
| Strong | 12% | +11% / +10% | 20% | 36x | -3% | AI products lift ARPU and recurring growth stays at Q1's 12%; margin rises with it; multiple still below today's |
- **Multiples (judgment):** EV / FCF after stock pay, the same basis as fcf0 (rule 22). Today 43.3x (35.2x before the tax strip). No peer multiple is used (none sourced this run).
- **Cost of equity:** beta 1.0 (default, not measured), 10.06%. No premium.
- **Hand check (Bad, year 3):** revenue 1,814.8 × 1.06 × 1.045 × 1.03 ≈ 2,071; × 11% = 228; × 18 = 4,100 EV; plus ~3 years of kept FCF less buybacks (~+$300M, ESTIMATE) ≈ 4,460 equity / ~51.3M shares ≈ $87; discounted 1.1006³ = 1.333 → ≈ $65 today. The engine's rows give the exact figures.

## Eligibility and ethics (2026-12-25)
Not in `universe.never`: payroll and HR software; no gambling, lending, tobacco or weapons. Searches (web, one regulator per search; rules 24, 40, 41):
| Search | Result |
|---|---|
| SEC: "Paylocity SEC enforcement action settlement" | None found (a 2021 SEC books-and-records order against Paycom, a different company) |
| FTC: "Paylocity FTC complaint order deceptive" | None found; consumer complaints on BBB / ConsumerAffairs only (not findings) |
| CFPB: "Paylocity CFPB consumer financial protection bureau action" | None found |
| State AGs: "Paylocity attorney general settlement" | None found |
| Money-transmitter regulators (rule 40): "Paylocity money transmitter consent order ..." and "\"Paylocity\" Texas Department of Banking" | **Texas Department of Banking Consent Order No. 2025-026** ([order](https://www.dob.texas.gov/sites/default/files/files/Laws-Regulations/orders/2025-026.pdf); [press release 2025-12-11](https://www.dob.texas.gov/sites/default/files/files/news/press-releases/2025/12-11-25pr.pdf)), read in full (pdftotext): Paylocity "conducted money transmission by providing payroll processing services" without a Texas licence, violating Finance Code §§ 151.302 and 152.101; it had approached the Department itself in February 2024; **$318,750 administrative penalty**; must apply for a licence within 60 days. No admission. The findings are about licensing only: no statute on deception is cited and no finding says anyone was misled or lost money. Also **Idaho Department of Finance agreement and order (2020-12-08)**, unlicensed money transmission under the Idaho Money Transmitter Act ([order](https://www.finance.idaho.gov/wp-content/uploads/legal/administrative-actions/money-transmitter/enforcement-orders/documents/2020/5924-2020-12-08-Paylocity-Corporation-A&O.pdf)): outside the 3-year window and also licensing |
| Texas order 2026-008 (a payroll processor, found in the same search) | Respondent is Brotherhood Works, LLC, not Paylocity |
| Legal proceedings (10-Q Item 1) | "no claims or actions pending or threatened ... the ultimate disposition of which would have a material adverse effect" |
**Conclusion:** the Texas order is a regulator finding within 3 years, but of operating without a licence, not of deceptive practice: the order's findings and statutes are licensing provisions only. Classified as not deceptive (the decision text is read, rule 32; no deception element to weigh, unlike STC's escrow disclosure or KRT's "false documents"). No `hold_reason`; reported to the user for information. Limits: other states' money-transmitter registers were not searched one by one.

## Levers tested after the first run (rule 69; model unchanged)
Card: **26%** at correlation 0.6 (one point above OVERVALUED); **16% at 0 (OVERVALUED)** and 29% at 1: the verdict rests on the correlation judgment. Each lever alone, `python3 -m engine` on a scratch copy of `model.json`:
| Lever | Median fair value | Chance worth more than $179.185 |
|---|---|---|
| Model as filed | $135.00 | 26% |
| Every year-3 multiple -20% (rule 14) | $109.88 | 11% (OVERVALUED) |
| Every year-3 multiple +20% | $159.98 | 40% |
| Beta 1.3 (cost of equity 11.56%) | $129.63 | 23% (OVERVALUED) |
| Bad 15%, Expected 43% | $150.23 | 32% |
| Bad 35%, Expected 23% | $119.76 | 20% (OVERVALUED) |
| fcf0 without the deferred-tax strip (271.475, 14.96%) | $135.93 | 27% |
| All generous at once: no strip, multiples +20%, margins +3 pts, beta 0.8 | $198.53 | 59% |
None reaches UNDERVALUED (75%); four single levers reach OVERVALUED. The deferred-tax strip barely matters (year-3 margins are set by scenario, not carried from fcf0). The year-3 multiple drives fair value most (rank correlation +0.88), then the year-3 margin (+0.87). The weakest input is the multiple: today's 43x after stock pay prices a margin path that no filing guarantees, and no peer multiple was sourced this run.

## Changes after the first run
None.
