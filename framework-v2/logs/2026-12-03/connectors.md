# Connector check, market date 2026-12-03 (run 2026-12-04 ~08:12 New York, scheduled)

| # | Call | Result |
|---|---|---|
| 0 | `tools/market_date.py` | 2026-12-03 Thursday |
| 1 | MetricDuck `get_stock_price("MSFT")` | ✅ close $467.135 on 2026-12-03 |
| 2 | MetricDuck `get_financials("MSFT", cashflow, annual, 1y)` | ✅ FY2026 cash flow with filing links (10-K 0001193125-26-323660) |
| 3 | Massive `/v2/aggs/ticker/MSFT/prev` | ✅ bar 2026-12-03, close 467.11 |
| 4 | Web search | ✅ (used for the TIPT ethics searches) |

Grouped daily bar 2026-12-03: 12,736 rows; 53 `master.csv` tickers found (LONN, OUT_OF_UNIVERSE, not listed in the US).
