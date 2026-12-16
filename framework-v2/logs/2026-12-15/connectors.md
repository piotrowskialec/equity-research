# Connector check, market date 2026-12-15

## Scheduled run, Wednesday 2026-12-16 ~08:12 New York

| # | Call | Result |
|---|---|---|
| 0 | `tools/market_date.py` | 2026-12-15 Tuesday (New York now 2026-12-16 08:12) |
| 1 | MetricDuck `get_stock_price("MSFT")` | ✅ close $428.23 on 2026-12-14 (within 3 trading days, not after the market date) |
| 2 | MetricDuck `get_financials("MSFT", cashflow, quarterly, 1y)` | ✅ cash flow with filing links (10-Q 0001193125-26-436133) |
| 3 | Massive `/v2/aggs/ticker/MSFT/prev` | ✅ bar t=1797300000000 (session 2026-12-15, the market date; one day after 2026-12-14's 1797213600000), close 422.28, matching the grouped bar |
| 4 | Web search | ✅ used for the YELP, ZION and regional-bank searches |

Grouped bar `/v2/aggs/grouped/locale/us/market/stocks/2026-12-15`: 12,800 rows, 53 of 54 `master.csv` tickers (LONN not on a US exchange bar, as before). Table dropped after the select. ZION, SPY weekly bars (three pages each, one table per page) for the ZION beta; KRE daily bars for the sector move. One Massive rate-limit warning (waited 60 s, retried, OK).
