# Connector check, market date 2026-12-14

## Scheduled run, Tuesday 2026-12-15 ~08:12 New York

| # | Call | Result |
|---|---|---|
| 0 | `tools/market_date.py` | 2026-12-14 Monday (New York now 2026-12-15 08:12) |
| 1 | MetricDuck `get_stock_price("MSFT")` | ✅ close $428.23 on 2026-12-14 (not after the market date) |
| 2 | MetricDuck `get_financials("MSFT", cashflow, quarterly, 1y)` | ✅ cash flow with filing links (10-Q 0001193125-26-436133) |
| 3 | Massive `/v2/aggs/ticker/MSFT/prev` | ✅ bar t=1797213600000 (session 2026-12-14), close 428.19 |
| 4 | Web search | ✅ used for the QNST regulator searches |

Grouped bar `/v2/aggs/grouped/locale/us/market/stocks/2026-12-14`: 12,714 rows, 53 of 54 `master.csv` tickers (LONN not on a US exchange bar, as before). Table dropped after the select. QNST and SPY weekly bars (105 rows each, one table per ticker) for the QNST beta.
