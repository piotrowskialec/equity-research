# Connector check, market date 2026-12-07

## Scheduled run, Tuesday 2026-12-08 ~08:12 New York (pre-market)

| # | Call | Result |
|---|---|---|
| 0 | `tools/market_date.py` | 2026-12-07 Monday (New York now 2026-12-08 08:12) |
| 1 | MetricDuck `get_stock_price("MSFT")` | ✅ close $458.79 on 2026-12-07 |
| 2 | MetricDuck `get_financials("MSFT", cashflow, quarterly, 1y)` | ✅ cash flow with filing links (10-Q 0001193125-26-436133) |
| 3 | Massive `/v2/aggs/ticker/MSFT/prev` | ✅ bar 2026-12-07 (t=1796608800000), close 458.57 |
| 4 | Web search | ✅ ("MSFT investor relations"; also used for the JKHY ethics searches) |

Grouped bar `/v2/aggs/grouped/locale/us/market/stocks/2026-12-07`: 12,747 rows; all 53 `master.csv` US tickers found (LONN is out of universe and was not priced, as on earlier days). Table dropped after the select.
