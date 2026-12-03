# Connector check, market date 2026-12-02 (run 2026-12-03 08:13 New York, scheduled)

| # | Call | Result |
|---|---|---|
| 0 | `tools/market_date.py` | 2026-12-02 Wednesday |
| 1 | MetricDuck `get_stock_price("MSFT")` | ✅ close $476.655 on 2026-12-02 |
| 2 | MetricDuck `get_financials("MSFT", cashflow, 1y)` | ✅ cash flow with filing links (Q1 FY2027 10-Q 0001193125-26-436133) |
| 3 | Massive `/v2/aggs/ticker/MSFT/prev` | ✅ bar 2026-12-02, close 476.54 |
| 4 | Web search | ✅ (used for KURA) |

Grouped daily bar 2026-12-02: 12,732 rows; 53 `master.csv` tickers found (LONN, OUT_OF_UNIVERSE, not listed in the US).
