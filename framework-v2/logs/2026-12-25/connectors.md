# Connector check: market date 2026-12-25

## Scheduled run, Saturday 2026-12-26 ~08:05 New York (Friday 2026-12-25 was a market holiday)

| # | Call | Result |
|---|---|---|
| 0 | `tools/market_date.py` | 2026-12-25 Friday (New York now 2026-12-26 08:02) |
| 1 | MetricDuck `get_stock_price("MSFT")` | ✅ close $466.79 on 2026-12-24 (latest session; not after the market date) |
| 2 | MetricDuck `get_financials("MSFT", cashflow, annual, 1y)` | ✅ cash flow with filing links (10-K 0001193125-26-323660) |
| 3 | Massive `/v2/aggs/ticker/MSFT/prev` | ✅ bar t=1798077600000 (session 2026-12-24, the last session), close 466.63 |
| 4 | Web search | ✅ results returned (DECK eligibility searches) |

Grouped bar `/v2/aggs/grouped/locale/us/market/stocks/2026-12-25`: OK reply with **0 records**: market closed (Christmas). No prices file written.
Massive hit its plan rate limit twice during the DECK weekly-bar pulls; a 70-second wait cleared it.

## Scheduled run, Sunday 2026-12-27 ~08:05 New York (market date still 2026-12-25)

| # | Call | Result |
|---|---|---|
| 0 | `tools/market_date.py` | 2026-12-25 Friday (New York now 2026-12-27 08:02) |
| 1 | MetricDuck `get_stock_price("MSFT")` | ✅ close $466.79 on 2026-12-24 (latest session; not after the market date) |
| 2 | MetricDuck `get_financials("MSFT", cashflow, annual, 1y)` | ✅ cash flow with filing links (10-K 0001193125-26-323660) |
| 3 | Massive `/v2/aggs/ticker/MSFT/prev` | ✅ bar t=1798077600000 (session 2026-12-24), close 466.63 |
| 4 | Web search "MSFT investor relations" | ✅ results returned |

No grouped-bar call: the 2026-12-25 holiday was already confirmed (0 records) on 2026-12-26 and no session has finished since. Massive hit its plan rate limit once during the DHR weekly-bar pulls; a retry after other calls cleared it.

## Scheduled run, Monday 2026-12-28 ~08:05 New York (market date still 2026-12-25)

| # | Call | Result |
|---|---|---|
| 0 | `tools/market_date.py` | 2026-12-25 Friday (New York now 2026-12-28 08:02) |
| 1 | MetricDuck `get_stock_price("MSFT")` | ✅ close $466.79 on 2026-12-24 (latest session; not after the market date) |
| 2 | MetricDuck `get_financials("MSFT", cashflow, quarterly, 1y)` | ✅ cash flow with filing links (10-Q 0001193125-26-436133) |
| 3 | Massive `/v2/aggs/ticker/MSFT/prev` | ✅ bar t=1798077600000 (session 2026-12-24), close 466.63 |
| 4 | Web search | ✅ results returned (GRBK eligibility searches) |

No grouped-bar call: the 2026-12-25 holiday was already confirmed (0 records) on 2026-12-26 and no session has finished since (Monday's session closes 16:00 New York). Massive hit its plan rate limit twice during the GRBK/SPY weekly-bar pulls; a retry after other calls cleared it.
