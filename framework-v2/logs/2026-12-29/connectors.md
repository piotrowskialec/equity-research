# Connector check: market date 2026-12-29

## Scheduled run, Wednesday 2026-12-30 ~08:05 New York

| # | Call | Result |
|---|---|---|
| 0 | `tools/market_date.py` | 2026-12-29 Tuesday (New York now 2026-12-30 08:02) |
| 1 | MetricDuck `get_stock_price("MSFT")` | ✅ close $461.80 on 2026-12-29 (the market date, not after it) |
| 2 | MetricDuck `get_financials("MSFT", cashflow, 1y)` | ✅ quarterly cash flow with filing links (10-Q 0001193125-26-436133) |
| 3 | Massive `/v2/aggs/ticker/MSFT/prev` | ✅ bar t=1798509600000 (session 2026-12-29), close 461.84 |
| 4 | Web search "MSFT investor relations" | ✅ results returned |

Grouped bar `/v2/aggs/grouped/locale/us/market/stocks/2026-12-29`: 12,649 rows; 52 `master.csv` tickers found (LONN, MKTX absent as before). Saved `watchlist/prices/2026-12-29.csv` (LF); table dropped.
