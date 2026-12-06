# STC (Stewart Information Services Corp.): sources and build sheet

*Written 2026-12-06 (market date 2026-12-04, a Sunday run) by the scheduled daily run. Research only, not advice. Model type `growth` (owner FCF × year-3 EV/FCF), not `financial`: see "Why not the book model".*

Latest 10-Q: Q3 2026, [0000094344-26-000022](https://www.sec.gov/Archives/edgar/data/94344/000009434426000022/stc-20260930.htm) (filed 2026-11-04). Latest 10-K: FY2025, [0000094344-26-000007](https://www.sec.gov/Archives/edgar/data/94344/000009434426000007/stc-20251231.htm) (filed 2026-02-27). Statement figures from MetricDuck `get_financials` `raw_data`.

## What the company is
Third-largest-tier US title insurer (Stewart Title Guaranty, a Texas underwriter), with direct and agency title operations and a Real Estate Solutions segment (credit information, valuation, and Mortgage Contracting Services, MCS, bought in Q4 2025). Revenue follows home sales, refinancing and commercial deals.

## Why not the book model
| Item (2026-09-30) | $M | Source |
|---|---|---|
| Total equity | 1,673.617 (incl. NCI 9.660) | 10-Q balance sheet (MetricDuck) |
| Goodwill | 1,418.014 | 10-Q balance sheet; goodwill note |
| Intangibles | 291.377 | same |
| **Tangible equity** | **-35.774** = 1,673.617 - 1,418.014 - 291.377 | computed |
Tangible book is negative after the acquisitions (goodwill was $1,084.1M at 2024-12-31 and $1,271.958M at 2025-12-31; 9M 2026 added $120.3M from acquisitions and $25.7M of MCS purchase-accounting adjustments). P/TBV has no base, so the screen's "P/TBV 0.89" (triage 2026-11-28) was a P/B proxy and does not hold. Rule 15: a capital-light financial is valued on owner cash flow.

## Inputs (filed figures)
| Input | Value | Source |
|---|---|---|
| Price | **$45.52** (2026-12-04 close) | Massive grouped daily bar 2026-12-04 (`watchlist/prices/2026-12-04.csv`) |
| Shares | **30.976M** diluted weighted Q3 2026 (30,526,460 outstanding at 2026-09-30) | 10-Q via MetricDuck |
| Debt | **$654.9M**: senior notes $446.6M, line of credit $208.0M ($89.5M undrawn), 1031 notes $0.2M | 10-Q MD&A liquidity |
| Parent and unregulated cash | **$41.8M** | 10-Q MD&A liquidity |
| Statutory reserve funds | $507.8M in investments + $3.7M in cash; not available for claims or the parent | same |
| Claims reserves | known $74.1M + IBNR $447.4M = $521.5M | same |
| Underwriter cash and investments outside reserves | $204.6M (for underwriter operations, claims and acquisitions) | same |
| **Net debt** | **$613.1M** = 654.9 - 41.8. Reserve funds and underwriter investments are not counted: they back the $521.5M of claims reserves, and their income is already in operating cash flow | judgment |
| Dividends Guaranty → parent | none in 9M 2026 ($50.0M in 9M 2025); ordinary limit about $165.4M (20% of surplus, 2025-12-31) | same |
| Revenue TTM | **$3,371.8M** = 790.555 + 781.307 + 899.238 + 900.679 (Q4 2025..Q3 2026) | MetricDuck quarterly income |
| Operating cash flow TTM | $192.161M = 89.542 - 4.490 + 60.499 + 46.610 | MetricDuck quarterly cash flow |
| Capex TTM | $90.116M = 27.244 + 16.442 + 25.453 + 20.977 | same |
| Stock pay TTM | $18.103M = 4.144 + 4.171 + 5.713 + 4.075 | same |
| Interest expense | Q3 2026 $7.618M; 9M 2026 $22.685M (9M 2025 $14.812M) | 10-Q XBRL `InterestExpenseOperating` |
| NCI distributions | 9M 2026 $10.133M (9M 2025 $10.371M) | 10-Q XBRL |
| Net income to STC | TTM $120.8M = 36.277 + 16.964 + 37.217 + 30.321 | MetricDuck |
| Dividend | $0.55 a quarter from Q3 2026 ($2.20 a year, about $68.1M at 30.976M shares) | MetricDuck cash flow; 10-Q ($1.60 a share paid in 9M 2026) |
| Acquisitions cash | 9M 2026 $134.1M; 9M 2025 $38.6M; Q4 2025 investing outflow $276.5M (MCS) with financing inflow $319.9M | 10-Q liquidity; MetricDuck |

### Owner FCF history (operating cash flow - capex - stock pay, $M; margin on revenue)
| Year | OCF | Capex | Stock pay | Owner FCF | Margin |
|---|---|---|---|---|---|
| 2021 | 390.291 | 39.799 | 11.966 | 338.5 | 10.24% (refinancing boom) |
| 2022 | 191.860 | 47.948 | 12.282 | 131.6 | 4.29% |
| 2023 | 83.042 | 37.791 | 10.920 | 34.3 | 1.52% (trough) |
| 2024 | 135.609 | 40.468 | 13.564 | 81.6 | 3.28% |
| 2025 | 205.688 | 73.409 | 17.100 | 115.2 | 3.94% |
| TTM | 192.161 | 90.116 | 18.103 | 83.9 | 2.49% |
5-year average 4.65%; 2022-2025 average (without the 2021 boom) 3.26%. Source: 10-Ks via MetricDuck annual cash flow.

## fcf0 (ESTIMATE)
**$93.3M (2.77% of TTM revenue)** = 83.9 (TTM owner FCF) + 22.9 (after-tax interest: Q3 interest $7.618M × 4 = $30.5M × (1 - 25%); net debt is subtracted separately, so interest is added back) - 13.5 (NCI distributions: 9M 2026 $10.133M × 4/3, ESTIMATE).
- Tax rate 25% (ESTIMATE): Q3 2026 tax = 45.557 pretax - 30.321 to STC - 3.606 to NCI = 11.630, 25.5% of pretax.
- TTM is near a cyclical low: NAR existing home sales 3.99M (September 2026, -2% YoY); 30-year mortgage 6.7% in Q3, above 7.0% at quarter end; Fannie Mae/MBA expect Q4 2026 originations -23% and home sales -5% YoY (10-Q MD&A, operating environment). Capex doubled from $40.5M (2024) to $90.1M (TTM): technology and enterprise systems (10-Q MD&A).
- EV / fcf0 today: (45.52 × 30.976 + 613.1) / 93.3 = 2,023.1 / 93.3 = 21.7x on near-trough cash flow.

## Growth
- Bought growth: goodwill +$120.3M from 2026 deals; Real Estate Solutions revenue +70% in 9M 2026, "primarily driven by our recently acquired MCS business" (10-Q). Title revenue organic growth is small: direct title +7% in 9M 2026 (commercial domestic +21%, non-commercial domestic +3%); Q3 total orders opened -2% (purchase -4%, refinance -19%, commercial +23%).
- Scenario growth is organic only; cash spent on future deals is not modelled (the engine keeps unpaid FCF as cash).

## Build sheet (judgment, written before the first run; inputs frozen after it)
| Scenario | Chance | Revenue growth y1 / y3 | Owner FCF margin y3 | EV/FCF y3 | Share change a year | Dividend share of FCF | Arithmetic and reason |
|---|---|---|---|---|---|---|---|
| Bad | 25% | -8% / 0% | 2.0% | 11x | +1% | 100% | Mortgage rates stay above 7%, Q4 2026 originations -23% runs into 2027; margin falls toward the 2023 trough (1.52% owner FCF, ~1.8% with the interest add-back); dividend held at ~$68M so all FCF is paid; deals paid partly in stock. Market pays a trough multiple on trough cash |
| Weak | 30% | -3% / +3% | 2.8% | 14x | +0.5% | 80% | Volumes flat to down in year 1, home-price growth only; margin stays at today's 2.77%; multiple below today's 21.7x on trough FCF |
| Expected | 30% | +2% / +6% | 3.6% | 16x | +0.3% | 55% | Gradual recovery; margin back to the 2022-2025 average (3.26%) plus the interest/NCI adjustment (+0.28 pt) ≈ 3.5%, a little higher with commercial strength and MCS; stock pay dilution ~0.3% a year |
| Strong | 15% | +6% / +10% | 4.6% | 19x | 0% | 45% | Rates fall, refinancing and purchase volumes recover; margin near the 5-year average (4.65%, which includes the 2021 boom) |
- **Multiples (judgment):** EV / owner FCF after stock pay; today 21.7x on near-trough cash, 17.1x on a 3.5% normalized margin (2,023.1 / (3,371.8 × 3.5%)). The year-3 multiples sit below today's because year-3 cash is closer to normal.
- **Payout:** dividend $68.1M a year against FCF of roughly $75M (Bad) to $170M (Strong) in year 3: payout shares chosen to keep the dividend about flat in dollars.
- **Cost of equity:** beta 1.0 (house floor; measured 0.46 at correlation 0.23), 10.06%. No premium.
- **Base case check (hand arithmetic):** Expected revenue y3 = 3,371.8 × 1.02 × 1.04 × 1.06 = 3,791; FCF = 136.5; EV = 2,184; net debt falls by kept FCF (~$70M) to ~$543M; equity ≈ $1,641M / 31.26M shares = $52.5 plus ~$6.6 of dividends = $59.1; ÷ 1.1006³ (1.333) = $44.3, about today's price.

## Price history
Close $77.18 on 2024-12-09 (2-year high), low $41.62, $45.52 on 2026-12-04 (-41% from the high); 20 sessions earlier $48.99 (-7%, under rule 10's 15% trigger). Massive daily bars 2024-12-04..2026-12-04. The fall is not explained by reported earnings (net income rose from $73.3M in 2024 to $115.5M in 2025, TTM $120.8M); the 10-Q points to mortgage rates above 7% and the highest 10-year yield since 2022. Not further checked.

## Eligibility and ethics (2026-12-06)
Not in `universe.never`: title insurance, no gambling, lending, tobacco or weapons. Searches (web, one regulator per search):
| Search | Result |
|---|---|
| "Stewart Information Services SEC enforcement action" | No SEC action found. Violation Tracker lists 26 records since 2000, $9.83M in total, mostly state insurance matters |
| "Stewart Title CFPB consent order" | No CFPB action against Stewart found (actions against other title firms: Meridian Title 2017, Stonebridge, Lighthouse Title) |
| "Stewart Title Guaranty insurance department consent order fine 2024 2025" | **Texas TDI consent order 2025-9573, 2025-10-24** (read in full, see below). Alaska D24-06 (2024): stipulated order on an unlicensed former title officer listed on Stewart's website (licensing, read) |
| "Stewart Title attorney general settlement deceptive" | New York AG 2022: $2.5M over no-poach agreements (labor/antitrust, not deception); California 2002 $50M escrow-advertising settlement (six title companies, outside the 3-year window); Missouri 2012 stipulation (outside the window) |
| "Stewart Information Services FTC" | Only the 2019 FTC challenge to Fidelity National's planned purchase of Stewart (merger abandoned; complaint dismissed): competition, not conduct |
| 10-Q legal note (Q3 2026) | Ordinary-course claims; "various other administrative actions, investigations and inquiries into its business conduct in certain of the states"; none named, none material |

**Texas TDI order 2025-9573** ([PDF](https://tdi.texas.gov/commissioner/disciplinary-orders/documents/20259573.pdf), Stewart Title Company, TDI enforcement file 34847, $75,000 administrative penalty, consent with waiver). Findings of fact include:
- Consumers signed waivers indicating Stewart or its affiliated agents could earn money on escrow funds, "however the disclosure said the funds would be maintained in a non-interest-bearing account"; at least $528,039.79 of interest from accounts of at least 14 affiliated title agents was moved to Stewart's operating account in 2023; interest-bearing escrow accounts were discontinued in February 2024.
- Settlement statements "improperly included charges for electronic document delivery fees" on top of the escrow fee and premium (Stewart: courier fees miscoded by software defaults).
- Commingled escrow and operating funds (Prosperity Title, 25 files 2020-2023); unlicensed people signing escrow checks; three individuals "submitted false information" on appointment forms; at least 1,589 policies not issued within 90 days.
- Conclusions of law cite escrow accounting (TEX. INS. CODE § 2651.301), licensing (§§ 2652.001, 2652.051), disclosure and rate rules and RESPA Section 3500.15; no deceptive-trade-practice statute (Chapter 541) is cited.

**Conclusion:** a regulator finding within 3 years whose facts include a misleading consumer disclosure and unauthorized fees, but which is not framed as deceptive practice. Rule 24/32: this is the user's call, so the model carries a `hold_reason` (board ⚑) and the question goes in the handoff.

## Levers tested after the first run (rule 69; model unchanged)
The card says the verdict rests on the correlation judgment (29% at 0.6; 19%, OVERVALUED, at 0; 31% at 1). Other levers, each alone, run with `python3 -m engine` on a scratch copy of `model.json`:
| Lever | Median fair value | Chance worth more than $45.52 |
|---|---|---|
| Model as filed | $29.64 | 29% |
| Every year-3 multiple +2x | $34.83 | 36% |
| Every year-3 multiple -20% | $22.25 | 17% (OVERVALUED) |
| Bad 15%, Expected 40% | $35.29 | 35% |
| Count the $204.6M underwriter cash as net cash | $34.58 | 34% |
| Measured beta 0.46 (cost of equity 7.36%) | $31.94 | 32% |
None comes near UNDERVALUED (75%). Leverage drives the wide range: net debt of $613.1M is 30% of EV, so the Bad case ($6.19) loses most of the equity.

## Changes after the first run
None.
