# DUOL (Duolingo, Inc.): sources and build sheet

*Written 2026-12-23 (market date 2026-12-22) by the scheduled daily run. Research only, not advice. Model type `growth` on trailing-twelve-month (Q4 2025-Q3 2026) **owner FCF on a full-tax basis**. This file was written to disk before any engine run.*

Latest 10-K: FY2025, [0001628280-26-012494](https://www.sec.gov/Archives/edgar/data/1562088/000162828026012494/duol-20251231.htm) (filed 2026-02-27). Latest 10-Q: Q3 2026, [0001628280-26-069692](https://www.sec.gov/Archives/edgar/data/1562088/000162828026069692/duol-20260930.htm) (filed 2026-11-04). Q3 2026 shareholder letter: 8-K [0001628280-26-069474](https://www.sec.gov/Archives/edgar/data/1562088/000162828026069474/duol-20261103.htm) (2026-11-03). Statement figures from MetricDuck `get_financials` / `get_metric_history` `raw_data` and the letter's tables (`get_filing_section`).

## Filings since the 10-K (2026-12-17 lesson)
| Filed | Form | Accession | What | In the model? |
|---|---|---|---|---|
| 2026-05-04 / 05-05 | 8-K 2.02 / 10-Q | 0001628280-26-029790 / -029976 | Q1 2026 | Yes (TTM) |
| 2026-06-05 | 8-K 5.07 | 0001628280-26-041280 | Annual meeting votes | Not read; no financial input |
| 2026-08-05 / 08-06 | 8-K 2.02 / 10-Q | 0001628280-26-053299 / -053603 | Q2 2026 | Yes (TTM) |
| 2026-08-10 | 8-K 5.02 | 0001628280-26-055015 | Officer change (not read this run) | No |
| 2026-08-19 | 8-K 7.01 | 0001628280-26-057818 | Reg FD (no text in MetricDuck; not read) | No |
| 2026-11-03 / 11-04 | 8-K 2.02 / 10-Q | -069474 / -069692 | Q3 2026 and guidance | Yes |
`list_filings` (1 year) checked 2026-12-23; nothing after 2026-11-04.

## What the company is (Q3 2026 letter)
Mobile learning app (languages, plus math, music, chess). Q3 2026: **DAUs 64.9M (+29%)**, MAUs 153.1M (+13%), **paid subscribers 13.1M (+14%)**, total bookings $316.1M (+12%), subscription bookings $278.4M (+16%), revenue $309.0M (+14%): subscription $270.0M (+18%), advertising $20.8M (-1%), Duolingo English Test $9.9M (+2%), in-app purchases $6.9M (-38%). Gross margin 72.9%.
- **Guidance (company, a claim):** FY2026 bookings $1,296M (+12%), revenue $1,221M (+18%), Adjusted EBITDA $323M (26.5%); Q4 bookings $382M (+13%), revenue $322M (+14%), gross margin 72.0% (AI feature rollout). Stock pay ~14% of revenue; dilution from grants before buybacks 3.5-4.0% a year; tax rate 23-25%.
- **Strategy (management's words):** 2026 put "teaching better and user growth" first; monetization "gradually". Duolingo Max (top tier) sunset; unlimited AI Video Call moves into Super. Revenue lags bookings because subscriptions are recognized over ~12 months, so revenue growth falls toward bookings growth (~12-13%) in 2027 unless bookings accelerate.
- **Buybacks:** $400M program (February 2026); 781,439 shares for $82.0M through 2026-10-30.

## Price history (rule 10)
Massive weekly bars 2024-12-22..2026-12-21: high **$544.93** (week of 2025-05-11), low **$87.89** (week of 2026-04-05): **-84%** in 11 months. Then +96% to **$172.66** on 2026-12-22 (Massive grouped bar, `watchlist/prices/2026-12-22.csv`). Last 20 trading days: $161.30 (week of 2026-11-29) → $172.66, +7%: no move over 15% to explain.
| Window | Move | Reported cause |
|---|---|---|
| 2025-05 → 2026-04 | $544.93 → $87.89 | Slower user growth while ads, upsells and AI content were added to the free app (allegations in the securities class action, class period 2025-05-02..2026-02-26; [Fast Company](https://fastcompany.com/91652528/duolingo-ai-push-made-app-worse-tanked-stock-lawsuit-says), secondary); up to -22% on 2026-02-27 after the FY2025 release warned of slower earnings growth (web search summary; secondary, not verified) |
| 2026-04 → 2026-12 | +96% | DAU growth re-accelerated (Q2 +23%, Q3 +29%) |
The Bad case (fair value ~$60, -65%) is milder than the real -84% fall, which started from ~100x+ owner FCF; today's starting multiple is 44x.

## Beta (measured)
104 weekly returns DUOL vs SPY, 2024-12-22..2026-12-21 (Massive `/v2/aggs/ticker/{T}/range/1/week`): **raw beta 1.22**. Model uses **1.15** (Blume: 0.67 × 1.22 + 0.33 = 1.147, rounded; ESTIMATE, the KLIC method). Cost of equity 5.06% + 1.15 × 5.0% = **10.81%**.

## Inputs (filed figures)
| Input | Value | Source |
|---|---|---|
| Price | **$172.66** (2026-12-22 close) | Massive grouped daily bar |
| Shares | **50.8M** fully diluted at 2026-09-30 (47.1M outstanding + 0.6M founder PSUs + 0.4M option effect + 2.6M RSUs) | Q3 letter, "Dilutive securities" |
| Debt | **none** | 10-Q balance sheet |
| Cash + investments | **$1,484.02M** = cash 1,239.607 + short-term 134.294 + long-term investments 110.120 | 10-Q balance sheet 2026-09-30 |
| net_debt_mn | **-1,484.02** | |
| Deferred revenue | $513.6M (prepaid subscriptions; the cash above includes it: normal for a subscription business while bookings grow, a cash drain if they shrink, which is in Bad) | balance sheet |
| Operating leases | $84.2M long-term, left out of net debt (operating, as for other covered names) | balance sheet |
| Deferred tax asset, net | $203.605M (was $227.339M at 2025-12-31; released from valuation allowance Q3 2025, $222.7M benefit) | balance sheet; Q3 letter |
| Proposed legal settlement | ~$5.0M accrued in 2026, rest funded by insurance; case not named | 10-Q Note 10 |
| Securities class action | City of Dearborn Heights v. Duolingo, 26-cv-02197 (W.D. Pa., filed 2026-10-07), 10(b)/20(a); no accrual | 10-Q Note 13 |

### TTM owner FCF (Q4 2025 + Q1-Q3 2026, $M)
| Line | Value | Source / arithmetic |
|---|---|---|
| Revenue | **1,182.296** | 282.868 + 291.967 + 298.454 + 309.007 (`get_metric_history revenues`) |
| Operating cash flow | 435.753 | 9M 2026 328.475 + FY2025 387.823 − 9M 2025 280.545 |
| Purchases of PP&E | −28.728 | 9M 2026 18.001 + (FY2025 18.096 − 9M 2025 7.369) |
| Capitalized software and intangibles | −12.524 | **ESTIMATE**: Q3 2026 3.131 × 4 (other quarters not pulled) |
| FCF, company basis | 394.501 | (company Q3 FCF $75.3M ties: 89.444 − 3.131 − 10.973) |
| Stock pay | −156.596 | 47.477 + 38.210 + 34.647 + 36.262 (`stock_comp`) |
| Deferred-tax add-back | −36.484 | 9M 2026 +23.727 + Q4 2025 (FY2025 −226.729 − 9M 2025 −239.486 = +12.757): taxes booked but not paid, using the DTA. Removed so fcf0 is fully taxed (rule 25); the DTA is added back once as an adjustment |
| After-tax interest income | −36.56 | (9M 2026 36.1 + Q4 2025 **12.0 ESTIMATE**, 9M 2025 33.6 ÷ 3 ≈ 11.2 rising) × (1 − 24%) (rule 12: cash is in net debt) |
| **fcf0 (owner FCF)** | **164.86** | margin **13.94%** |
EV today: 172.66 × 50.8 − 1,484.02 = **$7,287.1M**; EV / fcf0 **44.2x**; EV / company FCF 18.5x (not comparable: before stock pay, rule 22).
Cross-check: FY2025 owner FCF before any cash tax ≈ (369.727 − 137.437 − ~34 after-tax interest) ÷ 1,037.589 ≈ 19% (ESTIMATE, capitalized software not taken out); 2026 margins fell with R&D +25% (9M), advertising +$21.7M, AI costs and the DAU bonus ($11.4M Q3).

## Adjustment
DTA $203.6M × 50% = **+$101.8M** (ESTIMATE). Why half: part of the DTA reverses only slowly (deferred revenue, stock pay, capitalized R&D) and the shield is used over ~5 years at the TTM pace ($36.5M a year); the split was not checked in the tax note (open follow-up).

## Build sheet (judgment; inputs fixed in `model.json` before the first run)
Year 1 = the 12 months to 2027-09, year 3 to 2029-09. No dividend.
| Scenario | Chance | Revenue growth y1 / y3 | FCF margin y3 | EV/FCF y3 | Share change a year | Arithmetic and reason |
|---|---|---|---|---|---|---|
| Bad | 20% | +10% / +2% | 11% | 14x | 0% | AI tutors (general chatbots with voice) make paid tiers easy to skip; the 2026 DAU surge proves bought with partnerships and a free-first product; bookings growth falls from 12% to ~5% and then ~0: revenue 1,182 → 1,301 → ~1,380 → ~1,406. Margin 11%, below today's 13.9%, as AI serving costs rise and the deferred-revenue float stops growing. 14x: a no-growth consumer app |
| Weak | 25% | +12% / +7% | 15% | 20x | 0% | Revenue converges to bookings growth (~12%) then slows; 1,182 → 1,324 → ~1,449 → ~1,551. Margin back a little above today as 2026 investment levels off; buybacks only offset grants |
| Expected | 40% | +15% / +12% | 19% | 25x | -0.5% | Revenue 1,182 → 1,360 (≈ FY2026 guide 1,221 × ~1.12 with Q4 bookings +13% and subscription bookings +16%) → ~1,543 → ~1,728. Margin 19%: back to the FY2025 level (~19% before cash tax) with tax now paid, from operating leverage (adj. EBITDA margin 29.5% in Q3 2025 vs 25.5% now). 25x on a 12%-growing, net-cash subscription business; buybacks at the program pace |
| Strong | 15% | +18% / +16% | 23% | 30x | -1% | DAU growth (+29%) turns into bookings growth of high teens; Video Call lifts Super pricing; revenue ~1,893 in year 3; margin 23%; 30x |
- **Multiples (judgment):** EV / owner FCF after stock pay, after interest income and fully taxed: the fcf0 basis (rule 22). All year-3 multiples sit below today's 44.2x.
- **Cost of equity:** beta 1.15 (measured, Blume-adjusted), 10.81%.
- **Hand check (Expected, year 1):** revenue 1,182.30 × 1.15 = 1,359.6; margin 13.94% + (19% − 13.94%) / 3 = 15.63% → FCF ≈ 212.6.

## Eligibility and ethics (2026-12-23)
Not in `universe.never`: education app; no gambling, lending, tobacco or weapons. Searches (web, one regulator each, rule 41):
| Search | Result |
|---|---|
| FTC: "FTC Duolingo order OR complaint" | None for Duolingo. The September 2025 ed-tech cancellation case ($7.5M) is Chegg ([FTC via Mealey's](https://www.mealeys.com/mealeys/articles/2388731)), not Duolingo |
| SEC: "SEC enforcement action Duolingo" | None found; only the private securities class action |
| State AGs: "Duolingo attorney general settlement subscription auto-renewal"; "Pennsylvania attorney general Duolingo" (home state); "California attorney general Duolingo" | None found |
| Children's privacy (FTC COPPA): "Duolingo COPPA children's privacy regulator fine" | None found; third-party commentary only |
| The 2026 ~$5.0M proposed settlement (10-Q Note 10): "Duolingo 2026 legal settlement class action $5 million" | Not identified. Insurance-funded, so likely a private suit; **open follow-up**: read the 10-Q/10-K text naming it |
| 10-Q Item 1 Legal Proceedings | "not currently party to any material legal proceedings" |
CFPB not relevant (no lending). Foreign regulators (EU data protection authorities) not searched: the 10-K legal note names none. **Conclusion:** no regulator finding of deceptive practice found; no `hold_reason`. The securities class action is an allegation, not a finding.

## Levers tested after the first run (rule 69; model unchanged)
Card: **OVERVALUED, 21%** at correlation 0.6; 9% at 0 and **27% at 1 (FAIRLY VALUED)**: the verdict rests on the correlation judgment (board \*). Each lever alone, `python3 -m engine` on a scratch copy of `model.json`:
| Lever | Median fair value | Chance worth more than $172.66 |
|---|---|---|
| Model as filed | $124.12 | 21% |
| Beta 1.0 (cost of equity 10.06%) | $126.63 | 22% |
| Beta 1.22 (raw) | $122.97 | 20% |
| Every year-3 multiple +20% | $142.23 | 33% |
| Every year-3 multiple -20% | $105.94 | 7% |
| Every year-3 margin +3 points | $141.65 | 31% |
| Bad 10%, Expected 50% | $136.23 | 25% |
| No tax normalization (fcf0 201.34, no DTA adjustment) | $122.74 | 20% |
| Beta 1.0 + Bad 10%/Expected 50% + multiples +20% together | $159.87 | 42% |
Single levers move the chance between 7% and 33%; the three generous ones together reach 42% (FAIRLY VALUED), never 75%. Top drivers: year-3 margin (+0.88) and year-3 multiple (+0.87). **Weakest input: the year-3 margin** (19% Expected) - whether 2026's investment year (R&D +25%, AI costs, DAU bonus) gives way to operating leverage; a filing can't measure it. The price ($172.66) needs about the Strong case's 30x multiple on the Expected cash flows, or Expected with margins near 23%.

## Changes after the first run
None.
