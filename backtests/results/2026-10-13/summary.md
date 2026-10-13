# Backtest summary: 2026-10-13

Research and education only. Produced by `python3 backtests/suite.py 2026-10-13` (the Quant Strategist's suite). This first cycle's quant run was completed by the orchestrator: the Quant Strategist agent could not run (its intended model was out of usage credits, and the fallback hit the session limit).

## Decisions from the rejection engine

| strategy                             | decision   | params            |   oos_sharpe |   bh_oos_sharpe | oos_max_dd   | bh_oos_max_dd   |   dsr |   wf_sharpe | failed                                                             | current   |
|:-------------------------------------|:-----------|:------------------|-------------:|----------------:|:-------------|:----------------|------:|------------:|:-------------------------------------------------------------------|:----------|
| S&P 500 trend filter                 | approved   | {"n": 12}         |         0.87 |            0.74 | -19%         | -51%            |  1    |        0.7  |                                                                    | long      |
| Gold trend filter                    | rejected   | {"n": 12}         |         0.76 |            0.81 | -33%         | -41%            |  1    |        0.55 | benchmark                                                          | flat      |
| WTI time-series momentum (long/flat) | rejected   | {"lookback": 63}  |         0.01 |            0.25 | -69%         | -92%            |  0.86 |        0.16 | preliminary, cost_2x, walk_forward, multiple_testing, benchmark    | long      |
| USD trend vs EUR (long USD/flat)     | rejected   | {"lookback": 189} |         0.09 |            0.16 | -19%         | -20%            |  0.63 |        0.07 | preliminary, walk_forward, multiple_testing, robustness, benchmark | long      |
| USD trend vs JPY (long USD/flat)     | rejected   | {"lookback": 63}  |         0.69 |            0.58 | -12%         | -20%            |  0.77 |        0.28 | multiple_testing, robustness                                       | flat      |
| USD trend vs KRW (long USD/flat)     | rejected   | {"lookback": 126} |        -0.05 |            0.16 | -18%         | -15%            |  0.98 |        0.21 | preliminary, cost_2x, walk_forward, benchmark                      | flat      |

## Research funnel

| stage                       |   count |
|:----------------------------|--------:|
| configurations tested       |      30 |
| strategy families evaluated |       6 |
| passed preliminary          |       3 |
| passed cost 2x              |       3 |
| passed walk forward         |       3 |
| passed multiple testing     |       2 |
| passed robustness           |       2 |
| passed benchmark            |       1 |
| approved for paper trading  |       1 |

![Funnel](funnel.png)

![S&P trend](spx_trend_equity.png)

![Cost stress](spx_trend_cost_stress.png)

## Strategy detail

### S&P 500 trend filter

**S&P 500 trend filter**: APPROVED

Hypothesis: Holding the S&P 500 only while it is above its N-month average cuts drawdowns without giving up the risk-adjusted return.
Chosen on in-sample data only: `{"n": 12}`, lag 2, out-of-sample from 1990-01-01.

| Gate | Result | Values |
|---|---|---|
| causal | pass | signal unchanged when future bars are removed |
| preliminary | pass | IS Sharpe 0.52, OOS Sharpe 0.87, OOS max DD -19.1%, OOS trades 20 |
| cost 2x | pass | OOS Sharpe at 2x costs 0.85; break-even multiple n/a |
| walk forward | pass | stitched test Sharpe 0.70, efficiency 1.39, 7 folds, 0 parameter changes |
| multiple testing | pass | deflated Sharpe probability 1.00 over 7 trials; luck benchmark 0.18 vs best IS 0.52 |
| robustness | pass | neighbour ratio 0.97; sub-period Sharpes 0.39, 0.57, 0.84 |
| benchmark | pass | OOS Sharpe 0.87 vs buy-and-hold 0.74 (buy-and-hold max DD -50.9%) |

Out-of-sample trades: 20, win rate 65%, payoff 8.35, expectancy 16.99% per trade, profit factor 15.52. OOS Sharpe 90% bootstrap interval 0.58 to 1.24.

Current state (history through 2026-09-01): **long**, held for 17 bars.

### Gold trend filter

**Gold trend filter**: REJECTED (failed: benchmark)

Hypothesis: Gold trends: holding it only above its N-month average beats buy-and-hold risk-adjusted.
Chosen on in-sample data only: `{"n": 12}`, lag 2, out-of-sample from 2005-01-01.

| Gate | Result | Values |
|---|---|---|
| causal | pass | signal unchanged when future bars are removed |
| preliminary | pass | IS Sharpe 0.65, OOS Sharpe 0.76, OOS max DD -33.3%, OOS trades 15 |
| cost 2x | pass | OOS Sharpe at 2x costs 0.72; break-even multiple n/a |
| walk forward | pass | stitched test Sharpe 0.55, efficiency 0.79, 10 folds, 0 parameter changes |
| multiple testing | pass | deflated Sharpe probability 1.00 over 7 trials; luck benchmark 0.34 vs best IS 0.65 |
| robustness | pass | neighbour ratio 0.98; sub-period Sharpes 0.85, 0.58, 0.61 |
| benchmark | FAIL | OOS Sharpe 0.76 vs buy-and-hold 0.81 (buy-and-hold max DD -40.6%) |

Out-of-sample trades: 15, win rate 47%, payoff 9.02, expectancy 17.37% per trade, profit factor 7.89. OOS Sharpe 90% bootstrap interval 0.34 to 1.18.

Current state (history through 2026-09-01): **flat**, held for 1 bars.

### WTI time-series momentum (long/flat)

**WTI time-series momentum (long/flat)**: REJECTED (failed: preliminary, cost_2x, walk_forward, multiple_testing, benchmark)

Hypothesis: Oil keeps trending: long WTI when its trailing return is positive, flat otherwise.
Chosen on in-sample data only: `{"lookback": 63}`, lag 1, out-of-sample from 2010-01-01.

| Gate | Result | Values |
|---|---|---|
| causal | pass | signal unchanged when future bars are removed |
| preliminary | FAIL | IS Sharpe 0.29, OOS Sharpe 0.01, OOS max DD -68.5%, OOS trades 115 |
| cost 2x | FAIL | OOS Sharpe at 2x costs -0.04; break-even multiple 1.1 |
| walk forward | FAIL | stitched test Sharpe 0.16, efficiency 0.77, 11 folds, 3 parameter changes |
| multiple testing | FAIL | deflated Sharpe probability 0.86 over 4 trials; luck benchmark 0.36 vs best IS 0.29 |
| robustness | pass | neighbour ratio 0.57; sub-period Sharpes 0.24, 0.29, -0.00 |
| benchmark | FAIL | OOS Sharpe 0.01 vs buy-and-hold 0.25 (buy-and-hold max DD -92.5%) |

Out-of-sample trades: 115, win rate 30%, payoff 2.21, expectancy -0.08% per trade, profit factor 0.97. OOS Sharpe 90% bootstrap interval -0.40 to 0.35.

Current state (history through 2026-10-06): **long**, held for 20 bars.

### USD trend vs EUR (long USD/flat)

**USD trend vs EUR (long USD/flat)**: REJECTED (failed: preliminary, walk_forward, multiple_testing, robustness, benchmark)

Hypothesis: The dollar trends against the EUR: long USD when its trailing return is positive.
Chosen on in-sample data only: `{"lookback": 189}`, lag 1, out-of-sample from 2012-01-01.

| Gate | Result | Values |
|---|---|---|
| causal | pass | signal unchanged when future bars are removed |
| preliminary | FAIL | IS Sharpe 0.23, OOS Sharpe 0.09, OOS max DD -19.4%, OOS trades 72 |
| cost 2x | pass | OOS Sharpe at 2x costs 0.07; break-even multiple n/a |
| walk forward | FAIL | stitched test Sharpe 0.07, efficiency 0.25, 14 folds, 0 parameter changes |
| multiple testing | FAIL | deflated Sharpe probability 0.63 over 4 trials; luck benchmark 0.46 vs best IS 0.23 |
| robustness | FAIL | neighbour ratio -0.16; sub-period Sharpes 0.36, 0.08, 0.10 |
| benchmark | FAIL | OOS Sharpe 0.09 vs buy-and-hold 0.16 (buy-and-hold max DD -19.7%) |

Out-of-sample trades: 72, win rate 32%, payoff 2.57, expectancy 0.12% per trade, profit factor 1.21. OOS Sharpe 90% bootstrap interval -0.38 to 0.52.

Current state (history through 2026-10-02): **long**, held for 17 bars.

### USD trend vs JPY (long USD/flat)

**USD trend vs JPY (long USD/flat)**: REJECTED (failed: multiple_testing, robustness)

Hypothesis: The dollar trends against the JPY: long USD when its trailing return is positive.
Chosen on in-sample data only: `{"lookback": 63}`, lag 1, out-of-sample from 2012-01-01.

| Gate | Result | Values |
|---|---|---|
| causal | pass | signal unchanged when future bars are removed |
| preliminary | pass | IS Sharpe 0.19, OOS Sharpe 0.69, OOS max DD -12.1%, OOS trades 84 |
| cost 2x | pass | OOS Sharpe at 2x costs 0.67; break-even multiple n/a |
| walk forward | pass | stitched test Sharpe 0.28, efficiency 0.86, 7 folds, 0 parameter changes |
| multiple testing | FAIL | deflated Sharpe probability 0.77 over 4 trials; luck benchmark 0.26 vs best IS 0.19 |
| robustness | FAIL | neighbour ratio 0.10; sub-period Sharpes 0.46, 0.11, 0.45 |
| benchmark | pass | OOS Sharpe 0.69 vs buy-and-hold 0.58 (buy-and-hold max DD -20.3%) |

Out-of-sample trades: 84, win rate 45%, payoff 3.91, expectancy 0.87% per trade, profit factor 3.23. OOS Sharpe 90% bootstrap interval 0.23 to 1.16.

Current state (history through 2026-10-02): **flat**, held for 22 bars.

### USD trend vs KRW (long USD/flat)

**USD trend vs KRW (long USD/flat)**: REJECTED (failed: preliminary, cost_2x, walk_forward, benchmark)

Hypothesis: The dollar trends against the KRW: long USD when its trailing return is positive.
Chosen on in-sample data only: `{"lookback": 126}`, lag 1, out-of-sample from 2012-01-01.

| Gate | Result | Values |
|---|---|---|
| causal | pass | signal unchanged when future bars are removed |
| preliminary | FAIL | IS Sharpe 0.41, OOS Sharpe -0.05, OOS max DD -18.2%, OOS trades 85 |
| cost 2x | FAIL | OOS Sharpe at 2x costs -0.07; break-even multiple n/a |
| walk forward | FAIL | stitched test Sharpe 0.21, efficiency 0.34, 8 folds, 1 parameter changes |
| multiple testing | pass | deflated Sharpe probability 0.98 over 4 trials; luck benchmark 0.30 vs best IS 0.41 |
| robustness | pass | neighbour ratio 0.87; sub-period Sharpes 1.93, 0.38, -0.03 |
| benchmark | FAIL | OOS Sharpe -0.05 vs buy-and-hold 0.16 (buy-and-hold max DD -15.3%) |

Out-of-sample trades: 85, win rate 33%, payoff 1.79, expectancy -0.08% per trade, profit factor 0.88. OOS Sharpe 90% bootstrap interval -0.46 to 0.32.

Current state (history through 2026-10-02): **flat**, held for 46 bars.

## Event studies (regime evidence, not tradable rules)

### After WTI's 12-month gain exceeded 50% (spot, 1987-2026)

Distinct episodes (gap > 63 days): 16. Latest WTI 12-month change: +54% (spot, 2026-10-06).

|   horizon | set   |    n |   mean |   median |   pct_positive |    p10 |   p90 |
|----------:|:------|-----:|-------:|---------:|---------------:|-------:|------:|
|        21 | event | 1358 |  0.004 |    0.012 |          0.536 | -0.138 | 0.144 |
|        21 | all   | 9495 |  0.01  |    0.008 |          0.533 | -0.118 | 0.136 |
|        63 | event | 1358 |  0.006 |    0.014 |          0.533 | -0.229 | 0.23  |
|        63 | all   | 9453 |  0.033 |    0.019 |          0.553 | -0.182 | 0.249 |
|       126 | event | 1325 | -0.008 |   -0.006 |          0.489 | -0.378 | 0.345 |
|       126 | all   | 9390 |  0.061 |    0.027 |          0.544 | -0.22  | 0.391 |

### Brent minus WTI spot spread above $15

Latest spread $29.20 (2026-10-06); spread above $15 on 393 days in 8 episodes. Futures show a much smaller gap (Brent $106.04 vs WTI $94.17): the extreme is in physical (dated) Brent.

|   horizon_days |   n |   mean_change |   median_change |   pct_narrowed |
|---------------:|----:|--------------:|----------------:|---------------:|
|             21 | 374 |         -2.26 |           -1.76 |           0.6  |
|             63 | 374 |         -5.25 |           -5.36 |           0.66 |

### S&P 500 forward price returns by 10-year yield regime (monthly, 1953-2026)

Today: 10Y 5.24% (2026-10-09 close); the monthly series ends 2026-08-01 at 4.68%. Episodes overlap heavily with 1979-1985, so treat these as one regime, not many independent draws.

| condition                      |   horizon_months |   n |   episodes |   mean |   median |   pct_positive |    p10 |
|:-------------------------------|-----------------:|----:|-----------:|-------:|---------:|---------------:|-------:|
| 10Y >= 5% and up >= 1pp in 12m |                6 |  87 |         10 |  0.029 |    0.038 |          0.667 | -0.095 |
| 10Y >= 5% and up >= 1pp in 12m |               12 |  87 |         10 |  0.08  |    0.106 |          0.69  | -0.153 |
| 10Y >= 5%                      |                6 | 419 |          2 |  0.04  |    0.04  |          0.656 | -0.093 |
| 10Y >= 5%                      |               12 | 419 |          2 |  0.083 |    0.096 |          0.697 | -0.143 |
| all months                     |                6 | 874 |          1 |  0.045 |    0.051 |          0.703 | -0.087 |
| all months                     |               12 | 868 |          1 |  0.093 |    0.106 |          0.743 | -0.122 |

### What VIX did after closing below 16 (1990-2026)

Today VIX 15.38. Low VIX tends to rise, but slowly; the 90th percentile shows the occasional spike that makes cheap hedges worth holding.

|   horizon_days |   n_low |   mean_change_low |   pct_up_low |   p90_low |   mean_change_all |
|---------------:|--------:|------------------:|-------------:|----------:|------------------:|
|             21 |    3599 |              1.13 |         0.59 |      4.18 |             -0.02 |
|             63 |    3579 |              2.01 |         0.61 |      6.73 |             -0.04 |

## Limitations

- S&P 500, gold and 10-year series are monthly averages (lag 2 used); S&P returns exclude dividends, which flatters timing rules relative to a total-return benchmark held all the time but is partly offset by zero interest on cash.
- Energy series are EIA spot prices, not futures: no roll yield, contango or backwardation is captured; costs use a spot proxy preset.
- FX returns exclude interest-rate carry, which is large for USD/JPY and USD/KRW.
- No daily single-stock, S&P 500 or crypto history is available in this environment, so no idea on an individual stock is backtested.
- Cost presets are assumptions; see the cost-stress tables for sensitivity.

