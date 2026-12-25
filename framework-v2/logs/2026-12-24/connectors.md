# Connector check: market date 2026-12-24

## Scheduled run, Friday 2026-12-25 ~08:05 New York (market holiday; 2026-12-24 was a half day)

| # | Call | Result |
|---|---|---|
| 0 | `tools/market_date.py` | 2026-12-24 Thursday (New York now 2026-12-25 08:02) |
| 1 | MetricDuck `get_stock_price("MSFT")` | ✅ close $466.79 on 2026-12-24 (the market date, not after it) |
| 2 | MetricDuck `get_financials("MSFT", cashflow, annual, 1y)` | ✅ cash flow with filing links (10-K 0001193125-26-323660) |
| 3 | Massive `/v2/aggs/ticker/MSFT/prev` | ✅ bar t=1798077600000 (one day after the 2026-12-23 bar's 1797991200000: session 2026-12-24), close 466.63 |
| 4 | Web search | ✅ results returned (PCTY eligibility searches) |

Grouped bar `/v2/aggs/grouped/locale/us/market/stocks/2026-12-24`: 12,464 rows; 52 `master.csv` tickers found (LONN, MKTX absent as before). Saved `watchlist/prices/2026-12-24.csv`; table dropped.
