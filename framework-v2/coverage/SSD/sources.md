# SSD sources (Simpson Manufacturing Co., Inc.: Simpson Strong-Tie structural connectors, fasteners, anchors), collected 2027-01-01

Market date 2026-12-31 (Thursday; `tools/market_date.py`). Every number below carries its source. Estimates are labelled. Research only, not advice.

## Filings used
| Filing | Accession | Filed |
|---|---|---|
| 10-Q Q3 2026 (quarter to 2026-09-30) | [0001628280-26-071101](https://www.sec.gov/Archives/edgar/data/920371/000162828026071101/ssd-20260930.htm) | 2026-11-05 |
| 10-Q Q2 2026 / Q1 2026 | [0001628280-26-054396](https://www.sec.gov/Archives/edgar/data/920371/000162828026054396/ssd-20260630.htm) / [0001628280-26-032199](https://www.sec.gov/Archives/edgar/data/920371/000162828026032199/ssd-20260331.htm) | 2026-08-06 / 2026-05-07 |
| 10-K FY2025 | [0001628280-26-012920](https://www.sec.gov/Archives/edgar/data/920371/000162828026012920/ssd-20251231.htm) | 2026-02-27 |
| 10-K FY2024, FY2023, FY2022, FY2021, FY2020 | [0000920371-25-000051](https://www.sec.gov/Archives/edgar/data/920371/000092037125000051/ssd-20241231.htm), [0000920371-24-000063](https://www.sec.gov/Archives/edgar/data/920371/000092037124000063/ssd-20231231.htm), [0000920371-23-000072](https://www.sec.gov/Archives/edgar/data/920371/000092037123000072/ssd-20221231.htm), [0000920371-22-000056](https://www.sec.gov/Archives/edgar/data/920371/000092037122000056/ssd-20211231.htm), [0000920371-21-000042](https://www.sec.gov/Archives/edgar/data/920371/000092037121000042/ssd-20201231.htm) | 2025-03-03 ... 2021-02-26 |
| 10-Q Q3 2025 (for Q4 2025 = FY − 9M) | [0001628280-25-050724](https://www.sec.gov/Archives/edgar/data/920371/000162828025050724/ssd-20250930.htm) | 2025-11-07 |
All statement figures: MetricDuck `get_financials` `raw_data` (SEC-filed).

## Price
| Item | Value | Source |
|---|---|---|
| Close | **$177.22** on 2026-12-31 | Massive grouped daily bar 2026-12-31 (`watchlist/prices/2026-12-31.csv`); MetricDuck/IEX last trade $176.70 |
| Shares outstanding | **40.541461M** at 2026-11-03 | 10-Q Q3 2026 cover (MetricDuck `get_stock_price`) |
| Market value | $7,184.76M = 40.541461 × 177.22 | computed |

## Balance sheet (2026-09-30, $M)
| Item | Value | Source |
|---|---|---|
| Cash and equivalents | 491.251 | 10-Q balance sheet; $156.0M of it held abroad (10-Q liquidity) |
| Debt | 308.0 = term loan 288.8 + revolver 19.2 | 10-Q liquidity ("borrowings of $19.2 million under the revolving credit facility and $288.8 million under the term loan facility"). MetricDuck's balance-sheet total is 303.75 (288.75 + 15.00 current); the larger MD&A figure is used (conservative, $4.25M difference) |
| **Net cash** | **183.251** = 491.251 − 308.0 | computed. Operating leases ($108.249M) left out; no finance leases (10-Q lease note lists operating leases only) |
| Enterprise value | 7,001.51 = 7,184.76 − 183.25 | computed |
| Goodwill | 548.28 (Q1) → 546.73 → 542.47 (Q3 2026) | no deal in 2026 (FX moves only) |

## Income and cash flow ($M; MetricDuck `get_financials` raw_data)
| Year | Revenue | OCF | Capex | Stock pay | FCF after stock pay | margin |
|---|---|---|---|---|---|---|
| FY2021 | 1,573.217 | 151.295 | 43.738 | 17.715 | 83.99 | 5.34% |
| FY2022 | 2,116.087 | 399.821 | 62.362 | 14.980 | 317.62 | 15.01% |
| FY2023 | 2,213.803 | 427.022 | 88.824 | 23.859 | 314.34 | 14.20% |
| FY2024 | 2,232.139 | 338.160 | 180.357 | 19.022 | 138.78 | 6.22% |
| FY2025 | 2,332.808 | 458.659 | 161.044 | 22.975 | 274.64 | 11.77% |
| **FY2021-25** | 10,468.054 | | | | 1,129.36 | **10.79%** |
| TTM to 2026-09-30 | 2,436.515 | 577.205 | 81.401 | 26.424 | **469.38** | **19.26%** |
- TTM = Q4 2025 + Q1-Q3 2026: revenue 539.345 + 587.964 + 671.076 + 638.130; OCF 155.687 + 35.547 + 212.936 + 173.035; capex 36.701 + 17.632 + 15.387 + 11.681; stock pay 3.259 + 5.063 + 10.852 + 7.250.
- Why the TTM margin is not used: capex fell to 81.4 (FY2024-25: 180.4 and 161.0, the Gallatin TN and other footprint builds) below D&A (~103 TTM), and receivables and inventory released cash (Q4 2025 +91.8 receivables). Capex guide FY2026: $80-90M; new greenfield (Fulton MO) and McKinney TX expansion announced, so capex is likely to rise again (10-Q MD&A).
- The 5-year window holds both a 2021 inventory build (−164.2) and two heavy capex years: it is the through-cycle figure rule 57 asks for. FY2020 (156.15 on 1,267.945 = 12.3%) would lift the 6-year average only to 10.95%.
- Operating margin FY2021-25: 23.4%, 21.7%, 21.5%, 19.3%, 19.6%; 9M 2026 22.3%. Company target "at or above 20%" (claim). FY2026 guide 20.0-20.5% including an ~$11.0M land-sale gain in Q4 2026 (10-Q outlook).
- Net income TTM 380.596 (56.214 + 88.216 + 127.042 + 109.124); Q3 2025 included a $14.1M net gain on disposal of assets (10-Q table).

## fcf0 (ESTIMATE, $M)
- Normalized: 10.788% × TTM revenue 2,436.515 = **262.87**.
- Less after-tax interest on net cash: 9M 2026 "interest income, net and other" 7.976 ÷ 0.75 = 10.63 a year × (1 − 25.5%, midpoint of the 25-26% tax guide) = **7.92**.
- **fcf0 = 262.87 − 7.92 = 254.94** (10.46% of TTM revenue). EV / fcf0 = **27.5x**; on the TTM owner basis (469.38 − 7.92 = 461.46) **15.2x**.
- Dividends: $0.30 a quarter = $1.20 × 40.54M = 48.65 / 254.94 = **0.19** `dividend_payout_of_fcf`.

## Growth: organic, price and volume
- Revenue TTM +4.5% over FY2025; 9M 2026 North America +6.4% to $1,486.2M "due to price increases, and higher sales volumes"; Europe +3.3% to $394.4M on ~$16.2M FX and prices, "partly offset by lower sales volumes" (10-Q MD&A). US price rises 2025-06-02 and 2025-10-15 (tariffs); "North America net sales increased in recent quarters even as demand did not increase"; more price rises planned for January 2027 (steel up >50% year on year, at a 4-year high; more steel tariffs scheduled for 2027). **Not enough evidence** to split price from volume in numbers.
- US housing starts "have been decreasing year over year since 2021" (10-Q). The main cycle driver.
- No acquisitions in 2026 (goodwill flat). The FY2022 jump in investing cash (−870.2) was the Etanco purchase (Europe): 2022 onward revenue includes bought sales.
- Buybacks: 0.9M shares in 9M 2026 ($165.0M at $187.28 average); new $1.0B authorization 2026-10-22, no expiry (10-Q liquidity). Shares 41.14M (Q1) → 40.54M (Q3).
- Cost savings: at least $30M annualized from 2025 actions (management claim).

## Multiples (comparison only)
SSD's own year-end FCF yield (MetricDuck `fcf_yield`, FY, before stock pay, period-end price): 2017 2.27%, 2018 5.37%, 2019 4.74%, 2020 4.19%, 2021 1.69%, 2022 8.68%, 2023 4.03%, 2024 2.27%, 2025 4.45%; at the 2026-12-31 close 6.92% on TTM. The market has paid roughly 20-25x reported FCF in most years (the 2021 and 2024 lows in yield came with depressed FCF). MLI's sources (2026-12-31) list SSD at 11.74x EV/EBITDA and 14.17% ROIC against peers (MetricDuck `compare_companies`, 2026-12-30 close).

## Scenario build sheet (judgment; inputs set before the first run)
| Scenario | Chance | Growth y1 / y3 | FCF margin y3 (owner basis) | EV/FCF y3 | Shares a year | Arithmetic and reason |
|---|---|---|---|---|---|---|
| Bad | 25% | −8% / 0% | 10.0% | 15x | −1% | Housing starts keep falling and price rises reverse as steel eases: revenue ~2,240 by year 3 (2,437 × 0.92 × 0.96 × 1.00 ≈ 2,240, back to FY2024-25). Margin just under the 5-year 10.8% (steel squeeze before pricing catches up, capex back up for Fulton/McKinney). 15x: a de-rating well below the 20-25x history, near the 2022 trough yield of 8.7% on reported FCF |
| Weak | 25% | −2% / +2% | 12.5% | 18x | −1.5% | Flat housing, pricing holds; margin between the 5-year average and a normal-capex year |
| Expected | 35% | +3% / +4% | 14.5% | 20x | −2% | Pricing plus small volume gains; margin = operating margin ~20% × (1 − 25.5% tax) ≈ 14.9% with capex near D&A, less some working capital for growth; 20x near the low end of the historical 20-25x; buybacks ~2% a year (2.2% in 9M 2026, $1.0B authorization) |
| Strong | 15% | +6% / +7% | 16.5% | 23x | −2.5% | Housing recovery with rates falling; operating margin back to 22-23% (FY2021-23 levels); multiple in the historical range |
- **Chances (judgment):** Bad 25% because housing starts have fallen since 2021, the recent sales gains are price, not demand, and steel costs are rising faster than prices (gross margin North America 49.3% → 48.9%).
- **Cost of equity:** beta 1.0 (default, not measured), 10.06%. No premium.
- **Hand check (Expected, year 3):** revenue 2,437 × 1.03 × 1.035 × 1.04 ≈ 2,701; × 14.5% ≈ 392 FCF; × 20 ≈ 7,834 EV; + net cash 183 + kept FCF after dividends (~(300 + 345 + 392) × 0.81 ≈ 840) − buybacks (~3 × 2% × ~7,500 ≈ 450) ≈ 8,407 equity / ~38.2M shares ≈ $220 + ~$5 dividends ≈ $225; ÷ 1.1006³ = 1.333 → ≈ $169 today (engine to confirm).

## Eligibility and ethics (2027-01-01)
Not in `universe.never`: building construction hardware; no gambling, lending, tobacco or weapons. Searches (web, one regulator per search; rules 24, 41):
| Search | Result |
|---|---|
| SEC: "Simpson Manufacturing SEC enforcement action" | None found; only routine filings and the October 2023 cyberattack 8-K. EPA RCRA consent agreement with Simpson Strong-Tie (2014, $39,400; Violation Tracker, third-party): environmental, older than 3 years |
| FTC: "Simpson Strong-Tie FTC deceptive settlement" | None found. Private data-breach class action (Ray v. Simpson Strong-Tie, preliminary approval 2025-10-09; company denies wrongdoing): not a regulator finding |
| State AGs: "Simpson Strong-Tie attorney general settlement consumer" | None found (breach notices filed with the Maine and Massachusetts AGs are notifications, not findings). A private class action alleging premature corrosion of hurricane straps (classaction.org) is a product claim, not a regulator finding |
| CFPB | Not searched: not a consumer-finance business |
| Legal proceedings (10-Q Q3 2026) | "not a party to any legal proceedings which the Company expects ... to have a material adverse effect" |
**Conclusion:** no regulator finding of deceptive practice in the last 3 years. No `hold_reason`. Limits: one search per regulator; European regulators (Etanco, France) not searched because the legal note names none.

## Next event
- Q4 and FY2026 results, **~2027-02-08 (est.)** per `master.csv` (Q4 FY2025 call 2026-02-09 + 52 weeks). Re-value on the release: capex plan for FY2027, the January 2027 price increase, steel.

## Levers tested after the first run (rule 69; model unchanged)
Card: **23%** at correlation 0.6 (OVERVALUED); 10% at 0 and 28% at 1: **the verdict rests on the correlation judgment** (FAIRLY VALUED at 1). Hand check (Expected fair value ≈ $169) vs engine $168.03. Each lever on a scratch copy of `model.json` (`python3 -m engine`):
| Lever | Median fair value | Chance worth more than $177.22 |
|---|---|---|
| Model as filed | $135.90 | 23% |
| Every year-3 multiple −20% | $112.34 | 7% |
| Every year-3 multiple +20% | $159.40 | 39% |
| Every year-3 margin +2 pts | $155.61 | 36% |
| Every year-3 margin −2 pts | $116.16 | 11% |
| Bad 15%, Expected 45% | $147.88 | 28% |
| fcf0 on the TTM owner basis (461.46 instead of 254.94) | $139.77 | 25% |
| Beta 0.8 instead of 1.0 | $139.68 | 26% |
| All generous: multiples +20%, margins +2 pts, Bad 15% | $198.10 | 63% |
Five single levers (multiples +20%, margins +2 pts, gentler chances, TTM fcf0, beta 0.8) each lift the chance past the 25% line to FAIRLY VALUED; none comes near UNDERVALUED, and all generous levers together give 63%. The year-3 margin drives fair value most (rank correlation +0.89), then the year-3 multiple (+0.83). Weakest input: the year-3 owner margin, because the TTM (19.3%) and the 5-year average (10.8%) are far apart and the price vs volume split of recent growth is not disclosed. Read: OVERVALUED at the line, resting on judgment; "priced for a recovery in housing that the filings do not yet show".

## Changes after the first run
| Input | Old → new | Why | Effect |
|---|---|---|---|
| (none) | | | |
