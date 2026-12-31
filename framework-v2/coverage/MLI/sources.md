# MLI sources (Mueller Industries, Inc.: copper tube and fittings, industrial metals, climate products), collected 2026-12-31

Market date 2026-12-30 (Wednesday; `tools/market_date.py`). Every number below carries its source. Estimates are labelled. Research only, not advice.

## Filings used
| Filing | Accession | Filed |
|---|---|---|
| 10-Q Q3 2026 (quarter to 2026-09-26) | [0000089439-26-000041](https://www.sec.gov/Archives/edgar/data/89439/000008943926000041/mli-20260926.htm) | 2026-10-21 |
| 8-K Q3 2026 earnings release (Ex. 99.1, Issuer-published) | [0000089439-26-000038](https://www.sec.gov/Archives/edgar/data/89439/000008943926000038/exhibit991q32026earningsre.htm) | 2026-10-20 |
| 10-Q Q2 2026 / Q1 2026 | [0000089439-26-000032](https://www.sec.gov/Archives/edgar/data/89439/000008943926000032/mli-20260627.htm) / [0000089439-26-000018](https://www.sec.gov/Archives/edgar/data/89439/000008943926000018/mli-20260328.htm) | 2026-07-22 / 2026-04-22 |
| 10-K FY2025 | [0000089439-26-000008](https://www.sec.gov/Archives/edgar/data/89439/000008943926000008/mli-20251227.htm) | 2026-02-25 |
| 10-K FY2024, FY2023, FY2022, FY2021 | [0000089439-25-000010](https://www.sec.gov/Archives/edgar/data/89439/000008943925000010/mli-20241228.htm), [0000089439-24-000015](https://www.sec.gov/Archives/edgar/data/89439/000008943924000015/mli-20231230.htm), [0000089439-23-000016](https://www.sec.gov/Archives/edgar/data/89439/000008943923000016/mli-20221231.htm), [0000089439-22-000013](https://www.sec.gov/Archives/edgar/data/89439/000008943922000013/mli-20211225.htm) | 2022-2025 |
- Two-for-one stock split effective 2026-06-30 (release footnote): every per-share figure and share count below is post-split.

## Price
| Item | Value | Source |
|---|---|---|
| Close | **$51.30** on 2026-12-30 | Massive grouped daily bar 2026-12-30 (`watchlist/prices/2026-12-30.csv`); MetricDuck/IEX $51.285 |
| Shares outstanding | **217.974381M** at 2026-10-16 | 10-Q Q3 2026 cover (MetricDuck `get_stock_price`); balance sheet 217.997781M at 2026-09-26 |
| Market value | $11,182.09M = 217.974381 × 51.30 | computed |

## Balance sheet (2026-09-26, $M)
| Item | Value | Source |
|---|---|---|
| Cash and equivalents | 1,447.799 | release balance sheet |
| Short-term investments | 33.100 | same |
| Long-term debt | 5.243 (assumed with Bison) | same |
| **Net cash** | **1,475.656** = 1,447.799 + 33.100 − 5.243 | computed (operating leases left out, $21.3M: small) |
| Noncontrolling interests (equity) | 30.867 | same |
| Enterprise value | 9,706.43 = 11,182.09 − 1,475.66 | computed |

## Income and cash flow ($M; MetricDuck `get_financials` raw_data)
| Year | Revenue | OCF | Capex | Stock pay | FCF after stock pay | margin |
|---|---|---|---|---|---|---|
| FY2021 | 3,769.345 | 311.701 | 31.833 | 9.822 | 270.05 | 7.16% |
| FY2022 | 3,982.455 | 723.943 | 37.639 | 17.801 | 668.50 | 16.79% |
| FY2023 | 3,420.345 | 672.766 | 54.025 | 23.131 | 595.61 | 17.41% |
| FY2024 | 3,768.766 | 645.908 | 80.203 | 26.787 | 538.92 | 14.30% |
| FY2025 | 4,178.547 | 755.444 | 68.805 | 26.764 | 659.87 | 15.79% |
| **FY2021-25** | 19,119.458 | | | | 2,732.96 (avg 546.59) | **14.29%** |
| TTM to 2026-09-26 | 5,001.911 | 770.176 | 80.587 | 29.743 | **659.846** | **13.19%** |
- TTM = Q4 2025 + Q1-Q3 2026: revenue 962.385 + 1,193.005 + 1,427.923 + 1,418.598; OCF 141.211 + 79.741 + 212.260 + 336.964; capex 19.823 + 17.236 + 21.560 + 21.968; stock pay 6.436 + 7.332 + 8.514 + 7.461.
- FY2020 for reference: revenue 2,398.043, FCF 201.188 − stock pay 8.570 = 192.62 (8.0%). Margins before 2022 were roughly half of today's: the reason the Bad case goes back toward them.
- Operating margin FY2021-25: 17.4%, 22.0%, 22.1%, 20.4%, 22.9%; Q3 2026 19.85% (gross margin 25.5% vs 31.5% a year earlier).
- 9M 2026 operating income includes a $41.407M gain on the sale of Sherwood Valve and $4.352M insurance gains; these sit in earnings, not in OCF (the cash flow statement removes them), so FCF is not inflated by them.
- Settlements of stock awards for tax: $24.882M in 9M 2026 (financing); stock pay expense is already subtracted.

## fcf0 (ESTIMATE, $M)
- Normalized check: FY2021-25 margin 14.29% × TTM revenue 5,001.911 = 714.98. TTM revenue is lifted by copper (COMEX averaged $6.48/lb in Q3 2026, +34.2% year on year, release), and MLI earns a spread, not a share of the copper price, so a normalized margin on copper-inflated revenue would overstate FCF. **The model uses the TTM, which is lower** (13.19% < 14.29%, so not a peak; rule 57).
- Less after-tax interest on net cash: 9M 2026 interest income 34.850 ÷ 0.75 = 46.47 a year × (1 − 25.26%) = **34.73** (tax rate = 239.031 / 946.301, 9M 2026). Removed so cash is not counted twice.
- Less the noncontrolling share: NCI income 6.120 / consolidated net income 715.993 (9M 2026) = 0.85% × 659.846 = **5.64** (estimate: NCI share of FCF assumed equal to its share of income).
- **fcf0 = 659.846 − 34.73 − 5.64 = 619.48** (12.38% of TTM revenue). EV / fcf0 = **15.67x**.
- Dividends: $0.175 a quarter (post-split) = $0.70 a year × 217.97M = 152.6 / 619.48 = 0.246 → `dividend_payout_of_fcf` **0.25**.

## Growth: organic and deals
- Q3 2026 revenue +31.6% (1,418.598 vs 1,077.824): "unit volume growth across most of our businesses, combined with price adjustments related to the rise in material costs" (release, Issuer-published). Split between copper price and volume not disclosed: **not enough evidence** to measure organic volume growth.
- Bought: Bison Metals Technologies (copper tube, Shawnee OK), $135.8M cash + $3.8M net debt, agreement 2026-03-30; "not material", no pro forma given (10-Q business combinations note). Chicago Extruded Metals assets $3.9M (2026-06-12).
- Sold: Sherwood Valve, $57.0M, closed 2026-01-07 (9M 2025 sales $31.1M, operating income $5.4M).
- Segments 9M 2026: Piping Systems sales 2,597.7 (operating income 690.6), Industrial Metals 1,085.7 (120.8), Climate 411.5 (122.2) (release).
- Management (claim, not fact): backlogs grew in every segment, "largely propelled by U.S. data center expansions"; residential construction in a "protracted decline".
- Buybacks: 4.5M shares in 9M 2026 ($278.3M); share count 221.18M (2026-06-27) → 217.97M (2026-10-16).

## Multiples (comparison only)
| | MLI | WMS | SSD | AWI | WTS | CSWI |
|---|---|---|---|---|---|---|
| FCF yield at 2026-12-30 close (before stock pay) | 6.17% | n/a | 6.83% | 2.95% | 3.19% | 4.01% |
| EV/EBITDA at close | 8.45x | 11.02x | 11.74x | 13.55x | 17.24x | 17.82x |
| ROIC (TTM) | 24.20% | 13.18% | 14.17% | 23.01% | 19.50% | 8.34% |
MetricDuck `compare_companies` (ATKR's price is stale, left out). MLI's own year-end FCF yield (MetricDuck `fcf_yield`, FY, pre-stock pay): 2018 9.76%, 2019 9.35%, 2020 10.09%, 2021 8.35%, 2022 20.39%, 2023 11.49%, 2024 6.22%, 2025 5.23%: about 10-12x FCF before 2023, 16-19x in 2024-25.

## Scenario build sheet (judgment; inputs set before the first run)
| Scenario | Chance | Growth y1 / y3 | FCF margin y3 (owner basis) | EV/FCF y3 | Shares a year | Arithmetic and reason |
|---|---|---|---|---|---|---|
| Bad | 25% | −15% / −3% | 9.5% | 10x | −1% | Copper falls back toward ~$4.5/lb and data-center demand cools while housing stays weak: revenue ~3,750 by year 3 (5,002 × 0.85 × ~0.91 × 0.97). Margin between FY2020-21 (7-8%) and FY2023-25 (14-17%). 10x is the low end of the 2018-21 range (8-10% yields); the 2022 5x was on peak FCF |
| Weak | 25% | −6% / 0% | 11.5% | 12x | −1.5% | Copper eases, volumes flat; margin a little below the TTM 12.4% |
| Expected | 35% | 0% / +4% | 12.5% | 14x | −2% | Copper holds near today, modest volume growth; margin at the TTM owner basis; multiple a little below today's 15.7x and between the pre-2023 and 2024-25 ranges; buybacks ~2% a year (4.5M shares, ~2%, in 9M 2026) |
| Strong | 15% | +6% / +6% | 14% | 17x | −2.5% | Data-center and reshoring demand plus a housing recovery; margin back near the FY2024 owner level; multiple at the 2024-25 range |
- **Chances (judgment):** Bad 25% because the business is a copper-spread cyclical whose margins doubled after 2021 and whose gross margin fell 6 points year on year in Q3 2026.
- **Cost of equity:** beta 1.0 (default, not measured), 10.06%. No premium.
- **Hand check (Expected, year 3):** revenue 5,002 × 1.00 × 1.02 × 1.04 ≈ 5,306; × 12.5% ≈ 663 FCF; × 14 ≈ 9,285 EV; + net cash 1,476 + 3 years' FCF kept after dividends (~1,400) − buybacks (~3 × 2% × ~11.5B ≈ 700) ≈ 11,460 equity / ~205M shares ≈ $55.9 + ~$2.2 dividends ≈ $58; ÷ 1.1006³ = 1.333 → ≈ $43.5 today (engine to confirm).

## Eligibility and ethics (2026-12-31)
Not in `universe.never`: copper tube, fittings, valves, industrial metals and HVAC products; no gambling, lending, tobacco or weapons. Searches (web, one regulator per search; rules 24, 41):
| Search | Result |
|---|---|
| SEC: "Mueller Industries SEC enforcement action" | None found (only routine Form 144 filings). Older non-SEC items: OSHA citations 2010 and 2017, EEOC disability consent decree 2018 ($1M): not deceptive practice and older than 3 years |
| FTC: "Mueller Industries FTC deceptive" | None found |
| State AGs: "Mueller Industries attorney general settlement" | None found; California Prop 65 lead-warning settlements were brought by private plaintiffs (2014, 2018), older than 3 years |
| CFPB | Not searched: not a consumer-finance business |
| Legal proceedings / contingencies (10-Q Q3 2026) | Environmental remediation (Kansas smelter sites, Shasta mines, U.S.S. Lead Refinery NPL site, Bonita Peak): cleanup liabilities, not deceptive-practice findings |
**Conclusion:** no regulator finding of deceptive practice in the last 3 years. No `hold_reason`. Limits: one search per regulator; foreign regulators (UK, Mexico, Middle East operations) not searched because the legal note names none.

## Next event
- Q4 and FY2026 results, **~2027-02-02 (est.)** per `master.csv` (FY2025 release 2026-02-03 + 52 weeks); 10-K ~2027-02-24 (est.: FY2025 10-K 2026-02-25). Re-value on the release.

## Levers tested after the first run (rule 69; model unchanged)
Card: **14%** at correlation 0.6; 3% at 0 and 21% at 1: the verdict holds. Hand check (Expected fair value ≈ $43.5) vs engine $43.77. Each lever on a scratch copy of `model.json` (`python3 -m engine`):
| Lever | Median fair value | Chance worth more than $51.30 |
|---|---|---|
| Model as filed | $35.97 | 14% |
| Every year-3 multiple −20% | $30.87 | 2% |
| Every year-3 multiple +20% | $41.02 | 27% |
| Every year-3 margin +2 pts | $40.89 | 25% |
| Every year-3 margin −2 pts | $30.99 | 5% |
| Bad 15%, Expected 45% | $38.89 | 17% |
| Every year-3 multiple at today's 15.67x | $41.84 | 17% |
| fcf0 on the FY2021-25 normalized margin (674.14 instead of 619.48) | $36.14 | 15% |
| Beta 0.8 instead of 1.0 | $36.97 | 16% |
| All generous: multiples +20%, margins +2 pts, Bad 15% | $50.79 | 49% |
Multiples +20% alone (27%) or margins +2 pts alone (25%) reach the FAIRLY VALUED line; nothing comes near UNDERVALUED. Even all generous levers together give 49%. The year-3 multiple drives fair value most (rank correlation +0.86), then the year-3 margin (+0.83) and year-1 growth (+0.82, the copper price). Weakest input: the split of revenue growth between copper price and volume (not disclosed), which sets how much of the TTM margin is cyclical.

## Changes after the first run
| Input | Old → new | Why | Effect |
|---|---|---|---|
| (none) | | | |
