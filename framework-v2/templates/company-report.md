# {Company} ({TICKER}): {BUY | WATCH (engine) | PASS (analyst call)}, buy below {buy_below}
*Price {price} on {price_date} (Massive). Data through {latest filing, linked}. Type: {growth | financial | biotech | real_asset}. Engine run: `python3 terminal.py value {TICKER} --mc --pdf` (or `python3 -m engine coverage/{TICKER}/model.json`).*

**In one sentence:** {why, in plain words; every number from the engine run}

| Expected return / yr | Compounded / yr | Chance of loss | Worst case | Buy below | Trim above |
|---|---|---|---|---|---|

**Engine decision: {BUY | WATCH}.** Gates that failed: {each failed gate and its reason, as printed}. Warnings: {as printed, or none}. {If PASS: the reason this is not worth following.}

**Buy window:** {the engine's "Buy window" line: its range ("x to y", or "at or below y" on the v2.1 floor gate), or that no price passes, with the Bad case's fall at buy-below}. A price below buy-below is not a buy unless it is inside this window.

## Executive verdict and present-day value
*v2.1 models (`fmv_config` in `model.json`; `engine/fmv.py`). A legacy model writes "FMV_0: not modelled (legacy model)" and skips the tables.*

**Verdict:** {two or three sentences: the decision, the one number that decides it, what would change it}.

| FMV_0 measure | Value / share | Margin of safety at {price} | FMV buy-below |
|---|---|---|---|
| Monte Carlo P50 (`monte_carlo_summary.json`) | | | |
| Monte Carlo mean | | | |
| Deterministic base ({Expected}) | | | |
| Scenario-weighted | | | |

Waterfall ({Expected} case, $M): year-3 operating EV (EV/EBIT and EV/FCF, blended) → discounted at Ke {x%} → + PV of 3 years' FCF → + haircutted net cash → − contingent reserve (**modelled stress range**, not a filed figure) → ÷ shares, with warrant dilution only where the year-3 price is above the strike. Ke = r_f + beta × ERP + small-cap premium + governance spread, each with its source or `MISSING`.

| Cash haircut | 0% | 40% | 60% |
|---|---|---|---|
| FMV_0, deterministic base | | | |
| FMV_0, scenario-weighted | | | |

**3-year exit vs 5-year owner-earnings DCF:** FMV_0 {x} vs DCF {y} ({gap}%). {Why they differ: terminal growth, ROIC fade to the sector median, reinvestment.}

## 1. Next event
| Date (basis) | Event | Market expects (implied move, data grade) | Our view | If good | If bad |
|---|---|---|---|---|---|

Is our view already in the price? {yes / no, with the arithmetic}

Price change over the last 20 trading days: {x%}. {If over 15%: the cause, with a source.}

## 2. Scenarios (bad case first)
| Scenario | Chance | What has to happen | Price in 3 years | Return / yr |
|---|---|---|---|---|

- **With year-3 multiples 20% lower:** expected {x%}/yr, buy below {y}, rating {z}.
- **Bad case check:** legacy models: bad case {x%} against the real worst 2-year fall {y%} ({dates}). v2.1 models: the Bad case's year-3 value against the trough floor (trough {price} on {date}, net-cash adjustment, × 1.05) and the multiple path, as the engine prints them; plus the loss-budget gate.
- **Guidance check:** the Expected case against the company's own guidance or target.
- **What the Expected path needs (growth):** {margin}% year-3 margin or {multiple}x (engine), against the company's own margin history {range}.
- **Changes after the first run:** {each input changed after seeing engine output: old → new and why, or "none"}.
- Chances and year-3 multiples are judgment. Reason for each: {…}. Any multiple cited from history or peers is converted to our FCF basis (after stock pay and leases).

## 3. Probabilistic valuation and Monte Carlo stress test
*`engine/montecarlo.py` (v2.1): N paths, fixed seed, Cholesky-correlated drivers, FX and contingent-liability shocks, conditional warrant dilution. Legacy models without `mc_config`: write "not modelled".*

