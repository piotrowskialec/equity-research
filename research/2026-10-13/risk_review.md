# Risk review: 2026-10-13

Research and education only. Limits from `config/desk.yaml`: 1% risk per idea, at most 10 positions, 6% total heat, 2% per cluster, 10% notional cap, no leverage, reward/risk at least 2. Reference equity: $100,000. Sizes come from `desk.risk.position_size`. The Risk Analyst agent could not run (account session limit), so the orchestrator applied the brief.

## Regime
| Dimension | Reading | Source |
|---|---|---|
| Trend | S&P 500 7,789 above its 50-day (7,703) and 200-day (7,255) averages; the monthly trend rule is long | Bigdata.com country tearsheet; backtest suite |
| Breadth | Russell 2000 below its 50-day average; small caps -6.1% vs the S&P 500 over 1M | Bigdata.com market tearsheet |
| Rates | 10-year 5.24% (24-year high of 5.365% last week); Fed 4.00% after a September hike | Bigdata.com country tearsheet; scanner |
| Inflation | August CPI 3.4% y/y; September consensus 3.6% (prints Oct 14); ISM prices paid 77.9 | Bigdata.com country tearsheet |
| Growth | September payrolls +29K; Q2 GDP 2.2% annualized | Bigdata.com country tearsheet |
| Volatility | VIX 15.45, below its 200-day average (18.08) | Bigdata.com |
| Shock | Oil +63-73% YTD on Hormuz disruption; KOSPI -12.7% in a month | Bigdata.com market tearsheet |

Reading: an inflationary late-cycle regime with a rising-rate shock and calm implied volatility. Historically, when the 10-year was at or above 5% and up at least 1 pp in 12 months, S&P 500 12-month forward returns averaged +8.0% (69% positive), against +9.3% (74%) in all months. That is not much worse, but the sample is essentially one regime (1979-85) (`backtests/results/2026-10-13/event_spx_after_high_rising_yields.csv`).

## Decisions
| Idea | Vol (source) | Entry ref | Stop | Stop dist. | Units | Notional | Risk | Cluster | Decision |
|---|---|---|---|---|---|---|---|---|---|
| SPY long (trend filter) | 15.45% (VIX, proxy) | 776.69 | 722.00 | 7.0% | 12.9 | 10% | 0.70% | US equity beta | **ADJUST**: enter only after CPI and above ~767.7 |
| IEF long (conditional) | 6.11% (20-day realized) | 89.15 | 88.40 | 0.8% | 112 | 10% | 0.08% | Rates and inflation | **ADJUST**: entry 89.00-89.30 only, after CPI |
| SPY put spread (hedge) | n/a | live chain | premium | n/a | n/a | n/a | 0.50% max | Hedge | **APPROVE**, premium-capped; watch only until priced |
| XLE long | 22.77% (20-day realized) | 66.86 | 57.28 (vol stop) | 14% | n/a | n/a | n/a | Oil | **REJECT as a trade today; keep on watchlist** |
| VRT long | n/a | n/a | n/a | n/a | n/a | n/a | n/a | AI capex | **WATCH**: no verified fundamentals; Oct 21 results |
| INTU long | n/a | n/a | n/a | n/a | n/a | n/a | n/a | n/a | **EXCLUDED** by the ethics gate |

Reasons:
- **SPY:** the only idea backed by a rule that passed every gate (out-of-sample Sharpe 0.87 vs 0.74 buy-and-hold; max drawdown -19% vs -51%; deflated Sharpe probability 1.00). The 10% notional cap binds, so risk is 0.70%. The VIX proxy understates single-day gap risk on a CPI morning, hence no entry before the print.
- **IEF:** from 89.52 the first target (the 50-day average, 91.56) is only 1.8R, below the 2R minimum; from 89.15 it is 3.2R. Small risk (0.08%) because the notional cap binds on a low-volatility asset. It shares inflation risk with SPY: a hot CPI hurts both.
- **XLE:** after WTI's 12-month gain exceeded 50% (16 episodes since 1987), the next 126 days averaged -0.8% (median -0.6%), against +6.1% for all days. The momentum rule on WTI also failed the rejection engine (out-of-sample Sharpe 0.01). XLE is 0.3% below its 52-week high with an RSI of 68.7, and a volatility stop sits 14% away, so a 2R target would need +28%. The evidence doesn't support chasing it.
- **VRT:** the price gap to targets is not evidence. Re-check after results with fresh fundamentals.
- **INTU:** the FTC finding (2024-01-22) is inside the 3-year gate.

## Book (if both entries fill)
- Positions: 2 (plus the hedge once priced). Heat: 0.70% + 0.08% + 0.50% premium = **1.28%**, within the 6% limit.
- Clusters: SPY and IEF are normally offsetting, but in an inflation shock they lose together. Combined risk 0.78%, within the 2% cluster limit.

## Stress tests (% of equity; SPY and IEF at 10% notional each, hedge excluded because it isn't priced)
| Scenario | Shocks assumed | P&L |
|---|---|---|
| Equities -10% | SPY -10%, IEF +1% | -0.90% |
| 10-year +50 bp | IEF -3.7% (duration ~7.4), SPY -3% | -0.67% |
| Stagflation | SPY -10%, IEF -3.7% | -1.37% |
| Oil -20% | SPY +1%, IEF +0.5% | +0.15% |
| Dollar +3% | SPY -1.5% | -0.15% |
| Semiconductors -15% | SPY -2% (index weight proxy) | -0.20% |

The shock mappings are judgment proxies, not estimated betas: there is no daily ETF history in this environment.

## Event risk inside the horizons
CPI (Oct 14), PPI and retail sales (Oct 15), Warsh (Oct 16), mega-cap earnings (Oct 21), FOMC (Oct 28). A stop can gap on any of these; that is why no entry is allowed before the CPI print.
