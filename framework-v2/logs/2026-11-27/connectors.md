# Connector check 2026-11-27 (21:42 New York)

| # | Call | Result |
|---|---|---|
| 1 | MetricDuck `get_stock_price("MSFT")` | ✅ 2026-11-25 close $489.99 (Friday's close not yet loaded) |
| 2 | MetricDuck `get_financials("MSFT", cashflow, 1y)` | ✅ FY2026 cash flow with filing links |
| 3 | Massive `/v2/aggs/ticker/MSFT/prev` | ✅ 2026-11-27 bar, close 492.85 |
| 4 | Web search "MSFT investor relations" | ✅ |

The lowercase `metricduck` server failed to connect (proxy 403). The `MetricDuck` server works, and every call used it.
