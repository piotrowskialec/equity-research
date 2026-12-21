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

## Scheduled run, Sunday 2026-12-20 ~08:02 New York

| # | Call | Result |
|---|---|---|
| 0 | `tools/market_date.py` | 2026-12-18 Friday (New York now 2026-12-20 08:02): no new session |
| 1 | MetricDuck `get_stock_price("MSFT")` | ✅ close $452.37 on 2026-12-18 (the market date, not after it) |
| 2 | MetricDuck `get_financials("MSFT", cashflow, quarterly, 1y)` | ✅ cash flow with filing links (10-Q 0001193125-26-436133) |
| 3 | Massive `/v2/aggs/ticker/MSFT/prev` | ✅ bar t=1797559200000 (session 2026-12-18), close 452.15, the same bar as yesterday |
| 4 | Web search | ✅ results returned (FICO searches) |

No grouped bar requested: the 2026-12-18 prices file already exists and no session has closed since.

## Scheduled run, Monday 2026-12-21 ~08:02 New York

| # | Call | Result |
|---|---|---|
| 0 | `tools/market_date.py` | 2026-12-18 Friday (New York now 2026-12-21 08:02, pre-market): no new session |
| 1 | MetricDuck `get_stock_price("MSFT")` | ✅ close $452.37 on 2026-12-18 (the market date, not after it) |
| 2 | MetricDuck `get_financials("MSFT", cashflow, quarterly, 1y)` | ✅ cash flow with filing links (10-Q 0001193125-26-436133) |
| 3 | Massive `/v2/aggs/ticker/MSFT/prev` | ✅ bar t=1797559200000 (session 2026-12-18), close 452.15 |
| 4 | Web search | ✅ results returned (ADSK eligibility searches) |

No grouped bar requested: the 2026-12-18 prices file already exists and no session has closed since.
