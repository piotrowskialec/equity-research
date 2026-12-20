# Strategy library

One API, comparable strategies. Each strategy states a thesis, a
status, and a picks function over a screen snapshot. Walk-forward
research and paper forward testing judge them all the same way;
champion selection crowns none below the evidence gates
(>= 12 windows, deflated Sharpe t >= 2.27, >= 8 weeks paper).

## Registered Dec 19, 2026
- **universe_equal_weight** (benchmark) — every SCREENING name,
  equal weight. The bar strategies must beat.
- **screen_top20** (paper) — top 20 by composite screen score.
- **screen_er_top20** (paper) — top 20 by modeled expected return.
- **fcf_yield_top20** (paper) — top 20 by owner-FCF yield alone.
- **graded_accumulate** (paper) — v2 ACCUMULATE names from the grade
  report (12 names at seeding). Walk-forward windows carry look-ahead
  (current grades on past snapshots); paper marks are the clean test.
- **feroldi_phase** (shadow) — phase-first valuation lens; no
  snapshot signal yet.
- **catalyst_event** (shadow) — dated-catalyst entries; tracked in
  the catalyst ledger until it produces a picks signal.

## First walk-forward (Dec 19, 2026)
20 valid snapshots, Nov 3 – Dec 18, 2026; 19 windows; equal-weight,
log returns, no costs/dividends; universe changed Nov 24 mid-sample.
- universe_equal_weight: mean -0.22%/window, Sharpe t -0.52
- graded_accumulate: mean -0.41%/window, t -0.94 (look-ahead caveat)
- fcf_yield_top20: mean -0.63%/window, t -1.34
- screen_top20: mean -0.67%/window, t -1.33
- screen_er_top20: mean -0.68%/window, t -1.42
- Champion: none. Nothing clears the gates; the screen's top ranks
  underperformed the universe over this stretch (not significant at
  |t| >= 2, directionally negative). Paper-forward from Dec 18
  closes is now the live test. This is the system working: it
  refuses to trust its own rankings until they earn it.

## Paper forward testing
Seeded Dec 18, 2026 closes; marked each Saturday to Friday closes.
Hypothetical equal-weight portfolios. No real money, no trades,
no sizing advice — measurement only.

## Equations added Dec 19, 2026 (evening)
Information coefficient (rank correlation, signal vs forward
return), excess vs benchmark with t-stat, hit rate, probabilistic
Sharpe ratio, max drawdown. Three new paper strategies registered
and backtested: quality_tilt, low_leverage_fcf, margin_top20.
- IC[screen_score] -0.022 (t -1.15); IC[er] -0.028; IC[fcf_yield]
  +0.005 (only positive, noise-level); IC[margin] -0.016.
- screen_top20 excess -0.46%/window, excess t -1.82, hit rate 26%.
- low_leverage_fcf least-bad: excess -0.38%, hit rate 53%.
- quality_tilt and margin_top20 worse than the base screen.
Reading: over Nov-Dec 2026 the composite ranking carried no
positive signal; the catalyst framing (events, not rankings) is
the right deliverable. One market stretch is not proof — paper
forward + more windows separate regime from signal. No champion.
