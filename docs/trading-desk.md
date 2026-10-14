# Research desk: operating manual

A team of six research agents that monitors markets, generates and tests trade ideas, filters them for risk and writes a daily briefing. **Research and education only.** Nothing here places orders, connects to a broker or moves money. Settings are in [`config/desk.yaml`](../config/desk.yaml). Each agent's brief is in [`.claude/agents/`](../.claude/agents/).

## Team
| Role | Agent file | Produces |
|---|---|---|
| Market Scanner | `market-scanner.md` | `research/<date>/scanner.md`, `data/snapshots/<date>/*.csv`, `research/<date>/candidates/scanner.json` |
| Fundamentals Analyst | `fundamentals-analyst.md` | `research/<date>/fundamentals.md`, `research/<date>/candidates/fundamentals.json` |
| Quant Strategist | `quant-strategist.md` | `backtests/results/<date>/` (summary, metrics CSVs, charts), `research/<date>/candidates/quant.json` |
| Risk Analyst | `risk-analyst.md` | `research/<date>/risk_review.md`, `research/<date>/approved.json` |
| Trade Planner | `trade-planner.md` | `research/<date>/trade_plans.md`, `research/<date>/trade_plans.json` |
| Report Writer | `report-writer.md` | `reports/daily_briefing_<date>.md`, `reports/charts/<date>/*.png` |

The Quant Strategist runs on a different model from the other five roles. The orchestrator sets each role's model when it launches the agent.

## Cycle
1. **Scan** (Market Scanner): snapshot every asset class, flag unusual moves, collect news and the calendar.
2. **Analyze** (Fundamentals Analyst and Quant Strategist, in parallel with the scan): company data, valuation gaps and catalysts; backtests and the current state of each systematic signal.
3. **Consolidate** (orchestrator): merge `candidates/*.json`, remove duplicates, apply the exclusions and investor profile, and write `research/<date>/candidates.md`.
4. **Risk review** (Risk Analyst): approve, adjust or reject each candidate; size it; check correlation, portfolio heat and stress scenarios.
5. **Plan** (Trade Planner): entry, stop, targets, size, scenarios and invalidation for each approved idea.
6. **Report** (Report Writer): the briefing, saved to `reports/daily_briefing_<date>.md`.
7. **Log**: each agent writes `logs/<date>/<agent>.md` (start and end times in UTC, tools used, data gaps, errors).

The full cycle runs once a day before the 08:00 UTC briefing. The 4-hourly run is a lighter monitoring pass. The Scanner refreshes the snapshot and checks every open plan's entry, stop and invalidation levels. The full pipeline runs only when a level is hit, a plan is invalidated or a move exceeds the unusual-activity thresholds. This avoids re-trading noise every few hours.

## Validation and paper trading
Systematic ideas follow one path: hypothesis, then backtest net of the full cost model, then the rejection engine, then the paper book, then review.
1. **Rejection engine** (`desk/validation.py`). It chooses parameters in-sample only. A rule must then pass every gate in `config/desk.yaml`: out-of-sample Sharpe and drawdown, 2x costs, walk-forward, deflated Sharpe (with the trial count taken from the ledger), parameter and sub-period robustness, and beating buy-and-hold.
2. **Experiment ledger** (`backtests/ledger.jsonl`). Every configuration and decision, failures included, with the code commit and data checksum. `desk.ledger.funnel` gives the research funnel.
3. **Paper book** (`research/paper/book.csv`, `desk/paper.py`). Active trade plans are forward-tracked with hypothetical fills at observed prices plus costs. Nothing is sent to a broker. The 4-hourly monitoring pass calls `paper.update` with the latest prices.
4. **Back office** (`desk/accounting.py`, `desk/variance.py`). Journal, statements and reconciliation for the paper account, plus variance of expected against actual results.
5. **Controls** (`python3 -m desk.controls <date>`). Run at the end of every daily cycle; any conclusion other than Effective goes in the briefing.
6. **Weekly review.** Compare paper results, in R multiples, with what the backtests claimed. A rule whose live behaviour diverges goes back to the hypothesis stage.

## Candidate idea schema (`research/<date>/candidates/<agent>.json`)
A JSON list. Each idea:
```json
{
  "id": "20261013-scanner-01",
  "asset": "XLE",
  "asset_class": "equity_etf",
  "direction": "long",
  "thesis": "One or two sentences.",
  "evidence": [{"fact": "Brent futures +73% YTD", "value": "73.49", "unit": "%",
                "source": "Bigdata.com market tearsheet (FMP)", "as_of": "2026-10-13T15:49Z", "url": "https://bigdata.com"}],
  "catalysts": [{"event": "US CPI (Sep)", "date": "2026-10-14T12:30Z"}],
  "horizon": "2-6 weeks",
  "signal": "Systematic rule behind the idea, if any",
  "backtest_ref": "backtests/results/2026-10-13/summary.md#section",
  "ethics": {"status": "pass", "notes": ""},
  "confidence": "low | medium | high",
  "proposed_by": "market-scanner"
}
```
`asset_class` is one of `equity`, `equity_etf`, `option`, `future`, `fx`, `crypto`, `rates`. `direction` is `long`, `short` or `neutral`.

