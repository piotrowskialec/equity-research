# GRBK (Green Brick Partners, Inc.): sources and build sheet

*Written 2026-12-28 (market date 2026-12-25, a holiday; last session 2026-12-24) by the scheduled daily run. Research only, not advice. Model type `growth` on **5-year normalized owner FCF**: a homebuilder is a cyclical (rule 57; `master.csv` asked for "cyclical, on 5-year normalized owner FCF, never peak margins"). This file was written to disk before any engine run.*

Latest annual: FY2025 10-K/A [0001628280-26-033478](https://www.sec.gov/Archives/edgar/data/1373670/000162828026033478/grbk-20251231.htm) (filed 2026-05-11, restated; original 10-K 0001628280-26-011798, 2026-02-25). Latest quarter: Q3 2026 10-Q [0001628280-26-067949](https://www.sec.gov/Archives/edgar/data/1373670/000162828026067949/grbk-20260930.htm) (2026-10-28) and release 8-K [0001628280-26-067938](https://www.sec.gov/Archives/edgar/data/1373670/000162828026067938/a2q32026ex99earningsrelease.htm). Statement figures from MetricDuck `get_financials` / `get_xbrl_facts` `raw_data` and the release tables (`get_filing_section`).

## Filings since the 10-K (2026-12-17 lesson)
| Filed | Form | Accession | What | In the model? |
|---|---|---|---|---|
| 2026-04-29 | 8-K 4.02 | 0001628280-26-028345 | Non-reliance: closing-cost incentives (incl. rate buy-downs) were booked as cost, not as a cut to revenue (ASC 606). FY2023-25 revenue restated down; per the company, gross profit, net income, EPS, cash flow and equity unchanged ([8-K](https://www.sec.gov/Archives/edgar/data/0001373670/000162828026028345/grbk-20260429.htm)) | Yes: restated revenue used for FY2023-25; FY2021-22 are as first filed (incentives were small then, so the margin is a little understated in those years) |
| 2026-05-11 | 10-K/A | 0001628280-26-033478 | Restated FY2025; **material weakness** in internal control (risk assessment missed that an "immaterial" ASC 606 conclusion had become material). RSM changed its ICFR opinion to adverse | Read; governance flag, no financial input |
| 2026-06-11, 07-30, 08-27, 10-26 | 8-K 5.02 (x4) | -042500, -050835, -059193, -067320 | Officer and director changes | **Not read this run** (open follow-up) |
| 2026-12-17 | 8-K 1.01 / 2.03 | 0001628280-26-080060 | Credit agreement amendment 2026-12-11: revolver to $350M, new $90M 5-year term loan used to repay revolver borrowings, maturity 2031-12-11 | Yes: refinancing only, net debt unchanged |
`list_filings` (1 year) checked 2026-12-28; nothing after 2026-12-17.

## What the company is
Third-largest homebuilder in Dallas-Fort Worth; Texas ("Central") plus Atlanta (50% of The Providence Group) and Port St. Lucie, Florida (80% of GHO Homes); owns most of its land and develops its own lots; mortgage, title and insurance arms (Q3 release).

| Q3 2026 vs Q3 2025 (release) | Value |
|---|---|
| Deliveries | 978 (+2.6%) |
| Average sales price delivered | $446.7K (-12.1%) |
| Homebuilding gross margin | 28.0% (32.1%) |
| Net new orders | 926 (+3.1%); order ASP $463.2K (-4.1%) |
| Incentives on new orders | "elevated at 11%" (management, call/release: a claim) |
| Backlog | 629 homes, $379.3M (-17.0%) |
| Cancellation rate | 8.2% (6.7%) |
| Lots owned | 40,869 (+11.4% y/y); 79.5% of lots owned or controlled are owned |
| Net income to GRBK | $59.2M ($77.9M) |
| Book value per share | $46.10 (+14%) |

Lots owned ÷ deliveries (2,933 in 9 months ≈ 3,900 a year, ESTIMATE): **about 10 years of lots**. That is why FCF trails net income: cash goes into land and development.

Market backdrop (secondary sources, comparison only): NAHB builder sentiment fell to 24 in December 2026, a 15-year low ([Kitco/Reuters, 2026-12-16](https://www.kitco.com/news/off-the-wire/2026-12-16/us-homebuilder-sentiment-falls-15-year-low-december); [CNBC](https://www.cnbc.com/2026/12/16/homebuilders-warn-frozen-housing-market-could-impact-2027-economy.html)); 30-year mortgage rates above 7% since September (secondary, not verified).

## Price history (rule 10)
Massive weekly bars 2024-12-22..2026-12-21 (plan gives 2 years): high **$80.59** close (week of 2026-02-08; intraweek high $83.18 week of 2026-06-21), low **$48.78** close (week of 2026-12-14), **$49.00** on 2026-12-24 (Massive grouped bar, `watchlist/prices/2026-12-24.csv`): **-39% from the high close**.
| Window | Move | Reported cause |
|---|---|---|
| 2026-11-22 → 2026-12-21 (about 20 sessions) | $60.45 → $49.00 (weekly closes), **-19%** | No company filing in the window except the 2026-12-17 refinancing. Sector: builder sentiment at a 15-year low and mortgage rates above 7% (above). No company-specific cause found; **not enough evidence** beyond the sector |
| 2026-06-21 → 2026-12-21 | $80.24 → $49.00, -39% | Q2 and Q3 results: ASP -12%, gross margin -410 bps, backlog value -17% (release) |
5-year history before 2024-12 not pulled this run (MetricDuck windows; open follow-up). The Bad case below (year-3 value about -60% from today before discounting) is deeper than the 2-year fall.

## Beta
104 weekly returns GRBK vs SPY, 2024-12-22..2026-12-21 (Massive `/v2/aggs/ticker/{T}/range/1/week`): **raw beta 0.61, correlation 0.29**, Blume 0.74. The fit is loose (correlation 0.29) and a homebuilder is a rate-sensitive cyclical, so the model keeps the **default 1.0** rather than lower the hurdle (judgment; open user question 10 on the beta method). Cost of equity 5.06% + 1.0 × 5.0% = **10.06%**. Levers 0.74 and 1.3 tested after the first run.

## Inputs (filed figures)
| Input | Value | Source |
|---|---|---|
| Price | **$49.00** (2026-12-24 close) | Massive grouped daily bar; `/prev` bar the same |
| Shares | **43.204M** diluted weighted, Q3 2026 (42,743,015 outstanding at 2026-09-30) | release income statement; balance sheet |
| Homebuilding debt | **$304.661M** (lines of credit 103.071 + senior notes 187.219 + notes payable 14.371) | release non-GAAP table, balance sheet |
| Homebuilding cash | **$90.277M** (total cash 99.970 less the mortgage company's) | release non-GAAP table |
| Mortgage company | warehouse lines $33.355M against mortgage loans held for sale $33.143M: left out of both sides | balance sheet |
| Preferred stock | 2,000 shares of 5.75% Series A, **$50.0M** liquidation preference ($25,000 a share; carried at $47.603M); dividends **$2.875M** a year | 8-K 0001628280-26-028354; balance sheet |
| net_debt_mn | **264.38** = 304.661 − 90.277 + 50.0 | |
| Left out (conservative) | Investments in unconsolidated entities $86.862M; restricted cash $25.615M | balance sheet |
| Noncontrolling interests | redeemable NCI $56.307M + NCI $18.829M. Handled by taking only GRBK's share of FCF (below), not added to net debt | balance sheet |
| Common dividend | none (the "dividends paid" in MetricDuck, $2.875M, is the preferred dividend) | cash flow statement; 8-K above |
| Buybacks | $83.8M FY2025; $34.5M in 9 months 2026 (17.9 in Q3) | cash flow statement |
| Tax rate | 21.3% 9M 2026 (55.683 / 261.715) | release income statement |
| Interest | capitalized into inventory, so reported interest expense is 0; cash interest is inside operating cash flow | income statement |

### Owner FCF history ($M)
Owner FCF = (OCF − capex) × GRBK's share of net income (1 − NCI ÷ total net income) − stock pay − preferred dividends paid.
| FY | Revenue | OCF − capex | NCI share | Stock pay | Pref. div. | Owner FCF | Margin | Net margin (to GRBK) |
|---|---|---|---|---|---|---|---|---|
| 2020 | 976.02 | 32.23 | 3.48% | 2.10 | 0 | 29.01 | 2.97% | 11.65% |
| 2021 | 1,402.88 | -94.41 | 6.93% | 3.08 | 0 | -90.94 | -6.48% | 13.56% |
| 2022 | 1,757.79 | 88.67 | 7.04% | 3.48 | 2.81 | 76.14 | 4.33% | 16.61% |
| 2023 | 1,749.31 | 205.54 | 7.19% | 6.75 | 2.88 | 181.13 | 10.35% | 16.27% |
| 2024 | 2,061.48 | 21.55 | 8.53% | 8.40 | 2.88 | 8.43 | 0.41% | 18.51% |
| 2025 | 2,039.99 | 208.45 | 8.82% | 12.32 | 2.88 | 174.87 | 8.57% | 15.35% |
| TTM to 2026-09-30 | 1,925.76 | 69.94 | 6.91% | 9.41 | 2.88 | 52.82 | 2.74% | 14.16% |
NCI net income: FY2020 4.104, 2021 14.171, 2022 22.097, 2023 22.049, 2024 35.572, 2025 30.286, 9M 2026 11.757 (`get_xbrl_facts` NetIncomeLossAttributableToNoncontrollingInterest, as filed). TTM pieces: Q4 2025 + Q1-Q3 2026 from `get_financials` quarterly `raw_data`; NI to GRBK TTM 272.64 = 194.275 + (313.225 − 234.860).

Owner FCF has been 24% of net income over FY2021-25 (349.63 ÷ 1,461.54): the rest went into land and homes under construction (inventory change FY2021-25: −358.3, −217.6, −109.2, −403.3, −160.3).

## fcf0 (ESTIMATE: normalized)
**$74.72M = 3.880% × TTM revenue $1,925.76M**, where 3.880% = 5-year (FY2021-25) owner FCF 349.63 ÷ revenue 9,011.45. The 6-year average incl. FY2020 is 3.791%.
EV today: 49.00 × 43.204 + 264.38 = **$2,381.4M**; EV / fcf0 **31.9x**. For comparison on another basis: price / TTM EPS to GRBK (272.64 ÷ 43.204 = $6.31) = **7.8x**; price / book $46.10 = **1.06x**. The gap between the two (31.9x FCF vs 7.8x earnings) is land investment: the FCF model values only the cash that comes out, not the lots that pile up.

## Build sheet (judgment; inputs fixed in `model.json` before the first run)
Year 1 = 2027, year 3 = 2029. Margins are **owner FCF** margins; each is set as (net margin to GRBK) × (cash conversion: how much of earnings is not reinvested in land), because a builder that slows land buying turns earnings into cash. Multiples are EV / owner FCF, the same basis as fcf0 (rule 22). Discounted at 10.06%.
| Scenario | Chance | Revenue growth y1 / y3 | FCF margin y3 | EV/FCF y3 | Share change a year | Arithmetic and reason |
|---|---|---|---|---|---|---|
| Bad | 25% | -15% / -5% | 6% | 10x | 0% | Housing recession: 2027 1,637 (ASP and volume both fall; backlog value already -17%), 2028 -10% → 1,473, 2029 -5% → 1,400, the FY2021 level. Net margin ~6% (gross margin from 28% to the low 20s, land impairments) with land buying cut so conversion ~100% → 6%. 10x FCF ≈ 10x trough earnings; year-3 equity is roughly 0.4x today's book. Buybacks stop |
| Weak | 25% | -8% / 0% | 6% | 12x | -0.5% | 2027 1,772, 2028 -4% → 1,701, 2029 flat. Net margin ~11%, conversion ~55% (land development continues on the 40,869 owned lots) → 6% |
| Expected | 35% | -3% / +6% | 6.5% | 15x | -1.5% | 2027 1,868 (backlog -17% and ASP -12% vs units +3%), 2028 +1.5% → 1,896, 2029 +6% → 2,010, just under FY2024-25. Net margin ~13% (below the 15-19% of FY2022-25 because incentives stay high), conversion 50% (FY2023 and FY2025 were 62% and 56%; the 5-year 24% includes the 2021 and 2024 land surges) → 6.5%. 15x FCF at 50% conversion ≈ 7.5x earnings, about today's 7.8x. Buybacks at about the FY2025 pace (-2.2% of shares) less a little |
| Strong | 15% | +3% / +10% | 9% | 18x | -2% | Rates fall and Texas demand recovers: 2027 1,984, 2028 +6.5% → 2,113, 2029 +10% → 2,324 (above the FY2024 peak). Net margin 15% (FY2025 level), conversion 60% → 9%. 18x ≈ 11x earnings, the top of a builder's normal range |
- **Chances (judgment):** Bad 25% because builder sentiment is at a 15-year low and GRBK's backlog value is falling; not higher because GRBK has low debt (net homebuilding debt to capital 9.6%) and owns its lots, so it can stop spending.
- **Cost of equity:** beta 1.0 (default), 10.06%.
- **Hand check (Expected, year 1):** revenue 1,925.76 × 0.97 = 1,868.0; margin 3.880% + (6.5% − 3.880%) / 3 = 4.753% → FCF ≈ 88.8.
- **Known bias of this method:** owned land beyond what 3 years of building needs (about 10 years of lots today) gets no value except through the year-3 FCF. A book-value check is reported after the first run.

## Eligibility and ethics (2026-12-28)
Not in `universe.never`: homebuilder with mortgage, title and insurance arms; no gambling, payday or pawn lending, tobacco or weapons. A captive mortgage lender for its own homebuyers (average FICO 734, Q3 release) is not predatory lending. Searches (web, one regulator each, rule 41):
| Search | Result |
|---|---|
| SEC: "Green Brick Partners" SEC enforcement action OR settlement OR penalty | None found (only company filings; a 2015 private settlement with a departing executive) |
| SEC/class action: Green Brick restatement SEC investigation class action | None found. The restatement is described by the company and the 8-K only |
| FTC: "Green Brick" OR "Trophy Signature Homes" FTC deceptive | None found (other builders' cases only) |
| CFPB: "Green Brick Mortgage" OR "GRBK Mortgage" CFPB consent order | None found |
| Texas AG: "Trophy Signature Homes" OR "Green Brick Partners" deceptive trade practices | None found (results are Colony Ridge, another developer) |
| Georgia AG: "The Providence Group" consumer protection | None found |
| Florida AG: "GHO Homes" complaint OR settlement | None found |
| 10-K/A Item 3 Legal Proceedings | "various claims and litigation arising in the ordinary course of business"; nothing material |
**Conclusion:** no regulator finding of deceptive practice found; no `hold_reason`. Not searched: HUD, state mortgage regulators (Texas SML), state insurance departments (rule 40 asks for the industry's own regulator for financial arms: **open follow-up**; the mortgage arm earned $15.6M of operating income in 9 months, about 6% of pre-tax income). The 2026 restatement and adverse ICFR opinion are a governance flag, not a regulator finding.

## Comparison only (never an input)
Yahoo snapshot (date unclear): trailing P/E 10.27, forward 12.92 (via web search; stale).

## Levers tested after the first run (rule 69; model unchanged)
Card: **OVERVALUED, 14%** at correlation 0.6; 3% at 0 and 20% at 1, so the verdict holds. Each lever alone, `engine.run` on a scratch copy of `model.json`:
| Lever | Median fair value | Chance worth more than $49.00 |
|---|---|---|
| Model as filed | $27.16 | 14% |
| Beta 0.74 (measured, Blume) | $28.15 | 15% |
| Beta 1.3 | $26.08 | 12% |
| fcf0 on the 6-year margin 3.791% | $27.13 | 14% |
| Every year-3 multiple +20% | $32.57 | 23% |
| Every year-3 multiple -20% | $21.76 | 6% |
| Bad 15%, Expected 45% | $30.21 | 17% |
| Every year-3 margin +3 points | $41.81 | 36% (FAIRLY VALUED) |
| **Cash conversion 100%** (year-3 FCF margin = net margin: 6 / 11 / 13 / 15%) | $51.53 | 53% (FAIRLY VALUED) |
| Beta 0.74 + Bad 15%/Expected 45% + multiples +20% + margins +3 points together | $56.84 | 64% (FAIRLY VALUED) |
No lever, and not all the generous ones together, reaches UNDERVALUED (75%). The year-3 multiple drives fair value most (rank correlation +0.87), then year-1 growth (+0.79).

**Book-value cross-check (comparison only, not an input):** book value is $46.10 a share (Q3 release), the price is 1.06x book, and the FCF model's median ($27.16) is 0.59x book. The gap is the method's known bias (above): it pays only for cash that comes out by year 3, and GRBK holds about 10 years of lots. **The price needs GRBK to turn almost all of its earnings into cash by 2029** (the conversion-100% lever lands at $51.53, about the price), i.e. to stop growing its land bank, or the market to keep paying ~1x book for land that is not yet earning. **Weakest input: the year-3 FCF margin (cash conversion)**, which depends on a land-spending choice management has not guided; a filing cannot measure it.

## Changes after the first run
None.
