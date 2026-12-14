# Connector check, market date 2026-12-11

## Scheduled run, Saturday 2026-12-12 ~08:12 New York

| # | Call | Result |
|---|---|---|
| 0 | `tools/market_date.py` | 2026-12-11 Friday (New York now 2026-12-12 08:12) |
| 1 | MetricDuck `get_stock_price("MSFT")` | ✅ close $439.73 on 2026-12-11 (not after the market date) |
| 2 | MetricDuck `get_financials("MSFT", cashflow, quarterly, 1y)` | ✅ cash flow with filing links (10-Q 0001193125-26-436133) |
| 3 | Massive `/v2/aggs/ticker/MSFT/prev` | ✅ bar t=1796954400000 (session 2026-12-11), close 439.91 |
| 4 | Web search "MSFT investor relations" | ✅ results (also used for the SPG regulator search) |

Grouped bar `/v2/aggs/grouped/locale/us/market/stocks/2026-12-11`: 12,677 rows, 53 of 54 `master.csv` tickers (LONN not on a US exchange bar, as before). Table dropped after the select.

## Scheduled run, Sunday 2026-12-13 ~08:12 New York

| # | Call | Result |
|---|---|---|
| 0 | `tools/market_date.py` | 2026-12-11 Friday (New York now 2026-12-13 08:12): no new session; closes already saved |
| 1 | MetricDuck `get_stock_price("MSFT")` | ✅ close $439.73 on 2026-12-11 (not after the market date) |
| 2 | MetricDuck `get_financials("MSFT", cashflow, annual, 1y)` | ✅ cash flow with filing links (10-K 0001193125-26-323660) |
| 3 | Massive `/v2/aggs/ticker/MSFT/prev` | ✅ bar t=1796954400000 (session 2026-12-11), close 439.91 |
| 4 | Web search | ✅ used for the O regulator search |

No grouped bar (no new session). Massive O weekly bars (3 pages, 105 rows) stored in a workspace and read with one SQL select.

## Scheduled run, Monday 2026-12-14 ~08:12 New York (pre-market)

| # | Call | Result |
|---|---|---|
| 0 | `tools/market_date.py` | 2026-12-11 Friday (New York now 2026-12-14 08:12): no new session yet; closes already saved |
| 1 | MetricDuck `get_stock_price("MSFT")` | ✅ close $439.73 on 2026-12-11 (not after the market date) |
| 2 | MetricDuck `get_financials("MSFT", cashflow, annual, 1y)` | ✅ cash flow with filing links (10-K 0001193125-26-323660) |
| 3 | Massive `/v2/aggs/ticker/MSFT/prev` | ✅ bar t=1796954400000 (session 2026-12-11), close 439.91 |
| 4 | Web search | ✅ used for the HST regulator searches |

No grouped bar (no new session). Massive HST weekly bars (3 pages, 105 rows, sum 2,006.165) stored in one workspace, read with SQL, tables dropped.
