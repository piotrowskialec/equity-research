# What this is
Research for one investor: "an ethical investor, not a gambler." Find stocks in any US equity facet (growth, compounder, financial, biotech, cyclical, real assets, special situations; widened 2026-11-28) worth owning **before** a known event (earnings, trial results, FDA decisions, rate decisions) and estimate what they are worth **3 years** out. Research only. Nothing here places orders or is investment advice.

# Start of every session
1. Read the latest `logs/<date>/handoff.md`: where things stand and what's next.
2. Read the standing rules at the top of `../docs/lessons-learned.md`.
3. Run `tools/connector_check.md`.
4. On a trading day: run the daily watchlist (`watchlist/DAILY_ROUTINE.md`): save the closes, `python3 tools/daily_watch.py`, work the alerts, take one step forward.
At the end of a session: add a dated entry to the lessons log, fold any new rule into the digest and into the agent or skill that does that work, and write a new handoff note.

# The goal, in numbers
- Buy only when the expected return is at least **15% a year over 3 years** and the worst case is survivable.
- Rank ideas by **compounded return** (average of log returns, which punishes big losses), then by **worst-case loss**.
- Being early means knowing the event date and what the market already expects (options-implied move, consensus), then holding a view backed by evidence. It does not mean guessing outcomes.

# What is allowed
- Facets (`config/framework.yaml` `universe.sectors`, which maps all 11 GICS sectors plus special situations): growth (revenue growth ≥ 15% a year), compounder (slower, durable), financial (banks, insurers, brokers, payments, asset managers), biotech, cyclical (industrials, materials, energy, homebuilders, on 5-year normalized owner FCF), real assets (REITs, infrastructure, regulated utilities), special situations (spin-offs, holding companies, sum-of-parts, net-cash stubs). Growth below 15% is no longer an exclusion (2026-11-28); it clears the same hurdles.
- US-listed. Core Tier: market value ≥ $500M and average daily trading ≥ $5M. Small-Cap Discrepancy Tier: $200M–$500M or $1M–$5M; set `"small_cap": true` and the size cap is 2%.
- Never: gambling, predatory or payday lending, tobacco, controversial weapons, BRK.A, BRK.B, COST, LLY. Pawn and buy-now-pay-later lenders count as predatory lending (user decision, permanent since 2026-11-28; lessons rule 57).
- A regulator finding of deceptive practice in the last 3 years removes the name. Record the finding and the date it expires.

# Data
| Use | Source | Rule |
|---|---|---|
| Financial statements, filings, earnings dates, call transcripts | **MetricDuck** | Quote the exact value and link the filing |
| Prices, price history, options | **Massive** | Every price has a date |
| Trial details, FDA dates, company news | Company releases, ClinicalTrials.gov, FDA pages, via web | Link and date every item |
| Analyst targets, other people's models | Web | Comparison only, never an input |

- No number from memory. If a source fails, write `MISSING: <what>` and carry on.
- What management says on a call is a claim, not a fact. Machine transcripts can mishear numbers.
- Data older than 30 days is out of date. Show the date next to the number.

# How to value a company
One model per company type, all in `engine/`, all on a 3-year horizon, all run the same way:
```
python3 -m engine coverage/<TICKER>/model.json coverage/<TICKER>/projection.csv
python3 terminal.py value <TICKER> [--mc] [--pdf]     # v2.1: the same, plus Monte Carlo, base rates, sync, check and PDF
```
**One command center (v2.1, 2026-12-02):** `python3 terminal.py dashboard | daily [--date] | value <T> [--mc] [--pdf] | audit <T> | doctor`, from `framework-v2/` or as `python3 framework-v2/terminal.py ...` from the repo root. Every tool takes a ticker, a coverage folder or a report path from any directory (`tools/_paths.py`).
| Type | Value comes from | Model |
|---|---|---|
| Growth | Free cash flow after stock pay, priced at a year-3 multiple | `engine/growth.py` |
| Financial (banks, insurers, brokers, lenders) | Tangible book value grown by retained earnings, priced at a year-3 price / book; buybacks at market price | `engine/financials.py` |
| Capital-light financial (asset managers, exchanges) | As growth: FCF after stock pay, with dividends from FCF | `engine/growth.py` |
| Biotech | Each drug: peak sales × chance of approval, discounted; plus cash, minus burn | `engine/biotech.py` |
| Compounder, cyclical, special situation | As growth (cyclicals on 5-year normalized owner FCF, never peak margins; holding companies add `coverage/<T>/sotp.json` and `tools/sotp_check.py`) | `engine/growth.py` |
| Real asset (REITs, infrastructure, regulated utilities) | AFFO per share grown and priced at a year-3 P/AFFO, plus dividends from AFFO | `engine/real_assets.py` (`type: real_asset`) |

