# KLIC (Kulicke and Soffa Industries, Inc.): sources and build sheet

*Written 2026-12-22 (market date 2026-12-21) by the scheduled daily run. Research only, not advice. Model type `growth` on **5-year normalized owner FCF** (a semiconductor-equipment cyclical; never peak margins). This file was written to disk before any engine run.*

Latest 10-K: FY2026 (year to 2026-10-03), [0000056978-26-000040](https://www.sec.gov/Archives/edgar/data/56978/000005697826000040/klic-20261003.htm) (filed 2026-11-19). Q4 FY2026 release: 8-K [0000056978-26-000038](https://www.sec.gov/Archives/edgar/data/56978/000005697826000038/klic-20261118.htm) (2026-11-18). Statement figures from MetricDuck `get_financials` / `get_metric_history` `raw_data` and the release tables (`get_filing_section`).

## Filings since the 10-K (2026-12-17 lesson)
| Filed | Form | Accession | What | In the model? |
|---|---|---|---|---|
| 2026-08-17 | 8-K 5.02 | 0000056978-26-000034 | Dr. Raj Talluri CEO from 2026-09-01 (ex-Enovix, ex-Micron); interim CEO Lester Wong stays CFO | Read; no financial input |
| 2026-10-14 | 8-K 5.02 | 0000056978-26-000036 | FY2027 bonus plan: Operating Profit and Gross Margin 50/50 (was Net Income / Operating Margin), 15% individual goals for the ELT | Read; no financial input |
| 2026-11-18 / 11-19 | 8-K 2.02 / 10-K | -000038 / -000040 | Q4 and FY2026 | Yes |
`list_recent_filings` for KLIC since 2026-11-19: none besides the above (checked 2026-12-22 via `list_filings`, 1 year).

## What the company is
Semiconductor assembly equipment (10-K, `mda_results_operations`): FY2026 revenue **$1,182.9M (+80.9%)**: Ball Bonding Equipment $768.0M (64.9%, +162%: "general semiconductor" +$402.8M, memory +$57.2M, "driven by strong demand related to artificial intelligence adoption and global data center buildouts leading to capacity expansion in certain regions"), Wedge Bonding $102.3M (-7.5%, lower EV capacity), Advanced Solutions $112.7M (+55%), APS (consumables, spares) $151.0M (+17%), All Others $48.9M. **56.3% of FY2026 revenue shipped to customers headquartered in China** (53.5% FY2025; risk factors). Bookings FY2026 **$1,664.7M**, backlog **$720.3M** at 2026-10-03 (was $245.3M); "a majority of our orders are subject to cancellation or deferral" (10-K).

**Is +81% a cycle peak? (master.csv question)** The evidence says it is a cyclical upswing, not a new base:
- Revenue history ($M, FY): 2021 1,517.7; 2022 1,503.6; 2023 742.5 (-50.6%); 2024 706.2; 2025 654.1; 2026 1,182.9. The last upswing (FY2021-22) was followed by a halving in one year.
- Q4 FY2026 revenue $410.3M (annualized $1.64bn, above the FY2021 peak); Q1 FY2027 guide **$410M ± $20M** (flat sequentially).
- The growth is in ball bonders (capacity equipment) shipped mostly to China; consumables (APS) grew 17%.
- So: FY2027 is likely near a peak; the model's year 3 (FY2029) is valued on mid-cycle margins, with Bad and Weak cases in which the cycle turns.

## Price history (rule 10)
Massive weekly bars 2024-12-22..2026-12-21 (plan gives 2 years): low **$26.63** (week of 2025-03-30), high **$135.80** (week of 2026-06-28), **$60.62** on 2026-12-21 (Massive grouped bar, `watchlist/prices/2026-12-21.csv`): **-55% from the high** in under six months.
| Window | Move | Reported cause |
|---|---|---|
| 2026-07-05 → 2026-11-15 | $121.33 → $54.71 (weekly closes), -55% | Secondary source: an "AI-stock sell-off" ([technosight, substack](https://technosight.substack.com/p/kulicke-and-soffa-klic-q4-revenue)); not verified |
| Week of 2026-11-15 | -20.8% | Q4 release 2026-11-18: beat, but Q1 guide flat at $410M ([tickeron](https://tickeron.com/blogs/why-is-kulicke-soffa-industries-klic-stock-down-6-82-today-40907/); secondary, comparison only) |
| 2024-12-22 → 2025-03-30 | $47.76 → $29.12 close (low $26.63), -44% | not checked |
Real 3-year-scale drawdowns are -44% to -61%; the Bad case below (year-3 value about -60% from today before discounting) is in that range.

## Beta (measured)
104 weekly returns KLIC vs SPY, 2024-12-29..2026-12-21 (Massive `/v2/aggs/ticker/{T}/range/1/week`): **raw beta 1.68**, correlation 0.53. Model uses **1.45** (Blume adjustment 0.67 × 1.68 + 0.33 = 1.46, rounded down; ESTIMATE). Cost of equity 5.06% + 1.45 × 5.0% = **12.31%**. Levers 1.0 and 1.68 tested after the first run.

## Inputs (filed figures)
| Input | Value | Source |
|---|---|---|
| Price | **$60.62** (2026-12-21 close) | Massive grouped daily bar |
| Shares | **53.624M** diluted weighted, Q4 FY2026 (52.303M outstanding at 2026-10-03) | release income statement; balance sheet |
| Debt | **none** ("Total debt N/A"; only a bank guarantee, 10-K Note 10) | balance sheet |
| Cash + short-term investments | **$517.026M** (cash 329.026 + STI 188.000). Equity investments 13.3 and debt securities 10.0 left out (illiquid) | release balance sheet |
| net_debt_mn | **-517.03** | |
| Operating leases | $38.5M (6.556 + 31.980), left out of net debt (operating, as for other covered names) | balance sheet |
| Purchase obligations | $608.7M of inventory orders, mostly < 1 year (10-K liquidity): a downturn would turn some of these into write-downs (FY2025 had a $31.5M inventory write-down) | 10-K |
| Dividend | $0.205 a quarter, $0.82 FY2026, $32.2M paid | 10-K liquidity |
| Buybacks | $10.4M FY2026 (0.2M shares), $97.1M FY2025; $223.3M authorization left | 10-K |
| Tax rate | 21.1% FY2026 (48.935 / 231.528) | income statement |
| FY2027 capex guide | $30-34M (FY2026 $21.8M) | 10-K liquidity (company guidance) |

### Owner FCF history (OCF - capex - stock pay - after-tax interest income at 21%, $M)
| FY | Revenue | FCF (OCF - capex) | Stock pay | Interest income | Owner FCF | Margin |
|---|---|---|---|---|---|---|
| 2021 | 1,517.66 | 277.26 | 15.50 | 2.32 | 259.92 | 17.13% |
| 2022 | 1,503.62 | 367.20 | 18.99 | 7.12 | 342.59 | 22.78% |
| 2023 | 742.49 | 129.00 | 22.74 | 32.91 | 80.26 | 10.81% |
| 2024 | 706.23 | 14.89 | 26.89 | 34.23 | -39.04 | -5.53% |
| 2025 | 654.08 | 95.21 | 28.53 | 23.83 | 47.85 | 7.32% |
| 2026 | 1,182.94 | 50.10 | 26.86 | 18.11 | 8.93 | 0.76% |
FY2026 is low because receivables rose $241.8M and inventory $87.5M with the ramp (10-K liquidity); that build reverses in a downturn, which is why the cycle is averaged. FY2024-25 include cash costs of exiting the Electronics Assembly business.

## fcf0 (ESTIMATE: normalized)
**$108.82M = 9.199% × FY2026 revenue $1,182.94M**, where 9.199% = 5-year (FY2022-26) owner FCF 440.59 ÷ revenue 4,789.36. The 6-year average incl. FY2021 is 11.11% (tested as a lever). Interest income is taken out because the cash is in net debt (rule 12).
EV today: 60.62 × 53.624 − 517.03 = **$2,733.7M**; EV / fcf0 **25.1x**; on FY2026 actual owner FCF ~306x (meaningless at this point of the cycle).

## Build sheet (judgment; inputs fixed in `model.json` before the first run)
Year 1 = FY2027 (to ~2027-10), year 3 = FY2029. Payout of FCF 0.30 (dividends $42.9M a year at $0.82 × 52.3M ≈ 0.28-0.39 of normalized FCF).
| Scenario | Chance | Revenue growth y1 / y3 | FCF margin y3 | EV/FCF y3 | Share change a year | Arithmetic and reason |
|---|---|---|---|---|---|---|
| Bad | 25% | +15% / -35% | 4% | 18x | 0% | Cycle turns in mid-FY2027 like FY2022→23 (-51%): H1 near the guide (~$820M, mostly in backlog), H2 ~$540M → FY2027 1,360; FY2028 -10% → 1,224; FY2029 -35% → 796, near the FY2023-25 trough ($654-742M) plus consumables growth. Margin 4% = FY2023-25 average owner FCF margin (89.07 ÷ 2,102.80 = 4.2%). 18x: at the April 2025 low ($26.63) EV was roughly 18x FY2025 owner FCF (ESTIMATE). China capacity buying stops or export controls widen |
| Weak | 25% | +25% / -15% | 7% | 16x | -0.5% | FY2027 1,479 (H2 softer than H1); FY2028 +5% → 1,553; FY2029 -15% → 1,320. Margin below the 9.2% 5-year average because FY2027 working capital and capacity costs linger |
| Expected | 35% | +30% / -15% | 11% | 17x | -0.5% | FY2027 ≈ 4 × Q1 guide less some H2 softening: 1,538 (+30%); FY2028 +7.5% → 1,653; FY2029 -15% → 1,405, a little below the FY2021-22 peak: mid-cycle with secular growth from advanced packaging and Advanced Solutions. Margin 11%, between the 5-year 9.2% and the 6-year 11.1%, operating leverage on a larger base. Multiple below today's 25.1x on normalized FCF |
| Strong | 15% | +38% / +5% | 15% | 18x | -1% | AI and advanced-packaging demand holds: FY2027 1,632 (≈ Q1 run-rate × 4), FY2028 +21.5% → 1,983, FY2029 +5% → 2,082; margin 15%, below FY2021 (17.1%) and FY2022 (22.8%) peaks; buybacks resume at the FY2025 pace |
- **Multiples (judgment):** EV / owner FCF after stock pay and after interest income, the same basis as fcf0 (rule 22). Year-3 multiples sit below today's 25.1x because year-3 FCF in Expected and Strong is closer to the top of the cycle; Bad's 18x is on trough cash.
- **Cost of equity:** beta 1.45 (measured, Blume-adjusted), 12.31%.
- **Hand check (Expected, year 1):** revenue 1,182.94 × 1.30 = 1,537.8; margin 9.199% + (11% − 9.199%) / 3 = 9.80% → FCF ≈ 150.7.

## Eligibility and ethics (2026-12-22)
Not in `universe.never`: semiconductor assembly equipment; no gambling, lending, tobacco or weapons. Searches (web):
| Search | Result |
|---|---|
| SEC: "Kulicke and Soffa SEC enforcement OR settlement OR consent order OR penalty" | None found. A 2023 Corporation Finance comment letter on the FY2022 10-K (disclosure review, completed); a 2024 cybersecurity-incident 8-K/A. Not findings |
| Export (BIS): "Kulicke Soffa BIS export control violation penalty China" | None found for KLIC (results are Applied Materials, GlobalFoundries, TE Connectivity) |
| 10-K Item 3 Legal Proceedings | "ordinary, routine litigation"; nothing material |
FTC, CFPB and state AGs: not searched one by one (B2B equipment seller with no consumer business; rule 41 asks for one search per regulator: **not done this run**, open follow-up). **Conclusion:** no regulator finding of deceptive practice found; no `hold_reason`. 56% China revenue is an export-control risk (in Bad), not an ethics exclusion.

## Comparison only (never an input)
B. Riley Neutral, $70 target after Q4 (via [investing.com](https://ca.investing.com/news/stock-market-news/kulicke-and-soffa-stock-holds-at-neutral-as-demand-stays-resilient-93CH-4969152)).

## Levers tested after the first run (rule 69; model unchanged)
Card: **OVERVALUED, 19%** at correlation 0.6; 9% at 0 and 23% at 1, the verdict holds. Each lever alone, `python3 -m engine` on a scratch copy of `model.json`:
| Lever | Median fair value | Chance worth more than $60.62 |
|---|---|---|
| Model as filed | $37.18 | 19% |
| Beta 1.0 (cost of equity 10.06%) | $39.50 | 22% |
| Beta 1.68 (raw) | $36.06 | 17% |
| fcf0 on the 6-year margin 11.11% (131.39) | $37.54 | 19% |
| Every year-3 multiple +20% | $42.24 | 27% |
| Every year-3 multiple -20% | $32.08 | 10% |
| Bad 15%, Expected 45% | $41.84 | 22% |
| Every year-3 margin +3 points | $47.04 | 31% |
| Beta 1.0 + Bad 15%/Expected 45% + multiples +20% together | $50.77 | 37% |
No single lever, and not the three generous ones together, reaches FAIRLY VALUED above 37% or UNDERVALUED (75%). The year-3 FCF margin drives fair value most (rank correlation +0.95), then year-3 growth (+0.76). **Weakest input: the year-3 margin**, i.e. where FY2029 sits in the cycle; a filing cannot measure it. The price ($60.62) needs roughly the Expected case at a 10% cost of equity with no Bad case: it prices in that the AI-driven ball-bonder upswing does not reverse the way FY2022→23 did.

## Changes after the first run
None.
