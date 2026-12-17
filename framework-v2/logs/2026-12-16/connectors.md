# Connector check, market date 2026-12-16

## Scheduled run, Thursday 2026-12-17 ~08:02 New York

| # | Call | Result |
|---|---|---|
| 0 | `tools/market_date.py` | 2026-12-16 Wednesday (New York now 2026-12-17 08:02) |
| 1 | MetricDuck `get_stock_price("MSFT")` | ✅ close $421.64 on 2026-12-16 (the market date, not after it) |
| 2 | MetricDuck `get_financials("MSFT", cashflow, annual, 1y)` | ✅ cash flow with filing links (10-K 0001193125-26-323660) |
| 3 | Massive `/v2/aggs/ticker/MSFT/prev` | ✅ bar t=1797386400000 (session 2026-12-16, one day after 2026-12-15's 1797300000000), close 422.29, matching the grouped bar |
| 4 | Web search "MSFT investor relations" | ✅ results returned |

Grouped bar `/v2/aggs/grouped/locale/us/market/stocks/2026-12-16`: 12,732 rows, 53 of 54 `master.csv` tickers (LONN not on a US exchange bar, as before).
