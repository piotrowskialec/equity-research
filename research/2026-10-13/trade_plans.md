# Trade plans: 2026-10-13

Research and education only: hypothetical plans for analysis, never orders. Sizes on $100,000 reference equity, from `risk_review.md`. Machine-readable copy in `trade_plans.json`; active plans are tracked in the paper book (`research/paper/book.csv`). The Trade Planner agent could not run (account session limit), so the orchestrator applied the brief.

## Summary
| Asset | Direction | Entry zone | Stop | T1 | T2 | R/R to T1 | Size | Risk | Confidence | Expires |
|---|---|---|---|---|---|---|---|---|---|---|
| SPY | Long | 767.70-780.00, after CPI | 722.00 | 887.00 | 920.00 | 2.0 | 12.9 units (10%) | 0.70% | Medium | 2027-10-13 |
| IEF | Long | 89.00-89.30, after CPI | 88.40 | 91.56 | 94.26 | 3.2 | 112 units (10%) | 0.08% | Low | 2026-12-11 |
| SPY put spread | Hedge | Set from a live chain | Premium | n/a | n/a | n/a | Premium at most 0.5% | 0.50% | Low | Watch only |
| XLE | Long | Watch 62.80-63.50 | 57.30 if entered | n/a | n/a | below 2 today | n/a | n/a | Low | Watch only |
| VRT | Long | After Oct 21 results | n/a | n/a | n/a | n/a | n/a | n/a | Low | Watch only |

## 1. SPY long: trend filter
- **Why:** the S&P 500 is above its 12-month average. That rule was the only one of six to clear every gate of the rejection engine (`backtests/results/2026-10-13/summary.md`).
- **Entry:** only after the Oct 14 CPI print, and only if SPY holds 767.70 (the S&P 500's 50-day average translated to SPY) or better, up to 780.
- **Stop:** 722.00, about the 200-day average.
- **Systematic exit:** the monthly S&P 500 average closes below its 12-month average (about SPY 710 today), even if the price stop hasn't been hit.
- **Thesis invalidation:** core CPI re-accelerating to 0.4% m/m or more, together with a break of the 200-day average.
- **Targets:** T1 887 (2R, +14%) and T2 920. Time stop: 12 months. Realistically the trend rule, not T1, ends most holds.
- **Scenarios (judgment):**

  | Case | Probability | Outcome | R |
  |---|---|---|---|
  | Bull | 35% | T1 within 12 months | +2.0R |
  | Base | 40% | Trend rule exits roughly flat | ±0.2R |
  | Bear | 25% | Stop | -1.0R (worse on a gap) |

  Expected value is about **+0.45R**.
- **Monitoring:** daily close against 767.70 before entry and 722 after; the monthly trend rule; CPI, Warsh and FOMC.

## 2. IEF long: conditional mean reversion in Treasuries
- **Why:**
  - The 10-year hit a 24-year high last week while payrolls (+29K) and core PCE (3.0%) came in soft.
  - The 1-month RSI was 26.4.
  - Counter-evidence: markets price about 75 bp more global tightening.
- **Entry:** 89.00-89.30, only after CPI, and only if the 10-year stays below 5.365%.
- **Stop:** 88.40, below the 52-week low of 88.64.
- **Thesis invalidation:** the 10-year above 5.365%.
- **Targets:** T1 91.56 (50-day average; +2.7%, 3.2R) and T2 94.26 (200-day average). Time stop 2026-12-11.
- **Scenarios (judgment):**

  | Case | Probability | Outcome | R |
  |---|---|---|---|
  | Bull | 30% | T1 | +3.2R |
  | Base | 30% | Time stop | ~+0.5R |
  | Bear | 40% | Stop | -1R |

  Expected value is about **+0.71R**, on a tiny position (0.08% risk).
- **Monitoring:** the CPI print, the 10-year against 5.365%, and IEF against 88.40.

## 3. SPY put spread: hedge
- **Structure:** long a put about 5% out of the money (around SPY 738), short a put about 12% out of the money (around 683), 60-90 days to expiry. The premium is capped at 0.5% of equity. Defined risk, allowed by the profile.
- **Evidence:** after VIX closed below 16, it rose on average 2.0 points over 63 days (61% of the time; 90th percentile +6.7 points).
- **Status:** watch only. `DATA MISSING: option chain; no options data source this cycle`, so strikes, premium and reward/risk can't be set yet.
- **Invalidation:** VIX above 20 before entry, when protection is no longer cheap.

## 4. XLE: watch only
Risk rejected it as a trade today: after oil spikes, forward returns are flat, the momentum rule failed, and the reward/risk is below 2. Re-check on a pullback to 62.80-63.50 (the 50-day average) with fresh evidence. Invalidated by a verified Hormuz reopening.

## 5. VRT: watch only
Q3 results come on Oct 21 at 15:00 UTC. Rebuild the case with fresh fundamentals after the print.
