# Start-of-session connector check

Run before any session that produces numbers. Log the result in `logs/<date>/connectors.md`, where `<date>` is the market date from step 0.

## Step 0: the date (before any dated call)

```bash
python3 tools/market_date.py
```

It prints the market date: the latest weekday whose regular session has finished, in **New York time**. Use that date, and only that date, for every dated call in this check and in the daily run (`watchlist/DAILY_ROUTINE.md`, "Dates").

- **Never use the injected date or `date` without `TZ`.** The session's date and the container clock are UTC. After 7pm New York (8pm in summer) UTC is already tomorrow, and on Friday evening it's Saturday. On 2026-11-27 at 21:59 New York, UTC was Saturday 2026-11-28.
- **Refuse, don't query,** any date after the New York date, or any Saturday or Sunday. If a date came from somewhere else (a handoff, a prompt), check it against `market_date.py` first. If it's later, use `market_date.py`'s date.
- Before 16:15 New York the day's bar isn't final, so `market_date.py` returns the previous weekday. That's conservative on half days (13:00 close), which is fine.
- `market_date.py` can't know holidays. An OK reply with **0 results** for its weekday means the market was closed. Write no prices file, and say "market closed" in the handoff. That is different from `NOT_AUTHORIZED` (a plan or connector problem): see `watchlist/DAILY_ROUTINE.md`, "Massive".

## Checks

| # | Call | Pass if |
|---|---|---|
| 1 | MetricDuck `get_stock_price("MSFT")` | Returns a close dated within 3 trading days of the market date, and never after it |
| 2 | MetricDuck `get_financials("MSFT", statements=["cashflow"], years=1)` | Returns cash flow with filing links |
| 3 | Massive `call_api("/v2/aggs/ticker/MSFT/prev")` | Returns a bar whose date is the market date, or the session before it if that bar isn't published yet. Never later. |
| 4 | Web search for "MSFT investor relations" | Returns results |

Check 3 takes no date argument on purpose: it can't ask for a future day. The daily run's grouped bar (`/v2/aggs/grouped/locale/us/market/stocks/<date>`) takes `<date>` from step 0 only.

In a scheduled task, the tools exist only if the connectors are attached to that task (an account-level connection is not enough). If ToolSearch finds no MetricDuck or Massive tools, the task is missing them: stop and say so. The repo's own `.mcp.json` entry for `mcp.metricduck.com` duplicated the claude.ai connector and was removed on 2026-11-28. (If a lowercase `metricduck` server still asks for sign-in, it comes from an account or project setting, not this repo; the `MetricDuck` connector is the one to use.)

If 1–2 fail: no new fundamentals this session; say so in every output.
If 3 fails: use MetricDuck closes and label them end-of-day.

Last result (2026-11-27, scheduled run): MetricDuck ✅ (MSFT close 2026-11-25 $489.99; cash flow with filing links), Massive ✅ (MSFT prev bar close 492.85). Web search not run (not needed by the daily routine). The second same-day run passed all four, web search included (`logs/2026-11-27/connectors.md`).
