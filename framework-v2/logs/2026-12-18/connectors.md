# Connector check, market date 2026-12-18

## Scheduled run, Saturday 2026-12-19 ~08:02 New York

| # | Call | Result |
|---|---|---|
| 0 | `tools/market_date.py` | 2026-12-18 Friday (New York now 2026-12-19 08:02) |
| 1 | MetricDuck `get_stock_price("MSFT")` | ✅ close $452.37 on 2026-12-18 (the market date, not after it) |
| 2 | MetricDuck `get_financials("MSFT", cashflow, annual, 1y)` | ✅ cash flow with filing links (10-K 0001193125-26-323660) |
| 3 | Massive `/v2/aggs/ticker/MSFT/prev` | ✅ bar t=1797559200000 (session 2026-12-18, one day after 2026-12-17's 1797472800000), close 452.15, matching the grouped bar |
| 4 | Web search "MSFT investor relations" | ✅ results returned |

Grouped bar `/v2/aggs/grouped/locale/us/market/stocks/2026-12-18`: 12,654 rows, 52 of 54 `master.csv` tickers. LONN: not on a US exchange bar, as before. MKTX: delisted, ICE merger closed 2026-12-18 (8-K 0001193125-26-502190, Item 3.01: shares ceased trading before the open); last close $166.99 on 2026-12-17 (MetricDuck).
