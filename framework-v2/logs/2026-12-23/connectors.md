# Connector check: market date 2026-12-23

## Scheduled run, Thursday 2026-12-24 ~08:05 New York

| # | Call | Result |
|---|---|---|
| 0 | `tools/market_date.py` | 2026-12-23 Wednesday (New York now 2026-12-24 08:02) |
| 1 | MetricDuck `get_stock_price("MSFT")` | ✅ close $460.10 on 2026-12-23 (the market date, not after it) |
| 2 | MetricDuck `get_financials("MSFT", cashflow, annual, 1y)` | ✅ cash flow with filing links (10-K 0001193125-26-323660) |
| 3 | Massive `/v2/aggs/ticker/MSFT/prev` | ✅ bar t=1797991200000 (one day after the 2026-12-22 bar's 1797904800000: session 2026-12-23), close 460.21 |
| 4 | Web search | ✅ results returned (NFLX eligibility searches) |

Grouped bar `/v2/aggs/grouped/locale/us/market/stocks/2026-12-23`: 12,631 rows; 52 `master.csv` tickers found (LONN, MKTX absent as before). Saved `watchlist/prices/2026-12-23.csv`; table dropped.
