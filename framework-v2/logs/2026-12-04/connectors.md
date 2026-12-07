# Connector check, market date 2026-12-04 (run 2026-12-05 ~08:12 New York, scheduled)

| # | Call | Result |
|---|---|---|
| 0 | `tools/market_date.py` | 2026-12-04 Friday |
| 1 | MetricDuck `get_stock_price("MSFT")` | ✅ close $450.20 on 2026-12-04 |
| 2 | MetricDuck `get_financials("MSFT", cashflow, annual, 1y)` | ✅ FY2026 cash flow with filing links (10-K 0001193125-26-323660) |
| 3 | Massive `/v2/aggs/ticker/MSFT/prev` | ✅ bar 2026-12-04, close 450.00 |
| 4 | Web search | ✅ ("MSFT investor relations"; also used for the GAP ethics searches) |

Grouped daily bar 2026-12-04: 12,658 rows; 53 `master.csv` tickers found (LONN, OUT_OF_UNIVERSE, not listed in the US).

## Second run, Sunday 2026-12-06 ~08:12 New York (scheduled)

| # | Call | Result |
|---|---|---|
| 0 | `tools/market_date.py` | 2026-12-04 Friday (New York now 2026-12-06 08:12) |
| 1 | MetricDuck `get_stock_price("MSFT")` | ✅ close $450.20 on 2026-12-04 |
| 2 | MetricDuck `get_financials("MSFT", cashflow, quarterly, 1y)` | ✅ cash flow with filing links (10-Q 0001193125-26-436133) |
| 3 | Massive `/v2/aggs/ticker/MSFT/prev` | ✅ bar close 450.00 (same 2026-12-04 bar as the 2026-12-05 run) |
| 4 | Web search | ✅ (used for the STC ethics searches) |

No new session since the 2026-12-05 run, so no new prices file; `watchlist/prices/2026-12-04.csv` stands.

## Third run, Monday 2026-12-07 ~08:12 New York (scheduled, pre-market)

| # | Call | Result |
|---|---|---|
| 0 | `tools/market_date.py` | 2026-12-04 Friday (New York now 2026-12-07 08:12) |
| 1 | MetricDuck `get_stock_price("MSFT")` | ✅ close $450.20 on 2026-12-04 |
| 2 | MetricDuck `get_financials("MSFT", cashflow, quarterly, 1y)` | ✅ cash flow with filing links (10-Q 0001193125-26-436133) |
| 3 | Massive `/v2/aggs/ticker/MSFT/prev` | ✅ bar 2026-12-04 (t=1796374800000), close 450.00 |
| 4 | Web search | ✅ ("MSFT investor relations") |

Monday's session has not finished, so the market date is still 2026-12-04; `watchlist/prices/2026-12-04.csv` stands, no new prices file.
