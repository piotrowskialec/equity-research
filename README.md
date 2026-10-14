# equity-research

[![tests](https://github.com/piotrowskialec/equity-research/actions/workflows/tests.yml/badge.svg)](https://github.com/piotrowskialec/equity-research/actions/workflows/tests.yml)

Evidence-first research for an ethical, long-horizon investor. Two parts share this repo:

1. **Long-term underwriting:** companies valued on audited SEC data, ranked by expected 10-year return against downside risk, and screened for ethics.
2. **Research desk:** a six-agent team that scans markets, tests ideas through a rejection engine, sizes them under strict risk limits and writes a daily briefing.

Research and education only. Nothing here places orders, connects to a broker or is investment advice. Claude's operating rules are in [`CLAUDE.md`](CLAUDE.md).

## Start here
| What | Where |
|---|---|
| Latest daily briefing | [`reports/daily_briefing_2026-10-13.md`](reports/daily_briefing_2026-10-13.md) |
| Long-term ratings and levels | [`portfolio/watchlist.md`](portfolio/watchlist.md) |
| How the desk works | [`docs/trading-desk.md`](docs/trading-desk.md) |
| Valuation method | [`docs/methodology.md`](docs/methodology.md) |
| Desk settings, risk limits, ethics gate | [`config/desk.yaml`](config/desk.yaml) |

## Long-term underwriting (as of 2026-10-12)
| Ticker | Rating | Price | Fair value (10% / 9%) | Memo |
|---|---|---|---|---|
| **INTU** | **Foundation Buy** (with conditions; see the ethics note) | $302.75 | $427 / $503 | [INTU memo](memos/INTU-foundation-memo-2026-10-12.md) |
| ADSK | Foundation Watch (INTU fallback), accumulate at ≤ $166 | $235.35 | $197 / $234 (probability-weighted) | [ADSK memo](memos/ADSK-foundation-memo-2026-10-12.md) |
| NVDA | Foundation Watch, accumulate at ≤ $162 | $229.28 | — | [NVDA memo](memos/NVDA-foundation-memo-2026-10-12.md) |
| GRBK | Small-cap pick (2026-10-13): starter ≤ $62, add ≤ $55, full ≤ $49 | $61.83 | $59.51 strict / $94.24 persistent | [small-cap screen](screens/small-cap-2026-10-13/README.md) |

Ethics note: the research desk's 3-year ethics gate excludes INTU from trade ideas until 2027-01-22 (FTC deceptive-advertising finding, 2024-01-22). Whether that also rules it out as a long-term holding is the investor's decision, as the memo says.

Workflow: screen (`screens/<date>/`), underwrite (copy `templates/foundation-memo-template.md`, model in `models/`), plan (`portfolio/`), then refresh after each earnings checkpoint.

## Research desk
Agents: Market Scanner, Fundamentals Analyst, Quant Strategist, Risk Analyst, Trade Planner, Report Writer (briefs in [`.claude/agents/`](.claude/agents/)).

Pipeline: scan → analyze and backtest → consolidate → risk review → trade plans → briefing. Systematic ideas must pass the rejection engine (out-of-sample, 2x costs, walk-forward, deflated Sharpe, robustness, beat buy-and-hold). Approved plans are tracked in a paper book with double-entry books, and the desk's own controls are tested every cycle.

Schedule: full cycle daily at 06:50 UTC; monitoring pass every 4 hours. Both run as Claude Code routines and commit to `claude/intelligent-hawking-r0a7ie`.

## Repository layout
```
Long-term underwriting
  memos/                  Underwriting memos and their 30-year projection CSVs
  models/                 Python models that regenerate every number in the memos
  screens/<date>/         Batch screens: inputs, scoring script, ranking, telemetry
  portfolio/              Watchlist levels, tranche plans and exit triggers
  templates/              Memo template

Research desk
  .claude/agents/         Agent briefs, one per role
  config/desk.yaml        Schedule, risk limits, investor profile, exclusions, validation gates
  desk/                   Tooling: data, backtest, indicators, execution costs, validation,
                          ledger, risk, paper book, accounting, variance, controls, charts
  data/                   history/ (backtest series + manifest), snapshots/<date>/
  research/<date>/        Scan, fundamentals, candidates, risk review, trade plans, controls
  research/notes/         Deep-research notes (one folder per topic)
  research/paper/         Paper-trading book
  backtests/              Strategy suite, experiment ledger, results/<date>/
  reports/                Daily briefings and charts/<date>/
  logs/<date>/            Agent run logs and the cycle summary

Shared
  docs/                   methodology.md, trading-desk.md
  tests/                  Unit tests (python3 -m unittest discover tests)
  CLAUDE.md, .mcp.json    Analyst rules; MetricDuck MCP config
  .github/                Issue template, CI workflow
```

## Run it
```bash
pip install -r requirements.txt
python3 -m unittest discover tests        # tests (also run by CI)
python3 -m desk.data                      # refresh historical data
python3 backtests/suite.py 2026-10-13     # strategy suite through the rejection engine
python3 -m desk.controls 2026-10-13       # desk controls workpaper
python3 models/intu_model.py out.csv      # a long-term underwriting model
```

## Data and limits
- **Sources:** SEC filings (MetricDuck), Bigdata.com market, macro, news and company data, public historical CSVs in `data/history/` (see `manifest.json`), and the Anthropic Economic Index. Trust levels are in [`docs/methodology.md`](docs/methodology.md).
- **Blocked in the cloud environment:** Yahoo Finance, FRED, CoinGecko, SEC EDGAR, Stooq and CBOE; `config/desk.yaml` lists the hosts to allow.
- **Assumptions:** scenario probabilities, growth paths, exit multiples and cost presets are judgment calls and are labelled as such.
