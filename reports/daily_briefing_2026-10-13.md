# Daily briefing: Tuesday, 13 October 2026 (test run)

**Research and education only. Not investment advice; no orders are placed.** Market data as of 2026-10-13 15:49-16:04 UTC (Bigdata.com, FMP and FXStreet data); yields as of the 2026-10-09 close; historical backtests through Sep-Oct 2026. This is the desk's first cycle, run off schedule (the regular briefing time is 08:00 UTC).

## Executive summary
- **Regime: inflationary late cycle with a rate shock and calm volatility.**
  - The 10-year is at 5.24%, after a 24-year high of 5.365% last week.
  - The Fed hiked to 4.00% in September.
  - Oil is +63% (WTI) and +73% (Brent) YTD on Hormuz disruption.
  - VIX is only 15.5, while the S&P 500 sits 0.7% below its 52-week high.
- **Biggest move: KOSPI fell 5.5% today, 12.7% over a month.** The cause could not be confirmed this cycle.
- **Top idea: stay with the US equity trend, sized small, and only after tomorrow's CPI.** The S&P 500 12-month trend filter was the only one of six systematic rules to pass every validation gate. Out of sample (1990-2026) it had a Sharpe of 0.87 against 0.74 for buy-and-hold, and a max drawdown of -19% against -51%.
- **Key risk: a hot CPI on Oct 14** (consensus 3.6% y/y, 0.6% m/m). Stocks and Treasuries could fall together, which is the book's worst stress case (-1.37% of equity).
- **What we are not doing:** chasing oil. After past spikes like this one, WTI's next six months averaged -0.8%, against +6.1% normally, and the oil momentum rule failed validation.

## Market overview
| Asset | Last | 1D | 1M | YTD |
|---|---|---|---|---|
| S&P 500 | 7,793 | -0.18% | +1.8% | +13.9% |
| Nasdaq 100 | 30,442 | -0.73% | +3.7% | +20.6% |
| Russell 2000 | 2,775 | -0.71% | -4.4% | +11.8% |
| Tech (XLK) / Energy (XLE) | 195.14 / 66.86 | -0.62% / +1.28% | +4.0% / +2.6% | +35.5% / +49.5% |
| KOSPI / TAIEX / Nikkei | 6,035 / 48,341 / 67,778 | -5.46% / -1.95% / -1.82% | -12.7% / +4.7% / +5.9% | +43.2% / +66.9% / +34.6% |
| US 2-year / 10-year / 30-year | 4.80% / 5.24% / 5.60% | | 10-year +29 bp | |
| 20Y+ Treasuries (TLT) | 78.34 | +0.37% | -3.1% | -10.1% |
| WTI / Brent futures | $94.10 / $105.87 | +0.4% / -0.7% | -6.0% / +1.2% | +63.2% / +73.2% |
| Gold | $4,182 | -0.2% | -5.1% | -4.7% |
| EUR/USD; USD/JPY | 1.12; 158.35 | +0.3%; -0.1% | -3.4%; +3.2% | -4.8%; +1.0% |
| Bitcoin / Ether | $83,413 / $2,502 | +2.0% / +2.4% | +8.6% / +1.1% | -6.0% / -16.6% |
| VIX | 15.45 | +1.6% | -2.5% | +3.3% |

![YTD moves](charts/2026-10-13/cross_asset_ytd.png)
![1M moves](charts/2026-10-13/cross_asset_1m.png)

The curve has a positive slope: 2s10s is +44 bp and 3M-10Y is +99 bp. The 10-year is near the top of its 52-week range (4.55-5.31%).

![US curve](charts/2026-10-13/us_curve.png)

