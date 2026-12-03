# What this is
Research for one investor: "an ethical investor, not a gambler." **One goal: find undervalued US companies and measure their fair value against the current market price.** Nothing else. Research only: nothing here places orders or is investment advice.

# Start of every session
1. Read the latest `logs/<date>/handoff.md` and the standing rules at the top of `../docs/lessons-learned.md`.
2. Run `tools/connector_check.md` (MetricDuck and Massive work, and the market date).
3. On a trading day, follow `watchlist/DAILY_ROUTINE.md`: save the closes, `python3 terminal.py board`, then value the next candidate.
At the end: a dated entry in the lessons log for any mistake, and a new handoff note.

# The measurement
For every covered company the engine answers one question: **what is it worth today, and how does that compare with its price?**
- **Fair value per share today** = the company's value per share in 3 years (year-3 price plus dividends paid, from the engine model for its type) ÷ (1 + cost of equity)³, plus any one-off adjustments. It is the price that would earn exactly the cost of equity if the model's 3-year value comes true.
- **Cost of equity** = risk-free rate + beta × equity risk premium + any premiums the model names (`config/framework.yaml` `valuation`; refresh the risk-free rate weekly).
- **Today's net cash counts at face value** (v3.2, 2026-12-03, `valuation.cash_at_face`): the growth model carries it through the 3 years, and the engine adds back the cost-of-equity discount on it. Cash the company keeps from future FCF stays discounted. A control haircut on cash goes in `adjustments`.
- **Monte Carlo** (v3.1, 2026-12-03; 10,000 paths, seed 42, the same for every company): every scenario input is drawn along the analyst's scenario ladder (Bad → Strong, each scenario in the middle of its probability band). Each path draws its own input correlation, uniform in 0.3-0.9 (`input_correlation` ± `input_correlation_spread`), so no single correlation judgment decides. The Bad and Strong bands extend past their scenarios (`tails: extend`): each end band averages to its scenario, so the worst draws are worse than Bad and P10 is an honest downside. Optional FX, contingent-cost and warrant shocks. Each card states the sampling error of the chance (about ±0.5 points).
- **The answer:** median fair value (FMV_0 P50), mean and its 80% range (P10 = the downside), the margin of safety (FMV_0 P50 - price) / FMV_0 P50, the upside to the median, the chance the stock is worth more than its price, the inputs that move fair value most, the same chance with the inputs moving independently (correlation 0) and fully together (1) so a verdict that rests on that judgment is visible (the board marks it \*), and one verdict: **UNDERVALUED** (at least 75% of simulated fair values above the price), **OVERVALUED** (25% or fewer), **FAIRLY VALUED** in between (`config/framework.yaml` `verdict`).

| Command (from `framework-v2/`, or `python3 framework-v2/terminal.py ...` from the repo root) | Does |
|---|---|
| `python3 terminal.py board` | Every covered company at the latest close, ranked from most to least undervalued; writes `watchlist/board.md` and `watchlist/fair_value_history.csv` |
| `python3 terminal.py value <TICKER> [--pdf]` | One company's fair value card: `coverage/<T>/fair_value.md` and `.json` |
| `python3 terminal.py check` | Every model runs, every card matches its model, every covered company is `VALUED` in `master.csv`, ledgers are CRLF, tests pass |
| `python3 -m engine <TICKER>` | Prints a card without writing it |

# How a company is modelled
One model per company type, all 3 years out (`engine/`): `growth` (FCF after stock pay × year-3 EV/FCF; also compounders, cyclicals on normalized FCF, asset managers, exchanges), `financial` (tangible book × year-3 P/TBV), `real_asset` (AFFO × year-3 P/AFFO), `biotech` (drug outcomes). Every model has 3-4 scenarios whose chances add to 100%, **Bad first**, built from today's filed figures in a build sheet in `sources.md` before the first run. Chances, multiples and cost-of-equity inputs are judgment: say so. Use the `valuation-3y` skill to value a company.

# What is allowed
US-listed companies. **Never:** gambling, predatory or payday lending (pawn and buy-now-pay-later included), tobacco, controversial weapons, BRK.A, BRK.B, COST, LLY, or any company with a regulator finding of deceptive practice in the last 3 years. An open eligibility question goes in the model as `hold_reason` (the board flags it ⚑) and to the user.

# Data
| Use | Source | Rule |
|---|---|---|
| Financial statements, filings | **MetricDuck** | Quote the exact value and link the filing |
| Prices | **Massive** | Every price has a date |
| Company news, trial details | Company releases, ClinicalTrials.gov, FDA, via web | Link and date every item |
| Analyst targets, other people's models | Web | Comparison only, never an input |
- No number from memory. If a source fails, write `MISSING: <what>` and carry on.
- What management says on a call is a claim, not a fact.

# Writing rules
Plain words, short sentences, tables over paragraphs. Bad case first. Mark every estimate as an estimate and say how it was made. If the evidence does not support a conclusion, write "not enough evidence."

# Folders
`README.md`. Everything about one company lives in `coverage/<TICKER>/` (`model.json`, `sources.md`, `fair_value.md`, `fair_value.json`). Earlier narrative reports are in `archive/reports/` for reference only.

# Git
Work on a feature branch. Commit a model with its sources and its card. Before pushing: `python3 terminal.py check` (every model runs, every card matches its model, CRLF ledgers, tests at the repo root and in `framework-v2/`).
