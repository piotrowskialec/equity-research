# Daily watchlist

Every name we have ever researched, re-priced each trading day through the engine, so we see where the market price and our value disagree, and so we get better every day.

| File | What it is | Who edits it |
|---|---|---|
| `master.csv` | One row per name ever researched: status, where the research is, next event, next step | Us, by hand, when research changes |
| `prices/<date>.csv` | That day's closes (one Massive grouped daily bar) | The daily run |
| `daily/<date>.md` | The day's report: alerts, discrepancies ranked closest-to-buy first, open items, data problems, mistakes fixed | `tools/daily_watch.py`, then us (the "Step taken forward today", "Mistakes" and any notes sections, kept on a re-run) |
| `DAILY_ROUTINE.md` | The daily routine, steps 0–9, and its rules (single source of truth) | Us, by hand, when the routine changes |
| `history.csv` | One row per valued name per day: price, buy-below, trim-above, returns, rating, gap | `tools/daily_watch.py` (append only; never edit a row) |
| `compounder_scores.csv` | Business quality, separate from price: five North Star subscores, total, tier (T1-Generational ≥ 80 … Prune < 50, or Unscored), kill switches, source. One row per score, newest last | `tools/compounder.py add` only (append only; it computes total and tier) |
| `discovery_log.csv` | Every name a discovery facet judged: date, lens (facet A–H since 2026-11-28), market value, staged / promoted / rejected / pruned, signal, reason, screen | `tools/discovery.py add` only (append only); check it first with `tools/discovery.py seen` |

Levels are never typed: `tools/daily_watch.py` re-runs each `coverage/<TICKER>/model.json` with only the price and date replaced.

## Statuses (`master.csv`)
| Status | Meaning | Daily treatment |
|---|---|---|
| `RATED` | Full `valuation-3y` report | Re-priced by the engine; alerts |
| `FIRST_PASS` | Model without a full report (always carries a `hold_reason`) | Re-priced; can't rate BUY |
| `NOT_ENOUGH_EVIDENCE` | Looked at; a key fact is missing | Price and dated events only |
| `CANDIDATE` | Found by a screen, not valued | Price and dated events only |
| `LEGACY_REVALUE` | Old 10/30-year memo; still in the universe | Price only; re-value on 3 years |
| `OUT_OF_UNIVERSE` | Fails a universe rule (size, trading, listing; growth below 15% stopped being one on 2026-11-28) | Kept for the record; recheck each quarter |
| `EXCLUDED` | Fails a hard rule (trading floor, takeover, banned category) | Kept for the record |

## Daily routine (after the US close)
Scheduled: weekdays at 6:17pm New York time, as the scheduled task "Equity research: daily watchlist" (created 2026-11-25; prompt rewritten 2026-11-27). Its Massive and MetricDuck connectors are turned on by the user in the task's settings on claude.ai. It starts a fresh session that follows `DAILY_ROUTINE.md` on branch `claude/cool-brown-mganav` and pushes the day's files. A scheduled task only gets the connectors saved on it, not every connector on the account; without them it stops at step 1 and says so.

**The routine itself lives in [`DAILY_ROUTINE.md`](DAILY_ROUTINE.md), the single source of truth** (moved there 2026-11-28). It holds:
- the North Star's 5 compounder criteria;
- connector and data discipline: New York dates, Massive and MetricDuck rules, idempotency, CRLF;
- steps 0–9: closes, run, filing sweep and alert triage, the priority ladder with the 8-facet discovery rotation (A–H), dual-track learning, weekly calibration, handoff sections, and the verification gate.

Other notes refer to its step numbers. Don't copy steps back here; change them there.

## Measuring ourselves
`history.csv` keeps every day's levels, and `events/scorecard.csv` keeps each prediction. `python3 tools/calibration_audit.py` turns them, the compounder scores and the discovery log into the weekly numbers (step 7). Once a quarter, compare where prices went with our buy-below and scenario prices. Were the names we called cheap, cheap? Did the Bad cases happen more often than we said?
