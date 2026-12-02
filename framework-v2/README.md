# Fair value vs price

Finds undervalued US companies and measures their fair value against the current market price. Rules: [`CLAUDE.md`](CLAUDE.md). Numbers: [`config/framework.yaml`](config/framework.yaml). Research only, not advice.

## Run
```
python3 terminal.py board                 # every covered company at the latest close, most undervalued first
python3 terminal.py value GNTX [--pdf]    # one company's fair value card
python3 terminal.py check                 # models, cards, ledgers and tests
```
From the repo root, prefix `framework-v2/`.

## Folders
```
CLAUDE.md, README.md
terminal.py             board, value, check
config/framework.yaml   cost-of-equity inputs, Monte Carlo settings, verdict thresholds, exclusions
engine/
    value.py            fair value today + Monte Carlo + verdict (the one measurement)
    growth.py, financials.py, real_assets.py, biotech.py   the 3-year value of each company type
    common.py           horizon, settings, scenario checks
    examples/           one model file per type
coverage/<TICKER>/
    model.json          the inputs (scenarios bad case first)
    sources.md          every input with its link and date, and the scenario build sheet
    fair_value.md/.json the card, written by terminal.py value (never by hand)
watchlist/
    master.csv          every company researched: VALUED, CANDIDATE, NOT_ENOUGH_EVIDENCE, EXCLUDED, OUT_OF_UNIVERSE; next step; CRLF
    prices/<date>.csv   the day's closes (Massive)
    board.md            the latest board
    fair_value_history.csv   fair value vs price for every company, by day; CRLF
    DAILY_ROUTINE.md    the daily run
tools/                  _paths.py (ticker / folder / path from any directory), market_date.py, report_pdf.py, csvrow.py, connector_check.md
tests/                  models by hand, fair value and Monte Carlo, terminal
screens/                raw research pulls cited by sources.md
archive/reports/        earlier narrative reports (reference only)
logs/<date>/handoff.md  where things stand, for the next session
```
