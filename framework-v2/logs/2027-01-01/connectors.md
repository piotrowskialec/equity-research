# Connector check: market date 2027-01-01

## Scheduled run, Saturday 2027-01-02 ~08:05 New York (Friday 2027-01-01 was a market holiday)

| # | Call | Result |
|---|---|---|
| 0 | `tools/market_date.py` | 2027-01-01 Friday (New York now 2027-01-02 08:02) |
| 1 | MetricDuck `get_stock_price("MSFT")` | ✅ close $457.38 on 2026-12-31 (latest session; not after the market date) |
| 2 | MetricDuck `get_financials("MSFT", cashflow, 1y)` | ✅ quarterly cash flow with filing links (10-Q 0001193125-26-436133) |
| 3 | Massive `/v2/aggs/ticker/MSFT/prev` | ✅ bar t=1798682400000 (session 2026-12-31), close 457.31 |
| 4 | Web search "MSFT investor relations" | ✅ results returned |

Grouped bar `/v2/aggs/grouped/locale/us/market/stocks/2027-01-01`: OK reply, **0 records**: market holiday (New Year's Day). No prices file written; the board stays on the 2026-12-31 closes.

Other calls this run: `list_recent_filings` since 2026-12-31 for all 54 `master.csv` tickers (only the known MIAX 8-K 5.02; LONN not covered); XZO `get_financials` (annual and quarterly), `get_stock_price`, `get_filing_section` (10-Q 0001193125-26-449861: MD&A, liquidity, results of operations, related parties, revenue note); web searches for the XZO ethics check (SEC, FTC, state AGs, Florida OIR, Florida DFS).
