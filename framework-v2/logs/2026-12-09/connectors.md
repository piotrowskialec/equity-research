# Connector check, market date 2026-12-09

## Scheduled run, Thursday 2026-12-10 ~08:12 New York (pre-market)

| # | Call | Result |
|---|---|---|
| 0 | `tools/market_date.py` | 2026-12-09 Wednesday (New York now 2026-12-10 08:12) |
| 1 | MetricDuck `get_stock_price("MSFT")` | ✅ close $476.97 on 2026-12-08 (IEX feed one session behind; within 3 trading days, not after the market date) |
| 2 | MetricDuck `get_financials("MSFT", cashflow, quarterly, 1y)` | ✅ cash flow with filing links (10-Q 0001193125-26-436133) |
| 3 | Massive `/v2/aggs/ticker/MSFT/prev` | ✅ bar 2026-12-09 (t=1796781600000), close 457.89 |
| 4 | Web search | ✅ (used for the VEEV ethics searches) |

Grouped bar `/v2/aggs/grouped/locale/us/market/stocks/2026-12-09`: 12,691 rows, 53 of 54 `master.csv` tickers (LONN not on a US exchange bar, as before).
