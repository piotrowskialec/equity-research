# Connector check, market date 2026-12-08

## Scheduled run, Wednesday 2026-12-09 ~08:12 New York (pre-market)

| # | Call | Result |
|---|---|---|
| 0 | `tools/market_date.py` | 2026-12-08 Tuesday (New York now 2026-12-09 08:12) |
| 1 | MetricDuck `get_stock_price("MSFT")` | ✅ close $476.97 on 2026-12-08 |
| 2 | MetricDuck `get_financials("MSFT", cashflow, annual, 1y)` | ✅ cash flow with filing links (10-K 0001193125-26-323660) |
| 3 | Massive `/v2/aggs/ticker/MSFT/prev` | ✅ bar 2026-12-08 (t=1796695200000), close 476.88 |
| 4 | Web search | ✅ ("MSFT investor relations") |
