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
| EV / FCF after stock pay today | 6.6x | computed |

## Build sheet (judgment, written before the first run)
Revenue flat; the risk is local-search traffic lost to AI answers. Bad: revenue -5%/yr, margin 7%, 6x. Expected: +1-2%, margin 11% (stock pay keeps falling), 10x. Strong: +4%, 13%, 13x. Buybacks 6-8% of shares a year, funded from FCF (the last 4 years cut shares 22%).
