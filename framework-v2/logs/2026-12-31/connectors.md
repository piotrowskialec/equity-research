# Connector check: market date 2026-12-31

## Scheduled run, Friday 2027-01-01 ~08:05 New York

| # | Call | Result |
|---|---|---|
| 0 | `tools/market_date.py` | 2026-12-31 Thursday (New York now 2027-01-01 08:02) |
| 1 | MetricDuck `get_stock_price("MSFT")` | ✅ close $457.38 on 2026-12-31 (the market date, not after it) |
| 2 | MetricDuck `get_financials("MSFT", cashflow, 1y)` | ✅ quarterly cash flow with filing links (10-Q 0001193125-26-436133) |
| 3 | Massive `/v2/aggs/ticker/MSFT/prev` | ✅ bar t=1798682400000 (session 2026-12-31), close 457.31 |
| 4 | Web search "MSFT investor relations" | ✅ results returned |

Grouped bar `/v2/aggs/grouped/locale/us/market/stocks/2026-12-31`: 12,668 rows; 52 `master.csv` tickers found (LONN, MKTX absent as before). Saved `watchlist/prices/2026-12-31.csv` (LF). Table dropped.
