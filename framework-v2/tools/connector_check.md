# Start-of-session connector check

Run before any session that produces numbers. Log the result in `logs/<date>-connectors.md`.

| # | Call | Pass if |
|---|---|---|
| 1 | MetricDuck `get_stock_price("MSFT")` | Returns a close dated within 3 trading days |
| 2 | MetricDuck `get_financials("MSFT", statements=["cashflow"], years=1)` | Returns cash flow with filing links |
| 3 | Massive `call_api("/v2/aggs/ticker/MSFT/prev")` | Returns the previous day's bar |
| 4 | Web search for "MSFT investor relations" | Returns results |

In a scheduled task, the tools exist only if the connectors are attached to that task (an account-level connection is not enough). If ToolSearch finds no MetricDuck or Massive tools, the task is missing them: stop and say so. The repo's own `.mcp.json` entry for `mcp.metricduck.com` is blocked by this environment's network; it duplicates the claude.ai connector and isn't needed.

If 1–2 fail: no new fundamentals this session; say so in every output.
If 3 fails: use MetricDuck closes and label them end-of-day.

Last result (2026-11-27, scheduled run): MetricDuck ✅ (MSFT close 2026-11-25 $489.99; cash flow with filing links), Massive ✅ (MSFT prev bar close 492.85). Web search not run (not needed by the daily routine).