## Key news and events
- **Hormuz:** Iran has made more than a dozen strikes on shipping near Hormuz since late September, and the US blockade of Iranian ports continues ([Benzinga via Bigdata.com](https://app.bigdata.com/documents/F2871A99CC3217AD69640C527A64CE99)). Against that, Saudi output rose about 2 mb/d in September as shipments resumed, and OPEC cut its 2026 demand-growth forecast to 200k b/d ([MT Newswires via Bigdata.com](https://app.bigdata.com/documents/EB118066E3ACC523B763A617F299ED8F)). Physical Brent ($125.44 spot on Oct 6, EIA) trades $20 above futures. When that spread was above $15 in the past, it narrowed within three months 66% of the time (median -$5.36).
- **Rates:** the Goldman Sachs CEO said on its Q3 call that markets price about 75 bp more tightening across the US, UK and Europe ([Benzinga transcript via Bigdata.com](https://app.bigdata.com/documents/262A287207FE1C33A0C564D0349C9D11)).
- **Macro:**
  - September payrolls were +29K (consensus 90K); unemployment is 4.2%.
  - August core PCE was 3.0% (consensus 3.3%).
  - ISM prices paid were 77.9.
  - Michigan sentiment is 46.3, with 1-year inflation expectations at 4.7%.
- **Korea:** KOSPI fell 5.46%. `DATA MISSING: cause`. Earlier 2026 sell-offs came from foreign selling of chip stocks and the Middle East conflict ([Peninsula Qatar](https://www.thepeninsulaqatar.com/article/23/06/2026/seoul-stocks-suffer-sharp-losses-as-kospi-plunges-10)).
- **Earnings:** the US banks started Q3 today; ASML reports Oct 14 and TSMC Oct 15.

![Oil spot](charts/2026-10-13/oil_spot.png)

## Trading ideas
Full plans are in [`research/2026-10-13/trade_plans.md`](../research/2026-10-13/trade_plans.md). Sizes are on a hypothetical $100,000 account, for analysis only.

### 1. SPY: long (trend filter). Confidence: medium
- **Rationale:** the S&P 500 is above its 12-month average, and the rule passed every gate:
  - out-of-sample Sharpe 0.87 against 0.74 for buy-and-hold;
  - still holds at 2x costs;
  - walk-forward Sharpe 0.70;
  - deflated Sharpe probability 1.00 over 7 trials.

  The index is above its 50-day (7,703) and 200-day (7,255) averages.
- **Catalysts:** CPI (Oct 14), Warsh (Oct 16), mega-cap earnings (Oct 21), FOMC (Oct 28).
- **Entry:** 767.70-780.00, only after the CPI print. **Stop:** 722.00 (200-day). **Systematic exit:** monthly trend rule turns flat (about 710).
- **Targets:** T1 887 (2.0R) and T2 920; horizon up to 12 months.
- **Size:** 12.9 units (10% notional cap binds), risking 0.70%. Expected value is about +0.45R (judgment probabilities).

![Trend filter](charts/2026-10-13/spx_trend_equity.png)

### 2. IEF: long, conditional. Confidence: low
- **Rationale:** the 10-year is at a 24-year high while labor and core inflation data soften. The 1-month RSI is 26.4.
- **Entry:** 89.00-89.30, only after CPI and only while the 10-year stays below 5.365%. **Stop:** 88.40.
- **Targets:** T1 91.56 (3.2R) and T2 94.26; time stop Dec 11.
- **Size:** 112 units (10% notional), risking 0.08%. Expected value is about +0.71R.

### 3. SPY put spread: hedge, defined risk. Confidence: low (watch until priced)
- **Structure:** long about 5% out of the money, short about 12% out of the money, 60-90 days, premium capped at 0.5% of equity.
- **Rationale:** after VIX closed below 16, it rose on average 2.0 points over 63 days (61% of the time), so protection is cheap now relative to later.
- **Status:** `DATA MISSING: option chain`; there are no strikes, premium or reward/risk until a live quote is available.

### 4. XLE: watch only (rejected as a trade today). Confidence: low
- **Bull case:** a real supply shock, with a strong trend and distillate tightness.
- **Why not now:**
  - forward returns after oil spikes are flat;
  - the WTI momentum rule failed validation (out-of-sample Sharpe 0.01);
  - RSI is 68.7, and a 2R target would need +28%.
- **Re-check:** on a pullback to 62.80-63.50.

### 5. VRT: watch only. Confidence: low
Down 2.4% today and 35% below the target median of $357.50. Q3 results come on Oct 21. Fundamentals could not be verified this cycle.

### Considered and rejected
| Idea | Reason |
|---|---|
| INTU (price $307.58 is below the memo's $310 tranche) | The desk's ethics gate excludes it: the FTC found deceptive advertising on 2024-01-22. The long-term memo decision is yours. |
| WTI momentum | Out-of-sample Sharpe 0.01 against 0.25 for buy-and-hold; failed 5 of 7 gates |
| USD trend vs EUR / KRW | Failed the preliminary, walk-forward and benchmark gates |
| USD trend vs JPY | Out-of-sample Sharpe 0.69 against 0.58, but failed the multiple-testing (deflated Sharpe 0.77) and robustness gates |
| Gold trend | Out-of-sample Sharpe 0.76 against 0.81 for buy-and-hold: lower drawdown, but it doesn't beat simply holding |

## Risk analysis
- **Book if both entries fill:** 2 positions plus the hedge. Heat 1.28% of equity, against a 6% limit; 10 slots allowed.
- **Concentration:** SPY and IEF normally offset each other, but they lose together in an inflation shock.
- **Stress tests (hedge excluded):**

  | Scenario | P&L, % of equity |
  |---|---|
  | Equities -10% | -0.90% |
  | 10-year +50 bp | -0.67% |
  | Stagflation | -1.37% |
  | Oil -20% | +0.15% |

- **How the book could be wrong:**
  - A hot CPI and a hawkish Warsh push yields above 5.365% while equities break their trend.
  - A Hormuz escalation.
  - The Korea sell-off spreading to US semiconductors.
- **Regime evidence:** when the 10-year was at or above 5% and rising, S&P 500 12-month forward returns averaged +8.0% (69% positive), against +9.3% normally. That history is essentially one episode (1979-85).

## Backtest evidence
Six strategy families (30 configurations) went through the new rejection engine. Every configuration is logged in `backtests/ledger.jsonl`, failures included.

![Funnel](charts/2026-10-13/funnel.png)

| Gate | Families left |
|---|---|
| Evaluated | 6 |
| Preliminary (out-of-sample Sharpe at least 0.3, drawdown, trades) | 3 |
| 2x costs | 3 |
| Walk-forward | 3 |
| Deflated Sharpe | 2 |
| Robustness | 2 |
| Beats buy-and-hold | **1** |

Only the S&P 500 trend filter survived. Its edge is lower drawdown, not higher return: out-of-sample CAGR is below buy-and-hold on a price-only basis.

![Cost stress](charts/2026-10-13/spx_trend_cost_stress.png)

Details: [`backtests/results/2026-10-13/summary.md`](../backtests/results/2026-10-13/summary.md).

## Watchlist updates
| Asset | Change | Trigger |
|---|---|---|
| SPY, IEF | Added (pending entry) | Entry zones above; the paper book tracks both |
| XLE | Added (watch) | 62.80-63.50 |
| VRT | Added (watch) | Oct 21 results |
| KOSPI / EWY | Added (watch) | Cause of the sell-off |
| NVDA / ADSK / INTU | Unchanged memo levels | $162 / $166 / ethics decision |

## Calendar
| When (UTC) | Event |
|---|---|
| Oct 14 05:00 | ASML Q3 |
| Oct 14 12:30 | **US CPI (Sep)**: 0.6% m/m, 3.6% y/y; core 0.2% / 2.5% |
| Oct 14 18:00 | Fed Beige Book |
| Oct 15 06:00 | TSMC Q3 |
| Oct 15 12:30 | US PPI, retail sales, Empire, Philly Fed |
| Oct 16 03:30 | **Fed Chair Warsh** |
| Oct 16 13:15 | US industrial production |
| Oct 19 02:00 | China Q3 GDP and September activity data |
| Oct 20 20:45 | Netflix Q3 |
| Oct 21 | VRT, META, IBM, TSLA Q3 |
| Oct 28 18:00 | FOMC |

## Data gaps and limitations
- **Agents:** the five agents and the backtest suite ran on the same model; the Quant Strategist's intended model was out of credits. They then hit the account session limit (resets 19:50 UTC). The orchestrator completed the risk, planning and report steps from the saved data, following each agent's brief.
- **Bigdata.com:** credits ran out mid-cycle. There are no company deep dives, filings, ETF volatility for SPY, or news after about 16:00 UTC.
- **Blocked data sources:** Yahoo Finance, FRED, CoinGecko, SEC EDGAR, Stooq and CBOE are blocked by the environment's network policy. As a result:
  - there is no daily single-stock, ETF, S&P 500 or crypto history;
  - no stock idea is backtested;
  - SPY volatility uses VIX as a proxy.
- **No options data:** the hedge can't be priced.
- **Backtest data:** the S&P 500, gold and 10-year series are monthly averages (handled with an extra month of lag); returns are price-only; energy prices are spot, not futures; FX excludes carry.
- **Judgment:** scenario probabilities and stress shock mappings are judgment calls.

## Sources
Bigdata.com market, country, ETF and portfolio tearsheets and the events calendar (https://bigdata.com), plus Bigdata.com-indexed news linked above. Historical data from datahub.io core datasets (Shiller, CBOE, EIA, Federal Reserve H.10, BLS); see `data/history/manifest.json`. Web: [Peninsula Qatar](https://www.thepeninsulaqatar.com/article/23/06/2026/seoul-stocks-suffer-sharp-losses-as-kospi-plunges-10), [HL](https://www.hl.co.uk/news/south-korean-retail-investors-panic-as-world-beating-stock-gains-vanish), [Al Jazeera](https://aljazeera.com/economy/2026/3/16/oil-prices-keep-rising-as-trump-seeks-coalition-to-reopen-strait-of-hormuz), [Nasdaq/RTTNews](https://www.nasdaq.com/articles/oil-prices-hover-near-three-week-high-hormuz-risks-mount).