| | P5 | P10 | P25 | P50 | Mean | P75 | P90 | P95 | CVaR 5% |
|---|---|---|---|---|---|---|---|---|---|
| Year-3 price | | | | | | | | | |
| FMV_0 | | | | | | | | | |

- P(FMV_0 > price) {x%}; P(3-year return ≥ the 15% hurdle) {x%}; P(loss > 25%) {x%}; P(loss as deep as the real worst fall) {x%}.
- **Sensitivity (Spearman ρ with the year-3 price), ranked:** {driver ρ, …}.
- **Calibration check:** the deterministic Base case sits at percentile {p} of the simulated year-3 prices (and {q} of FMV_0). Outside 40–60 the engine prints a CALIBRATION WARNING: say why (e.g. every Expected input is above its probability-weighted mean) and which number the decision should lean on.

## 4. The numbers
- **Growth:** revenue, organic growth (goodwill check), FCF from the company's reconciliation, stock pay, FCF after stock pay, net cash or debt, shares (3 years + last 4 quarters).
- **Financial:** tangible book per share, ROE on tangible equity (6 years and its average), one-offs removed, credit losses, capital ratio, deposits or premiums growth, payout.
- **Biotech:** cash, yearly burn, runway in quarters; each drug's stage, trial, peak sales estimate, chance of approval (and source if overridden), development cost after year 3, and value.

## 5. Inside Management's Mind (incentives, revealed preferences and next moves)
*Keep two kinds of statement apart. **Filed Fact:** a number or event from a filing or dated company document, cited to `sources.md`. **Behavioral Inference:** our reading of what the facts imply about how management thinks; label it "Inference" and never present it as a fact. No motive is asserted as fact.*

**Control and payoff map**

| Who | Voting control | Economic interest in our shares | Other payoffs (fees, related-party transfers, pay, perks) | Filed Fact source |
|---|---|---|---|---|

**Say vs do audit**

| Stated strategy or promise (who, when) | What the cash did (pricing, M&A, insider sales, related-party deals, cash kept or returned, buybacks / dividends, internal controls) | Filed Fact source | Inference |
|---|---|---|---|

**Operating reflexes under stress:** what management cut, what it protected, and what it shifted onto others in the last shock (Filed Facts), and what that implies it will do in the next one (Inference).

**12–24 month behavioral forecast** (each prediction falsifiable: a metric, a threshold, a date and where we will check):

| # | Prediction (Inference) | Measured by | Confirms if | Refutes if | First check |
|---|---|---|---|---|---|
| 1 | | | | | |
| 2 | | | | | |
| 3 | | | | | |

- **Trust-rebuilding signposts:** {observable actions that would earn a smaller governance discount, each with its filing}.
- **Kill-switch triggers:** {behaviours that would end the thesis at once, each with a threshold}; they also appear in section 6.

## 6. What would prove us wrong
Three measurable things, each with a number: {metric, level, when we will know}.

## 7. Position
Size limit from the engine ({5% or 2% single-event or small-cap}), the buy window (the engine's range, or "no price passes every gate"; never "buy at ≤ buy-below"), and what the portfolio loses in the worst case (v2.1: the loss-budget gate's line).

## 8. Ethics check
| Where (search words, date) | Finding | Date | Deceptive practice? | Counts until |
|---|---|---|---|---|

One row each for: the 10-K/10-Q legal note, SEC, FTC, CFPB, state attorneys general, FDA (biotech), and every other regulator the legal note names (foreign ones included). A finding of deceptive practice in the last 3 years excludes the name. If a finding can't be classified, it is a `hold_reason` and a question for the user.

## 9. Estimates and gaps
Every input that is an estimate (with how it was made), every modelled stress range, and every `MISSING` item.

*Research, not personal financial advice.*

<!-- Before committing: python3 terminal.py audit {TICKER} (check_coverage + check_report: 0 untraced numbers). -->