Every model needs 3–4 scenarios whose chances add to 100%, starting with the bad one. The engine prints the expected return, compounded return, chance of loss, worst case, buy-below and trim-above prices, any warnings, and the decision.

**Every model file must have:** `price_date` (YYYY-MM-DD), `worst_drawdown_2y` (the stock's real worst 2-year fall, e.g. -0.55) with `drawdown_since` (the first close behind it: at least 5 years back, or since listing with `listed_on`; Massive gives 2 years, so fill the rest from MetricDuck; `tools/drawdown.py` computes both from `prices.csv`), `next_event_date` with `next_event_basis`, and `single_event` (true when one event decides the value: hurricane-exposed insurers, single-asset biotech). Add `implied_move` when the event is within 30 days. Financial models need `tangible_book_per_share` and `payout_ratio`; biotech needs the catalyst `date`, `cost_after_year3_mn` per drug, and a `chance_source` for any overridden chance. `hold_reason` blocks a BUY for something the engine can't see (e.g. a sum-of-parts check still to do). Real-asset models need `affo_per_share0`, `payout_ratio` (of AFFO) and `net_debt_to_ebitda` (above 7x needs a `leverage_note`). `small_cap: true` (optional, default false) caps the size at 2%. Targets are never set in a model file. The `valuation-3y` skill lists every field.

**v2.1 blocks (optional; legacy models fall back cleanly):** `historical_trough` (`price`, `date`, optional `net_cash_per_share`, `ev_multiple` with `multiple_basis`) switches Gate 4 to the trough floor below; `fmv_config` adds the present-day value FMV_0 (`engine/fmv.py`: year-3 EV on EBIT and FCF, discounted at Ke = r_f + beta × ERP + small-cap premium + governance spread, plus 3 years' FCF, haircutted net cash, minus a contingent reserve, with warrant dilution only above the strike; cash-haircut sensitivity; a 5-year owner-earnings DCF cross-check); `mc_config` feeds the core Monte Carlo (`engine/montecarlo.py`: seed 42, Cholesky-correlated drivers, FX and contingent shocks; it warns when the deterministic Base case sits outside percentile 40-60). FMV_0 and the Monte Carlo are cross-checks: they never change a gate. SBC is the worked example.

After every engine run, `python3 tools/base_rates.py <TICKER>` tests the model against the live 10-year yield and corporate base rates (exit FCF yield vs r_f − 1%, Gordon-fair P/TBV, size-bucketed growth from the Base Rate Book, +500bp margin expansion, Strong-case skew). Its WARNING and FLAG lines are questions the report must answer; they never change a gate.

# The decision (made by the engine, not by hand)
`engine/common.decide` rates a company **BUY only if every gate passes**, using `config/framework.yaml`:
1. The price is dated and no older than 30 days.
2. The price is at or below buy-below (expected return ≥ 15% a year).
3. The compounded return is ≥ 5% a year. This blocks long shots whose average looks good only because of a rare big win.
4. The bad case is at least as bad as the stock's real worst 2-year fall, measured on at least 5 years of prices (or since listing). **Strict by the user's decision (2026-11-26):** the Bad case's loss is measured from the price being rated, so a stock can't become a BUY just by falling; when no buy window exists, only new evidence or a rebuilt Bad case changes that. **v2.1 (user brief 2026-12-02), for a model with a `historical_trough` block:** the Bad case's year-3 value must be at or below the real trough × 1.05 (the trough adjusted for the change in net cash per share since then), or its year-3 multiple at or below the trough multiple on the model's own basis; the floor does not move with the price, so the buy window has no lower bound. Plus **4b. worst case within the loss budget:** size limit × the Bad case's loss ≤ `limits.max_single_name_loss` (2.5%, the repo default by the user's decision of 2026-12-02; a name that fails it at 5% is sized down to 2–3% with `size_cap` and `size_cap_reason` in its model, never given a looser budget). Legacy models keep the strict test until migrated on evidence (lessons rule 62).
5. No critical model warning (for example: cash runs out before year 3, FCF not positive in year 3, a catalyst with no date, a missing payout ratio).
6. No analyst hold (`hold_reason`).
7. An event within 30 days has its options-implied move recorded. An event dated before the price date fails until its outcome is recorded and the next event is dated.

The engine also prints every result again with year-3 multiples 20% lower, the **buy window** (the prices at which buy-below, the compounded floor and the drawdown gate all pass; often none), and, for growth models, the year-3 margin or multiple the Expected path needs to return 15% a year.

Otherwise the rating is WATCH, with the failed gates listed. The engine also gives the size limit (5%, or 2% for single-event companies) and what the worst case would cost the portfolio. PASS (don't follow) is an analyst call, recorded with the reason.

Use the `valuation-3y` skill to build a company report.

# Events
- Keep `events/calendar.csv` current: date, ticker, event, what the market expects, source.
- Before every event: options-implied move (`python3 tools/implied_move.py`, which uses `engine/earnings.py implied_move`), our scenario prices for each outcome, and whether the current price already reflects our view.
- After every event: record the outcome next to the prediction in `events/scorecard.csv`. This is how we measure whether the system is right. Review the hit rate and the size of misses every quarter.

# Position limits
- Max 5% of the portfolio per company at cost.
- **Max 2% per company whose value depends on one event** (a single trial or FDA decision). Max 10% in all such companies together.
- **Max 2% per small-cap company** (Small-Cap Discrepancy Tier).
- `python3 tools/portfolio_stress.py` shows overlap (type, single-event total, shared risks in `portfolio/risk_tags.csv`, and since 2026-11-28 daily and downside betas to SPY and return correlations from the 2-year daily closes in `watchlist/bars_2y/`, with pairs and clusters at |ρ| ≥ 0.60) and the book's loss under four historical crisis templates next to each engine Bad case.
- Show what the portfolio loses if the worst case happens.
- Never size a position from the Kelly formula.

# Writing rules
- Plain words, short sentences, tables over paragraphs. No jargon a smart non-specialist would need to look up; if a term is unavoidable, define it once.
- Bad case first.
- Mark every estimate as an estimate and say how it was made. Scenario chances and year-3 multiples are judgment: say so.
- If the evidence does not support a conclusion, write "not enough evidence."

# Folders
See `README.md`. Everything about one company lives in `coverage/<TICKER>/`.

# Git
Work on a feature branch. Commit the model file with the report it produces. Before pushing, run `python3 -m unittest discover tests` (it also runs both checks below), `python3 tools/check_report.py coverage/<TICKER>` for each new or changed report (0 untraced numbers), and `python3 tools/check_coverage.py` (every report title, gate list, watchlist row and `prices.csv` matches the engine, each `watchlist/master.csv` row points at the latest report with no finished step left in it, each `events/calendar.csv` view matches the engine, each latest report states the buy window, the MetricDuck price windows have no gaps, the ethics searches are complete or held, and `watchlist/compounder_scores.csv` and `watchlist/discovery_log.csv` are valid and CRLF). Add compounder scores with `python3 tools/compounder.py add` and discovery rows with `python3 tools/discovery.py add` (facets A–H). Read-only tools that must keep running: `tools/macro_regime.py` (regime, 155-year analogs, playbook; `record` is the only writer of `macro/snapshots.csv`), `tools/base_rates.py`, `tools/discrepancy.py watchlist|triage`, `tools/dislocation_sql.py`, `tools/sotp_check.py`, `tools/portfolio_stress.py`, `tools/catalyst_radar.py` (next 45 days of events and deadlines, ethics-exclusion expiries, buy-window velocity, research freshness). `tools/update_bars.py` is the only writer of `watchlist/bars_2y/` and `python3 tools/macro_regime.py tape` the only writer of `macro/market_tape.csv` (both append-only and idempotent). Append calendar and scorecard rows with `python3 tools/csvrow.py`. After a daily watchlist run, `python3 tools/check_daily.py <date>` must also pass (report filled in, mistakes in the lessons log, handoff written).
