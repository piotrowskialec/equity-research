# Equity research: 3-year, event-aware

Finds biotech, financial and growth stocks worth owning before their next earnings report, trial result or FDA decision, and values them 3 years out. Rules: [`CLAUDE.md`](CLAUDE.md). Numbers: [`config/framework.yaml`](config/framework.yaml).

## Folders
```
CLAUDE.md               Rules
config/framework.yaml   Targets, limits, allowed sectors, data sources
engine/                 The models (growth, financial, biotech, earnings tools) + examples/
tests/                  Checks the models against hand-worked answers
.claude/skills/         valuation-3y: how to build a company report
.claude/agents/         market-scanner, fundamentals-analyst, risk-analyst, report-writer
templates/              Company report template
events/
    calendar.csv        Upcoming events: date, ticker, event, market expectation, source
    scorecard.csv       Every prediction next to what happened
screens/<date>/         Screens for new names
coverage/<TICKER>/      One folder per company:
    report-<date>.md      The report
    model.json            Inputs, each with a source
    projection.csv        Year-by-year output from the engine
    sources.md            Every figure with its link and date
portfolio/
    watchlist.md        One row per company: rating, price, buy-below, trim-above, next event
    positions.md        What is owned and why
reports/                Periodic portfolio reports
logs/                   Data-source checks and run notes
tools/connector_check.md  Start-of-session data check
tools/market_date.py      The close a run may query (New York date; never a UTC future date or a weekend)
tools/gen_reports_*.py    Builds reports from the models, so text and numbers can't drift
tools/check_report.py     Traces every number in a report to the engine output, sources.md or model.json
tools/check_coverage.py   Checks every coverage folder against a fresh engine run (report, watchlist, prices)
tools/drawdown.py         Worst 2-year fall and history coverage from a prices.csv
tools/csvrow.py           Appends a row to the CRLF event files, checking the column count (refuses raw line breaks)
tools/implied_move.py     Options-implied event move from daily ATM option closes (stale legs, parity, grade A-D; no network)
tools/session_guard.py    Step 0 pre-flight: expected branch, market date, unmerged claude/* branches from the last 48h
tools/compounder.py       Compounder scorecard: adds scores (computes total and tier), validates the ledger
tools/discovery.py        Discovery log: `seen` before a lens screens, `add` after it judges a name
tools/calibration_audit.py  Weekly calibration numbers from the CSVs (read-only, no network)
tools/connector_playbook.md  Verified MetricDuck tools and Massive endpoints (on plan or not), with recipes
tools/daily_watch.py      Daily: re-prices every valued name through the engine; alerts and discrepancies
tools/check_daily.py      Daily: fails unless the report is filled, mistakes are logged and the handoff is written
tools/sync_watchlist.py   Rewrites portfolio/watchlist.md rated rows and events/calendar.csv views from the engine
tools/update_report.py    Dated update report when only a model's Bad case (or no scenario) changed; never overwrites
tools/report_pdf.py       Render a company report to PDF (after the checks pass)
watchlist/                master.csv (every name researched), daily prices and reports, history.csv, compounder_scores.csv, discovery_log.csv; DAILY_ROUTINE.md (the daily run)
../docs/lessons-learned.md  Mistakes made and the rule for each: read before screening
```

## Run
```bash
python3 -m engine engine/examples/biotech-example.json
python3 -m unittest discover tests
```

## Weekly loop
1. **Scan** (market-scanner): update the event calendar, check prices against buy and trim levels, screen for new names.
2. **Value** (valuation-3y skill): report on anything new or with an event in the next 30 days.
3. **Check** (risk-analyst): limits, worst cases, overlap between holdings.
4. **Score** (fundamentals-analyst): after each event, record what happened next to what we predicted.
5. **Report** (report-writer): decisions needed, first.
