# Connector check: market date 2026-12-28

## Scheduled run, Tuesday 2026-12-29 ~08:05 New York

| # | Call | Result |
|---|---|---|
| 0 | `tools/market_date.py` | 2026-12-28 Monday (New York now 2026-12-29 08:02) |
| 1 | MetricDuck `get_stock_price("MSFT")` | ✅ close $463.73 on 2026-12-28 (the market date, not after it) |
| 2 | MetricDuck `get_financials("MSFT", cashflow, 1y)` | ✅ quarterly cash flow with filing links (10-Q 0001193125-26-436133) |
| 3 | Massive `/v2/aggs/ticker/MSFT/prev` | ✅ bar t=1798423200000 (session 2026-12-28), close 463.73 |
| 4 | Web search | ✅ results returned (EIKN eligibility searches) |

Grouped bar `/v2/aggs/grouped/locale/us/market/stocks/2026-12-28`: 12,679 rows; 52 `master.csv` tickers found (LONN, MKTX absent as before). Saved `watchlist/prices/2026-12-28.csv`; table expires with the workspace.
