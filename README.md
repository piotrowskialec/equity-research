# equity-research

[![tests](https://github.com/piotrowskialec/equity-research/actions/workflows/tests.yml/badge.svg)](https://github.com/piotrowskialec/equity-research/actions/workflows/tests.yml)

Research for an ethical investor, not a gambler. Research and education only: nothing here places orders, connects to a broker or is investment advice.

## One goal
**Find undervalued US companies and measure their fair value against the current market price.** Nothing else (simplified 2026-12-02; the earlier gates, events, sizing and market tools are in git history, last at commit `906f43a`).

For every covered company:
- **Fair value today** = the company's value per share in 3 years (year-3 price plus dividends, from the model for its type) ÷ (1 + cost of equity)³, plus any one-off adjustments.
- **Cost of equity** = risk-free rate + beta × equity risk premium + any premiums the model names.
- **One Monte Carlo** (10,000 paths, the same for every company) draws every scenario input along the analyst's Bad → Strong ladder and gives a distribution of fair values.
- **The answer:** median fair value and its 80% range, upside to the median, the chance the stock is worth more than its price, the inputs that move fair value most, and one verdict: **UNDERVALUED** (at least 75% of simulated fair values above the price), **OVERVALUED** (25% or fewer), **FAIRLY VALUED** in between.

## Where things stand
The latest board is [`framework-v2/watchlist/board.md`](framework-v2/watchlist/board.md): every covered company at the latest close, most undervalued first. Each session starts from the latest handoff in [`framework-v2/logs/`](framework-v2/logs/).

## Run
```bash
python3 framework-v2/terminal.py board          # every covered company at the latest close, ranked
python3 framework-v2/terminal.py value GNTX     # one company's fair value card
python3 framework-v2/terminal.py check          # every model runs, every card matches its model, tests pass
```

## Where to look
| What | Where |
|---|---|
| Rules | [`framework-v2/CLAUDE.md`](framework-v2/CLAUDE.md) |
| The numbers: cost-of-equity inputs, Monte Carlo settings, verdict thresholds, exclusions | [`framework-v2/config/framework.yaml`](framework-v2/config/framework.yaml) |
| Folder map | [`framework-v2/README.md`](framework-v2/README.md) |
| The daily run | [`framework-v2/watchlist/DAILY_ROUTINE.md`](framework-v2/watchlist/DAILY_ROUTINE.md) |
| One company: model, sources, fair value card | [`framework-v2/coverage/<TICKER>/`](framework-v2/coverage/) |
| Every company researched, with status and next step | [`framework-v2/watchlist/master.csv`](framework-v2/watchlist/master.csv) |
| Fair value vs price by day | [`framework-v2/watchlist/fair_value_history.csv`](framework-v2/watchlist/fair_value_history.csv) |
| **Lessons learned (read first)** | [`docs/lessons-learned.md`](docs/lessons-learned.md) |

## How a company is modelled
| Type | Value in 3 years comes from |
|---|---|
| Growth, compounders, asset managers, exchanges | Free cash flow after stock pay, priced at a year-3 EV/FCF; cyclicals on 5-year normalized owner FCF, never peak margins |
| Financials (banks, insurers, brokers, lenders) | Tangible book grown by kept earnings, priced at a year-3 price / tangible book |
| Real assets (REITs, infrastructure, regulated utilities) | AFFO per share, priced at a year-3 P/AFFO |
| Clinical-stage biotech | Each drug's outcome sampled from industry pass rates by trial stage, plus cash, minus spending |

Every model has 3-4 scenarios, bad case first, built from filed figures with every input sourced in `sources.md`. Scenario chances, multiples and cost-of-equity inputs are judgment and are labelled as such.

**Never valued:** gambling, predatory or payday lending (pawn and buy-now-pay-later lenders included), tobacco, controversial weapons, Berkshire Hathaway, Costco, Eli Lilly, or any company found by a regulator to have used deceptive practices in the last 3 years.

## Data
- **MetricDuck** (claude.ai connector): SEC financial statements and filing text; every figure links to its filing.
- **Massive:** daily closes and the 10-year Treasury yield.
- **Web:** company releases, trial details, FDA dates, cited with link and date.
- No number from memory: a missing figure is written `MISSING`. Run [`framework-v2/tools/connector_check.md`](framework-v2/tools/connector_check.md) at the start of any session that produces numbers.

## Skills and agents
- **Skill:** `valuation-3y` values one company and writes its fair value card.
- **Agent:** `market-scanner` saves the daily closes and finds new candidates worth measuring.

## Tests
CI ([`.github/workflows/tests.yml`](.github/workflows/tests.yml)) runs on Python 3.11 and 3.13: the root tests, the `framework-v2` tests, and `terminal.py check` (every model runs and every committed card matches a fresh run). Install `requirements.txt` first.

## Older work (kept for reference, not maintained)
- `framework-v2/archive/reports/`: the narrative company reports written before 2026-12-02.
- `memos/` and `models/`: the 30-year foundation memos (retired 2026-11-24): INTU, ADSK, NVDA, DECK, VEEV, LONN, DHR.
- `screens/`, `research_notes/`, `reports/`, `portfolio/`, and the trading desk in `desk/`, `backtests/`, `research/` and `config/desk.yaml`: the earlier 10- and 30-year approach, with prices from mid-October 2026.
