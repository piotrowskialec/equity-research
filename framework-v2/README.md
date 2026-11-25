# Equity research framework (v2 draft)

Long-horizon underwriting for an ethical investor. Rules in [`CLAUDE.md`](CLAUDE.md), settings in [`config/framework.yaml`](config/framework.yaml).

## Folder map
```
CLAUDE.md                     Operating rules for Claude
config/framework.yaml         Hurdles, exclusions, coverage, data sources, skills
.claude/skills/               foundation-10y-projection (core method)
.claude/agents/               Research agents: fundamentals-analyst, market-scanner, risk-analyst, report-writer
templates/                    Memo template
tools/connector_check.md      Start-of-session data source check
universe/                     Coverage list snapshots and exclusion log (who was excluded, why, until when)
screens/<date>/               Batch screens: inputs, scoring, ranking
coverage/<TICKER>/            Everything about one company:
    memo-<date>.md              Underwriting memo
    model/model.py              Regenerates every number in the memo
    model/projection-10y.csv    Year-by-year price per scenario
    sources.md                  Every figure with its filing link or dated price
    killers.md                  Thesis killers and their current readings
portfolio/
    watchlist.md                Ratings and price levels, one row per name
    positions.md                Holdings, tranche plans, exit triggers
reviews/<date>-<TICKER>.md    Post-earnings refreshes (what changed, levels moved or not)
reports/                      Periodic portfolio reports and charts/<date>/
logs/                         Connector checks and session notes
```

## Workflow
1. **Screen** → `screens/<date>/`
2. **Underwrite** → `coverage/<TICKER>/` using the skill and template
3. **Rate and set levels** → `portfolio/watchlist.md`
4. **Review after each earnings report** → `reviews/`, then update the memo and watchlist

## Status
Draft created 2026-11-25. Open decisions are marked `DECIDE` in `config/framework.yaml`.
