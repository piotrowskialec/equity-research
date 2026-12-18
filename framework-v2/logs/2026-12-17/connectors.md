# Connector check, market date 2026-12-17

## Scheduled run, Friday 2026-12-18 ~08:02 New York

| # | Call | Result |
|---|---|---|
| 0 | `tools/market_date.py` | 2026-12-17 Thursday (New York now 2026-12-18 08:02) |
| 1 | MetricDuck `get_stock_price("MSFT")` | ✅ close $439.46 on 2026-12-17 (the market date, not after it) |
| 2 | MetricDuck `get_financials("MSFT", cashflow, quarterly, 1y)` | ✅ cash flow with filing links (10-Q 0001193125-26-436133) |
| 3 | Massive `/v2/aggs/ticker/MSFT/prev` | ✅ bar t=1797472800000 (session 2026-12-17, one day after 2026-12-16's 1797386400000), close 439.2, matching the grouped bar |
| 4 | Web search | ✅ results returned (JANX searches) |

Grouped bar `/v2/aggs/grouped/locale/us/market/stocks/2026-12-17`: 12,739 rows, 53 of 54 `master.csv` tickers (LONN not on a US exchange bar, as before).
