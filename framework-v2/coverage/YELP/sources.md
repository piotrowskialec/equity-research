# YELP sources (Yelp Inc.), collected 2026-12-02

| Item | Value | Source |
|---|---|---|
| Close | $19.61 on 2026-12-01 | Massive `/v1/open-close/YELP/2026-12-01` |
| Shares | 54.47M | MetricDuck company overview (latest 10-Q, 2026-09-30) |
| Revenue TTM | $1,470M (+0.07% YoY) | MetricDuck overview, TTM to 2026-09-30 |
| FCF TTM | $263.03M | MetricDuck overview (OCF $318.07M - capex $55.04M) |
| Stock pay TTM | $108.212M | MetricDuck `stock_comp` TTM, 10-Q [0001345016-26-000075](https://www.sec.gov/Archives/edgar/data/1345016/000134501626000075/yelp-20260930.htm) |
| **fcf0 (FCF after stock pay)** | **$154.82M** = 263.03 - 108.21 (10.5% of revenue) | computed |
| Cash and equivalents | $119.84M at 2026-09-30 | 10-Q 0001345016-26-000075 |
| Debt | $75.0M | MetricDuck overview |
| Net debt | -$44.84M = 75.0 - 119.84. ESTIMATE: any marketable securities are left out (MetricDuck shows cash + short-term investments $0, a data gap); a conservative omission | computed |
| History | FCF FY2022-25: $160M, $279M, $248M, $324M; stock pay $156M, $173M, $158M, $134M; shares 69.8M (FY22) -> 54.5M | 10-Ks via MetricDuck `get_financials` |
| Workforce reduction | ~5% of full-time staff; cash severance charges $14-16M, mostly Q4 2026 and Q1 2027; savings mostly reinvested; FY2026 guidance unchanged (revenue $1.455-1.460B, adj. EBITDA $320-325M) | 8-K [0001345016-26-000077](https://www.sec.gov/Archives/edgar/data/1345016/000134501626000077/0001345016-26-000077-index.htm), Item 8.01, 2026-11-18 (Issuer-published). Read 2026-12-17; missed on 2026-12-02 |
| EV / FCF after stock pay today | 6.6x | computed |

## Build sheet (judgment, written before the first run)
Revenue flat; the risk is local-search traffic lost to AI answers. Bad: revenue -5%/yr, margin 7%, 6x. Expected: +1-2%, margin 11% (stock pay keeps falling), 10x. Strong: +4%, 13%, 13x. Buybacks 6-8% of shares a year, funded from FCF (the last 4 years cut shares 22%).

## Re-value 2026-12-17 (price $17.49, 2026-12-16 close)
- **Change:** one adjustment, -$15.0M ($0.28 a share): the midpoint of the 2026-11-18 8-K's severance charges, pre-tax (ESTIMATE; tax shield ignored, conservative). No FCF uplift is modelled because the company says it will reinvest most of the savings. Price moved to the 2026-12-16 close. Nothing else changed. The latest 10-Q (0001345016-26-000075) is still the newest periodic filing.
- **Result:** UNDERVALUED\* 75.5% (without the adjustment, at the same close) -> **FAIRLY VALUED 74%** (median $24.21). The 2026-12-16 UNDERVALUED call was a threshold call that a $0.28 cost reverses.

### Lever test (rule 69), engine seed 42, at $17.49 with the adjustment
| Lever | Median fair value | Chance worth more | Corr 0 / 1 | Verdict |
|---|---|---|---|---|
| Model as is (with the severance adjustment, $17.49) | $24.21 | 74% | 86% / 70% | FAIRLY VALUED |
| Chances: 5 pts Expected -> Bad | $22.78 | 70% | 82% / 66% | FAIRLY VALUED |
| Chances: 10 pts Expected -> Bad | $21.43 | 65% | 77% / 61% | FAIRLY VALUED |
| Chances: 5 pts Strong -> Weak | $23.06 | 72% | 84% / 68% | FAIRLY VALUED |
| Year-3 multiple -1 turn, every scenario | $22.10 | 67% | 77% / 65% | FAIRLY VALUED |
| Year-3 multiple -2 turns, every scenario | $19.97 | 60% | 65% / 60% | FAIRLY VALUED |
| Year-3 multiple +1 turn | $26.33 | 81% | 92% / 74% | UNDERVALUED |
| Buybacks halved (share change x0.5) | $23.78 | 74% | 85% / 69% | FAIRLY VALUED |
| No buybacks (share change 0) | $23.38 | 73% | 85% / 69% | FAIRLY VALUED |
| Year-3 margin -1 pt, every scenario | $21.86 | 66% | 75% / 65% | FAIRLY VALUED |
| Growth -2 pts a year, every scenario | $22.86 | 70% | 81% / 67% | FAIRLY VALUED |
| Bad case harsher: -10%/yr, 5% margin, 5x | $23.07 | 65% | 69% / 67% | FAIRLY VALUED |

Reading: the verdict sits on the 75% line. Only a year-3 multiple one turn higher (every scenario) brings it back over; every downward move of one lever (5 chance points, one multiple turn, one margin point) takes it to 65-72%. No lever puts it near OVERVALUED: P10 of every test stays above $11. Conclusion: FAIRLY VALUED with a positive tilt (median 38% above the price); not enough evidence for UNDERVALUED.
