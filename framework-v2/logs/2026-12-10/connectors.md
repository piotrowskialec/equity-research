# Connector check, market date 2026-12-10

## Scheduled run, Friday 2026-12-11 ~08:12 New York (pre-market)

| # | Call | Result |
|---|---|---|
| 0 | `tools/market_date.py` | 2026-12-10 Thursday (New York now 2026-12-11 08:12) |
| 1 | MetricDuck `get_stock_price("MSFT")` | ✅ close $457.83 on 2026-12-09 (IEX feed one session behind; within 3 trading days, not after the market date) |
| 2 | MetricDuck `get_financials("MSFT", cashflow, quarterly, 1y)` | ✅ cash flow with filing links (10-Q 0001193125-26-436133) |
| 3 | Massive `/v2/aggs/ticker/MSFT/prev` | ✅ bar 2026-12-10 (t=1796868000000), close 441.60 |
| 4 | Web search "MSFT investor relations" | ✅ results (also used for the NVDA ethics searches) |

Grouped bar `/v2/aggs/grouped/locale/us/market/stocks/2026-12-10`: 12,700 rows, 53 of 54 `master.csv` tickers (LONN not on a US exchange bar, as before). Table dropped after the select.
