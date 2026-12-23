# Connector check: market date 2026-12-22

## Scheduled run, Wednesday 2026-12-23 ~08:15 New York

| # | Call | Result |
|---|---|---|
| 0 | `tools/market_date.py` | 2026-12-22 Tuesday (New York now 2026-12-23 08:12) |
| 1 | MetricDuck `get_stock_price("MSFT")` | ✅ close $458.79 on 2026-12-22 (the market date, not after it) |
| 2 | MetricDuck `get_financials("MSFT", cashflow, quarterly, 1y)` | ✅ cash flow with filing links (10-Q 0001193125-26-436133) |
| 3 | Massive `/v2/aggs/ticker/MSFT/prev` | ✅ bar t=1797904800000 (session 2026-12-22, one day after the 2026-12-21 bar's t), close 458.91 |
| 4 | Web search | ✅ results returned (DUOL eligibility searches) |

Grouped bar `/v2/aggs/grouped/locale/us/market/stocks/2026-12-22`: 12,632 rows; 52 `master.csv` tickers found (LONN, MKTX absent as before). Saved `watchlist/prices/2026-12-22.csv`.