## Rules every agent follows
1. **Research only.** Never place or route an order. Hypothetical paper tracking of research plans is allowed. Every output is labelled research and education.
2. **Provenance.** Every number cites its source and as-of time (tool and timestamp, or a file path). Never use a figure from memory. If data is missing, write `DATA MISSING: <what>, <why>` and move on.
3. **Profile and exclusions.** Apply `investor_profile` and `exclusions` from the config before proposing anything. Defined risk only; no leverage; no lottery tickets.
4. **No overfitting.** State how many configurations were tested and compare the best Sharpe with `desk.backtest.expected_max_sharpe`. Prefer rules that work across parameters, periods and markets.
5. **Uncertainty is explicit.** Label estimates, proxies and judgment calls. Confidence is low, medium or high, with a reason.
6. **Stay in your lane.** Write only your own output files. Read the others.
7. **Branding.** Cite Bigdata.com as "Bigdata.com" with a link to https://bigdata.com.

## Data
- **Live and recent:** Bigdata.com tearsheets (prices and returns across asset classes, the US yield curve, macro releases, calendars, company fundamentals, estimates, news and filings). Each snapshot is saved under `data/snapshots/<date>/`.
- **History for backtests:** `python3 -m desk.data` refreshes `data/history/` and writes `manifest.json` with each file's source, row count, first and last date, upstream checksum and quirks. Read the notes before using a series: the Shiller S&P 500 and the gold and 10-year series are monthly averages, and the energy series are spot prices, not futures.
- **Not reachable from the cloud environment:** Yahoo Finance, FRED, CoinGecko, SEC EDGAR, Stooq and CBOE are blocked by the network policy. `config/desk.yaml` lists the hosts to allow. SEC filings are still available through Bigdata.com's filings index.

## Tooling (`desk/`)
| Module | Purpose |
|---|---|
| `desk/data.py` | Download and load the history files; provenance manifest |
| `desk/backtest.py` | Vectorized backtests (decide at bar t, hold from bar t+1), metrics, in-sample and out-of-sample splits, parameter sweeps, event studies, luck benchmark for the best of N Sharpe ratios |
| `desk/risk.py` | Volatility stops, position sizing at a fixed risk per idea, reward/risk, portfolio heat, stress tests, correlation |
| `desk/indicators.py` | Technical indicators from their published definitions (moving averages, RSI, MACD, Bollinger, Keltner, Donchian, ATR, ADX, SuperTrend, PSAR, Ichimoku, VWAP, OBV, MFI, CMF, pivots, volume profile and more), all causal |
| `desk/execution.py` | Cost model and net-of-cost simulation: net = gross - fees - spread and slippage - impact - other |
| `desk/validation.py` | The rejection engine |
| `desk/ledger.py` | Experiment ledger and research funnel |
| `desk/paper.py` | Paper-trading book for active plans |
| `desk/accounting.py` | Paper-account back office: double-entry journal, trial balance, income statement, balance sheet, cash flow, three-way reconciliation (book, journal, plans) |
| `desk/variance.py` | Expected vs actual: macro surprises vs consensus, plan expected R vs realized R, forecast bias and error, P&L bridge |
| `desk/controls.py` | Desk controls tested SOX-style (ethics gate, risk limits, no look-ahead, ledger, provenance, balanced books, reconciliation, research-only); writes `research/<date>/controls.md` |
| `desk/charts.py` | PNG line, bar and heatmap charts in the briefing's house style |
| `desk/openbb_source.py` | OpenBB Platform adapter (official `openbb` package): TTM FCF and stock comp from SEC filings, daily prices and option chains from CBOE, FRED series. Failures raise `DataMissing` with a ready "DATA MISSING:" line naming the host to allow |

Dependencies: Python 3 with pandas, numpy, matplotlib, PyYAML and tabulate (`requirements.txt`). OpenBB is optional and heavy, so it has its own file: `python3 -m venv .venv && .venv/bin/pip install -r requirements.txt -r requirements-openbb.txt`, then `.venv/bin/python -m desk.openbb_source check` shows which providers are reachable. FRED needs a free key in the `FRED_API_KEY` environment variable (an environment secret, never committed). `models/portfolio_fcf_dca.py --sec` refreshes the model's FCF figures from SEC filings. Tests: `python3 -m unittest discover tests`.
