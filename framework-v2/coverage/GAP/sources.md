# GAP sources (Gap Inc.), collected 2026-12-05 for market date 2026-12-04

Research only, not advice. Latest 10-Q: Q3 FY2026 to 2026-10-31, [0001628280-26-075650](https://www.sec.gov/Archives/edgar/data/39911/000162828026075650/gap-20261031.htm) (filed 2026-11-24). Latest 10-K: FY2025 to 2026-01-31, [0001628280-26-018573](https://www.sec.gov/Archives/edgar/data/39911/000162828026018573/gap-20260131.htm).

| Item | Value | Source |
|---|---|---|
| Close | $21.49 on 2026-12-04 | Massive grouped daily bar 2026-12-04 (`watchlist/prices/2026-12-04.csv`); MetricDuck $21.50 |
| Shares | 352.0M at 2026-10-31 (diluted weighted Q3: 360M) | 10-Q balance sheet, MetricDuck `get_financials` |
| Cash + short-term investments | $2,578M + $394M = $2,972M | 10-Q, MD&A liquidity |
| Debt | $1,493M senior notes; ABL undrawn | 10-Q balance sheet |
| **Net debt** | **-$1,479M** = 1,493 - 2,972 (operating leases not counted; rent is inside FCF) | computed |
| Revenue TTM | **$15,395M** = Q3 FY26 4,011 + Q2 3,651 + Q1 3,497 + Q4 FY25 4,236 | MetricDuck quarterly income statement |
| Revenue by year | FY2020 13,800; FY2021 16,670; FY2022 15,616; FY2023 14,889; FY2024 15,086; FY2025 15,366 ($M) | 10-Ks via MetricDuck |
| Operating cash flow | FY2021 809; FY2022 607; FY2023 1,532; FY2024 1,486; FY2025 1,293; 9M FY2026 1,298 (9M FY2025 607) ($M) | MetricDuck `fcf` terms |
| Capex | FY2025 470; 9M FY2026 483 (9M FY2025 327); TTM 626 = 483 + (470 - 327) ($M) | same |
| Reported FCF | FY2021 115; FY2022 -78; FY2023 1,112; FY2024 1,039; FY2025 823; TTM 1,358 ($M) | MetricDuck `fcf` FY and Q |
| Stock pay TTM | $173M | MetricDuck `stock_comp` TTM, Q3 10-Q |
| One-offs in 9M FY2026 | Net IEEPA tariff recovery $420M in COGS (refunds $515M less $95M vendor commitment); IEEPA refunds plus interest about $536M pre-tax in operating cash; interchange-fee litigation gain $313M net of fees; $50M charitable gift | 10-Q MD&A results of operations and liquidity (FCF footnote 1) |
| Operating margin | FY2023 3.76%, FY2024 7.37%, FY2025 7.26%; 9M FY2026 13.6% (includes the one-offs); Q3 FY2026 9.9% | MetricDuck; 10-Q |
| Comp sales Q3 FY2026 | Old Navy 0%, Gap +9%, Banana Republic -3%, Athleta -15%; company 0% | 10-Q MD&A |
| Dividend | $0.175 a quarter ($0.70 a year, about $246M at 352M shares); Q4 FY2026 declared November 2026 | 10-Q liquidity |
| Buybacks | $604M TTM; share count -5.38% YoY | MetricDuck overview |
| 5-year multiples (reported FCF, before stock pay) | EV/FCF median 6.38x, p25 4.49x, p75 8.14x; P/E median 9.88x | MetricDuck overview (full) |
| EV / fcf0 today | 9.7x = (21.49 × 352 - 1,479) / 628 | computed |
| Beta | **1.23** vs SPY, daily log returns 2024-12-04..2026-12-04, 500 days, correlation 0.40, annualized volatility 53% | Massive `/v2/aggs/ticker/{GAP,SPY}/range/1/day`, computed |

## fcf0 (ESTIMATE)
**$628M** = 1,437 (FY2023-FY2025 average operating cash flow: (1,532 + 1,486 + 1,293) / 3) - 626 (TTM capex, above the FY2023-FY2025 level because of store and technology investment) - 173 (TTM stock pay) - about 10 (after-tax net interest on net cash: interest income about $105M a year against $93M of interest expense, ESTIMATE).
- Why not TTM: TTM FCF of $1,358M includes about $799M of pre-tax one-offs (536 + 313 - 50). After an estimated 25% tax that is about $600M, so underlying TTM FCF is about $758M before stock pay, or about $585M after it. That agrees with fcf0 within 7%.
- The one-off cash is already in the $2,972M of cash, so it counts once, through net debt.
- Cross-check, cyclical floor: the FY2021-FY2025 average operating cash flow ($1,145M) less today's capex and stock pay gives $346M (2.2% of revenue). That sets the Bad case margin.

## Build sheet (judgment, written before the first run)
Revenue has gone nowhere for 5 years (FY2021 $16.7B, TTM $15.4B). Gap brand is growing, Athleta is shrinking (-15% comp), Old Navy, about 60% of sales, is flat. Tariff costs return as refunds end. FCF margin is cyclical: -0.5% (FY2022) to 7.5% (FY2023).

| Scenario | Chance | Revenue growth y1 / y3 | FCF margin y3 (after stock pay) | EV/FCF y3 | Share change a year | Dividend share of FCF |
|---|---|---|---|---|---|---|
| Bad | 25% | -4% / -2% (FY2022-23 decline repeats; Athleta and Old Navy lose share) | 2.2% (5-year average, cross-check above) | 5.5x (5-year p25 on reported FCF 4.49x, ~5.3x after stock pay) | -1% | 70% ($246M dividend held on ~$320M FCF) |
| Weak | 25% | -1% / +1% | 3.3% (between the floor and fcf0) | 7x (about the 5-year median after stock pay, 6.38 × ~1.15) | -2% | 48% |
| Expected | 35% | +1% / +2% (FY2024-25 pace) | 4.5% (FY2024 OCF $1,486M less today's capex and stock pay = $687M, 4.6%) | 8.5x (between the median and p75 after stock pay) | -3% (FCF after dividend at today's price) | 35% |
| Strong | 15% | +3% / +4% (Gap brand momentum spreads, Athleta stabilises) | 6.0% (FY2023-24 reported FCF less stock pay, ~6%) | 10.5x (above p75 after stock pay, 8.14 × ~1.15 = 9.4x) | -4% | 25% |

Chances: Bad and Weak get half the weight because apparel margins have swung from negative to 7.5% within 3 years and the tariff path is uncertain. Multiples are anchored on Gap's own 5-year range, converted to an after-stock-pay basis (stock pay ≈ 15% of reported FCF, ESTIMATE).

## Eligibility and ethics (searched 2026-12-05)
- Apparel retail: not on the never list.
- Regulator findings of deceptive practice, last 3 years: none found. Web searches "Gap Inc FTC OR attorney general settlement deceptive 2024 2025 2026" and "Gap Inc OR Old Navy FTC order OR civil penalty OR consent decree 2025 2026" returned only private class actions (Old Navy reference-pricing class settlement, 2021; [Cho v. The Gap complaint](https://truthinadvertising.org/wp-content/uploads/2024/08/Cho-v-The-Gap-complaint.pdf), July 2024, private and pending) and a 2021 DOJ immigration-related employment settlement ($73,263; not deceptive practice). Private suits are not regulator findings. The 10-Q legal note names no regulator action. The $313M settlement is a gain to Gap as a plaintiff (credit-card interchange fees).
- Open but not a hold: the Cho reference-pricing suit. Re-check if a regulator joins it.

## Verdict near the threshold: other levers (rule 69, scratch runs, model unchanged)
The card gives 26% (FAIRLY VALUED); at correlation 0 it is 16% (OVERVALUED). Each lever below was run on a copy of the model:

| Lever | Median fair value | Chance worth more than $21.49 |
|---|---|---|
| Model as written | $15.84 | 26% |
| Beta 1.0 (house floor) instead of 1.23 | $16.34 | 28% |
| fcf0 $585M (underlying TTM after stock pay) instead of $628M | $15.74 | 25% |
| Every year-3 multiple +1.5x | $17.69 | 34% |
| Chances 15 / 25 / 40 / 20 instead of 25 / 25 / 35 / 15 | $17.74 | 33% |
| Beta 1.0 and multiples +1.5x together | $18.25 | 36% |

No lever tested gets near UNDERVALUED (75%). The verdict moves only between FAIRLY VALUED and OVERVALUED. The 5.9x P/E that put GAP on the 2026-12-02 screen comes from the one-offs: TTM net income of $1,322M includes about $683M of pre-tax one-off gains (420 + 313 - 50).

## Changes after the first run
None.
