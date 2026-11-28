# Connector check 2026-11-27 (21:42 New York)

| # | Call | Result |
|---|---|---|
| 1 | MetricDuck `get_stock_price("MSFT")` | ✅ 2026-11-25 close $489.99 (Friday's close not yet loaded) |
| 2 | MetricDuck `get_financials("MSFT", cashflow, 1y)` | ✅ FY2026 cash flow with filing links |
| 3 | Massive `/v2/aggs/ticker/MSFT/prev` | ✅ 2026-11-27 bar, close 492.85 |
| 4 | Web search "MSFT investor relations" | ✅ |

The lowercase `metricduck` server failed to connect (proxy 403). The `MetricDuck` server works, and every call used it.

## Endpoint entitlement check (2026-11-28 UTC, New York 2026-11-27 evening; for `tools/connector_playbook.md`)

Each path confirmed with Massive `search_endpoints`, then one small call (`limit` 2).

| Endpoint | Path | Result |
|---|---|---|
| 8-K Disclosures | `/stocks/filings/8-K/vX/disclosures?tickers=HALO` | ✅ 2 rows (HALO Q3 results 8-K 0001159036-26-000143; director appointment 0001159036-26-000128) |
| 8-K disclosure taxonomy | `/stocks/taxonomies/vX/disclosures` | ✅ full taxonomy; `executive_leadership` is a secondary category, filter on its tertiaries |
| Insider Trading Activity | `/stocks/insiders/vX/activity?tickers=HALO` | first call HTTP 504 (upstream timeout); retry ✅ 2 rows |
| Insider Holdings | `/stocks/insiders/vX/holdings?tickers=HALO` | ✅ 2 rows |
| Form 4, US-wide open-market buys | `/stocks/filings/vX/form-4?transaction_code=P&filing_date.gte=2026-11-20` | ✅ 2 rows |
| Historical Greeks & IV | `/options/v1/analytics?underlying_ticker=KURA` | ❌ NOT_ENTITLED |
| Open Interest by Underlying | `/options/v1/open-interest/underlying?underlying_ticker=KURA` | ❌ NOT_ENTITLED |
| Unusual Options Trades | `/options/v1/unusual-trades` | ❌ NOT_ENTITLED |

MetricDuck tool list (ToolSearch): 20 tools, no `get_guidance_vs_actual` (see `tools/connector_playbook.md`).
