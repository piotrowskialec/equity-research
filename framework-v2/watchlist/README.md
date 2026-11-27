# Daily watchlist

Every name we have ever researched, re-priced each trading day through the engine, so we see where the market price and our value disagree, and so we get better every day.

| File | What it is | Who edits it |
|---|---|---|
| `master.csv` | One row per name ever researched: status, where the research is, next event, next step | Us, by hand, when research changes |
| `prices/<date>.csv` | That day's closes (one Massive grouped daily bar) | The daily run |
| `daily/<date>.md` | The day's report: alerts, discrepancies ranked closest-to-buy first, open items, data problems, mistakes fixed | `tools/daily_watch.py`, then us (the "Mistakes" section) |
| `history.csv` | One row per valued name per day: price, buy-below, trim-above, returns, rating, gap | `tools/daily_watch.py` (append only; never edit a row) |

Levels are never typed: `tools/daily_watch.py` re-runs each `coverage/<TICKER>/model.json` with only the price and date replaced.

## Statuses (`master.csv`)
| Status | Meaning | Daily treatment |
|---|---|---|
| `RATED` | Full `valuation-3y` report | Re-priced by the engine; alerts |
| `FIRST_PASS` | Model without a full report (always carries a `hold_reason`) | Re-priced; can't rate BUY |
| `NOT_ENOUGH_EVIDENCE` | Looked at; a key fact is missing | Price and dated events only |
| `CANDIDATE` | Found by a screen, not valued | Price and dated events only |
| `LEGACY_REVALUE` | Old 10/30-year memo; still in the universe | Price only; re-value on 3 years |
| `OUT_OF_UNIVERSE` | Fails a universe rule (growth, size, listing) | Kept for the record; recheck growth each quarter |
| `EXCLUDED` | Fails a hard rule (trading floor, takeover, banned category) | Kept for the record |

## Daily routine (about 10 minutes, after the US close)
Scheduled: weekdays at 6:17pm New York time, as the scheduled task "Equity research: daily watchlist" (created 2026-11-25; prompt rewritten 2026-11-27). Its Massive and MetricDuck connectors are turned on by the user in the task's settings on claude.ai. It starts a fresh session that follows the steps below on branch `claude/cool-brown-mganav` and pushes the day's files. A scheduled task only gets the connectors saved on it, not every connector on the account; without them it stops at step 1 and says so.

Each run starts from nothing but the repo, so it **compounds only through files**: what one run learns must be written where the next run reads it.

| Read at the start | Written at the end |
|---|---|
| latest `../logs/<date>/handoff.md` (where things stand, next work) | `../logs/<today>/handoff.md`: a complete, standalone note (step 8) |
| standing rules in `../../docs/lessons-learned.md` | a dated `## <today>` entry for each real mistake; the digest if a rule changes |
| `master.csv` next steps | the `next_step` of anything finished or changed today |
| `events/scorecard.csv`, `history.csv` | outcome rows for passed events; today's levels (by the tool) |

0. **Start:** read the latest handoff, then the standing rules.
1. **Connectors:** `tools/connector_check.md` (MetricDuck and Massive).
2. **Prices:** Massive `call_api("/v2/aggs/grouped/locale/us/market/stocks/<date>", store_as="grouped")`, then `query_data` for the master tickers (`T, c, v*vw/1e6`). Save as `prices/<date>.csv` (columns `ticker,close,day_value_mn,source`).
3. **Run:** `python3 tools/daily_watch.py` (and `python3 tools/sync_watchlist.py` after any model change). It exits 1 on a data problem (missing price, or a model priced that day that disagrees with the file): fix it first.
4. **Work the alerts, top down:**
   - **BUY / IN BUY WINDOW:** re-read the report, check the blocking gates, size from the engine. Nothing is bought without the user.
   - **NEAR BUY WINDOW:** within 10% of the top of the buy window. Check what else is blocking.
   - **NO BUY PRICE:** close to buy-below, but no price passes every price gate (the Bad case is too mild for the real drawdown at buy prices). Don't wait for the price; the Bad case or the evidence has to change.
   - **BELOW BUY WINDOW:** the price fell under the window's floor; rebuild the Bad case.
   - **BIG MOVE / DAY MOVE:** find and cite the cause before trusting the levels; a changed story means a new valuation.
   - **EVENT IN N DAYS:** measure the options-implied move (`valuation-3y` step 3).
   - **EVENT PASSED:** record the outcome in `events/scorecard.csv` (`tools/csvrow.py`), then refresh the model.
   - **STALE RESEARCH:** refresh with the `valuation-3y` skill.
5. **One step forward:** take the top item from the handoff's "Next work", else from "Not valued yet" or "Open items", and do it (a valuation, a drawdown pull, a universe check). Write it in the report's "Step taken forward today" and update that name's `next_step` (and status) in `master.csv`, so tomorrow doesn't redo it.
6. **Learn:** every mistake found today goes in the report's "Mistakes found and fixed today", in a dated `## <today>: daily run` entry in `../../docs/lessons-learned.md`, and, if code could have caught it, in a fix with a test that fails on the old code. If the same kind of mistake is already in the log, promote it to a standing rule.
7. **Weekly look back (first trading day of the week):** read the last week's daily reports and `history.csv`. Which names moved toward or away from their buy windows, and why? Which mistakes repeated? Fold a repeated mistake into the standing rules or a code check, and record the review in the handoff.
8. **Hand off:** write `../logs/<today>/handoff.md` so tomorrow's run can start from it alone. Start from the latest handoff, keep what is still true, drop what was finished, and add today. Sections: `## Where things stand`, `## Next work, in order`, `## Open decisions for the user`, `## Known gaps`, `## Today`. Re-running the tool on the same day keeps the hand-written sections of the report.
9. **Check and commit:** `python3 -m unittest discover tests`, `python3 tools/check_coverage.py`, and `python3 tools/check_daily.py <today>` (fails if a hand-written section is unfilled, a mistake has no lessons entry, or there is no handoff); commit the day's files on the feature branch.

## Measuring ourselves
`history.csv` keeps every day's levels, and `events/scorecard.csv` keeps each prediction. Once a quarter, compare where prices went with our buy-below and scenario prices. Were the names we called cheap, cheap? Did the Bad cases happen more often than we said?
