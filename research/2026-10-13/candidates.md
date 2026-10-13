# Candidate ideas: 2026-10-13

Merged from 6 proposals in `research/2026-10-13/candidates/`; 5 passed the pre-screen and 1 were dropped. Research and education only.

| # | Asset | Class | Direction | Horizon | Confidence | Proposed by | Signal / backtest |
|---|---|---|---|---|---|---|---|
| 1 | VRT | equity | long | watch until Oct 21 results | low | fundamentals-analyst |  |
| 2 | SPY | equity_etf | long | 6-12 months | medium | quant-strategist | S&P 500 above its 12-month average (monthly, lag 2) ([backtest](../../backtests/results/2026-10-13/summary.md#sp-500-trend-filter)) |
| 3 | SPY put spread (hedge) | option | neutral | 60-90 days | low | quant-strategist | VIX below 16 (event study, not a gated rule) ([backtest](../../backtests/results/2026-10-13/summary.md#what-vix-did-after-closing-below-16-1990-2026)) |
| 4 | XLE | equity_etf | long | 2-8 weeks | low | market-scanner | Discretionary trend filter: price above rising 50- and 200-day MAs and within 1% of the 52-week high; entry on pullback toward the 50-day MA. Not backtested by the scanner (no ETF price history in data/history). |
| 5 | IEF | rates | long | 2-8 weeks | low | market-scanner | Discretionary mean reversion after a 24-year yield high with oversold momentum (1-month RSI 26.4); conditional on the CPI print. Not backtested by the scanner. |

## Theses

**1. VRT (long)**: Vertiv (data-center power and cooling) fell 2.4% today and trades 35% below its consensus target median of $357.50 ahead of Q3 results on Oct 21. Fundamentals could not be refreshed this cycle, so this is a watch item, not a trade.
- VRT price, 1-day change, target median: $233.68, -2.37%, $357.50  (Bigdata.com portfolio tearsheet, 2026-10-13T16:01Z)
- Q2 FY2026 EPS vs estimate: 1.52 vs 1.42 (+7.0%)  (Bigdata.com portfolio tearsheet, 2026-10-13T16:01Z)

**2. SPY (long)**: The S&P 500 trend filter (hold while the index is above its 12-month average) is the only rule of six that cleared every gate of the rejection engine, and it is long today.
- Trend filter OOS 1990-2026 Sharpe vs buy-and-hold: 0.87 vs 0.74  (backtests/results/2026-10-13/summary.md, 2026-10-13)
- Trend filter OOS max drawdown vs buy-and-hold: -19% vs -51%  (backtests/results/2026-10-13/summary.md, 2026-10-13)
- S&P 500 vs 50-day and 200-day averages: 7,788.58 vs 7,703.27 / 7,255.12  (Bigdata.com US country tearsheet (FMP), 2026-10-13T15:51Z)

**3. SPY put spread (hedge) (neutral)**: Defined-risk hedge: a long put spread on SPY (long ~5% out of the money, short ~12% out of the money, 60-90 days) while VIX is below 16. After VIX closes below 16 it rose on average 2.0 points over the next 63 days (61% of cases), so protection is historically cheap now relative to later.
- VIX after closes below 16: mean 63-day change, share up, 90th percentile: +2.01 pts, 61%, +6.73 pts  (backtests/results/2026-10-13/event_vix_below_16.csv, 1990-2026)
- VIX: 15.45  (Bigdata.com market tearsheet (FMP), 2026-10-13T16:00Z)

**4. XLE (long)**: Energy equities are the most liquid way to hold the ongoing Middle East supply shock and the extreme distillate/refining tightness (heating oil +129.9% YTD vs WTI +63.2%). XLE is in a confirmed uptrend, 0.3% below its 52-week high and above rising 50- and 200-day averages, and it diversifies the desk's tech-heavy coverage. Risk-first: add on pullbacks toward the 50-day average rather than chasing an RSI near 69; the idea is invalidated by a daily close below the 50-day average (62.80) or a verified Hormuz reopening deal.
- XLE return YTD / 3M / 1D: 49.53 / 17.39 / 1.28 % (Bigdata.com market tearsheet (FMP), 2026-10-13T16:00Z)
- XLE last vs 52-week high, 50-day MA, 200-day MA: 66.81 vs 67.01 / 62.80 / 57.16 USD (Bigdata.com ETF tearsheet (FMP), 2026-10-13T16:04Z)
- XLE RSI(14) and 20-day realized volatility: 68.69 / 22.77 index / % (Bigdata.com ETF tearsheet (FMP), 2026-10-13T16:04Z)
- XLE average daily volume (liquidity check vs desk minimum of $20M ADV): 30956611 shares (Bigdata.com ETF tearsheet (FMP), 2026-10-13T16:04Z)
- Heating oil futures YTD vs WTI futures YTD (refining/distillate tightness): 129.86 vs 63.17 % (Bigdata.com market tearsheet (FMP), 2026-10-13T16:00Z)
- Refiners in XLE top 10: MPC 5.11%, VLO 5.01%, PSX 4.79%: 14.91 % of fund (Bigdata.com ETF tearsheet (FMP), 2026-10-13T16:04Z)
- US average diesel price, +72% y/y (AAA): 6.28 USD/gal (CNBC via Bigdata.com, 2026-10-13T15:48Z)
- Iran has launched more than a dozen strikes on shipping near Hormuz since end-September; US blockade of Iranian ports continues: 12+ strikes (Benzinga via Bigdata.com, 2026-10-13T05:42Z)
- Iran calls US response to its 7 conditions for reopening Hormuz 'inadequate': 7 conditions (MT Newswires via Bigdata.com, 2026-10-12T09:23Z)
- Global crude freight rate (Goldman estimate), vs $4/bbl a year ago; Dated Brent at a $40/bbl premium to WTI: 30 USD/bbl (Dow Jones/Morningstar via Bigdata.com, 2026-10-13T08:26Z)
- COUNTER-EVIDENCE: Saudi crude output rose ~2 mb/d in September as Hormuz shipments resumed; OPEC cut 2026 demand growth to 200k b/d: 8.372 mb/d (MT Newswires (OPEC MOMR) via Bigdata.com, 2026-10-13T14:18Z)
- COUNTER-EVIDENCE: WTI futures 1-month change (crude has faded while XLE held up): -5.95 % (Bigdata.com market tearsheet (FMP), 2026-10-13T16:00Z)
- COUNTER-EVIDENCE: a Q2 ceasefire framework briefly took Brent toward $70/bbl (event-driven reversal risk): 70 USD/bbl (Anchor Capital 4Q26 strategy (PubT) via Bigdata.com, 2026-10-13T12:07Z)

**5. IEF (long)**: Conditional mean-reversion long in 7-10 year Treasuries through IEF (1x, unlevered). The 10-year yield hit a 24-year high of 5.365% last week while September payrolls (+29K vs 90K) and August core PCE (3.0% vs 3.3%) came in soft, and markets expect the Fed to hold on Oct 28. Act only after the Oct 14 CPI, and only if IEF holds above its 52-week low (88.64). A hot CPI that takes the 10-year above 5.365% invalidates the idea.
- US 10-year yield, close: 5.24 % (Bigdata.com country tearsheet (US), 2026-10-09)
- US 10-year yield intraday, down 5bp on lower oil and the AI-stock pullback: 5.193 % (Tradeweb via Dow Jones/Morningstar on Bigdata.com, 2026-10-13T12:00Z)
- US 10-year 24-year high reached last week: 5.365 % (CNBC via Bigdata.com, 2026-10-10T10:00Z)
- IEF last vs 52-week low, 50-day MA, 200-day MA: 89.52 vs 88.64 / 91.56 / 94.26 USD (Bigdata.com ETF tearsheet (FMP), 2026-10-13T16:04Z)
- IEF RSI(14) now / 1 month ago; 20-day realized volatility: 36.71 / 26.42; 6.11 index; % (Bigdata.com ETF tearsheet (FMP), 2026-10-13T16:04Z)
- Nonfarm payrolls (Sep) vs consensus: 29 vs 90 thousand (Bigdata.com country tearsheet (FXStreet), 2026-10-02T12:30Z)
- Average hourly earnings y/y (Sep) vs consensus: 3.0 vs 3.2 % (Bigdata.com country tearsheet (FXStreet), 2026-10-02T12:30Z)
- Core PCE y/y (Aug) vs consensus: 3.0 vs 3.3 % (Bigdata.com country tearsheet (FXStreet), 2026-09-30T12:30Z)
- Markets expect the Fed to hold at 3.75-4.00% at the October meeting, with hikes still anticipated in coming months: 4.00 % upper bound (Dow Jones/Morningstar via Bigdata.com, 2026-10-13T12:00Z)
- COUNTER-EVIDENCE: Sep CPI consensus headline m/m and y/y: 0.6 / 3.6 % (Bigdata.com events calendar (economic), 2026-10-13T16:00Z)
- COUNTER-EVIDENCE: ISM manufacturing prices paid (Sep) vs consensus: 77.9 vs 72.3 index (Bigdata.com country tearsheet (FXStreet), 2026-10-01T14:00Z)
- COUNTER-EVIDENCE: University of Michigan 1-year inflation expectations (Oct prelim): 4.7 % (Bigdata.com country tearsheet (FXStreet), 2026-10-09T14:00Z)
- COUNTER-EVIDENCE: markets price roughly 75bp more tightening this cycle across the US, UK and Europe (Goldman Sachs CEO, Q3 call): 75 bp (Benzinga transcript via Bigdata.com, 2026-10-13T14:52Z)

## Dropped at pre-screen

| Asset | Direction | Reason |
|---|---|---|
| INTU | long | failed the ethics check: FTC finding of deceptive advertising on 2024-01-22 is inside the desk's 3-year ethics gate (until 2027-01-22). The long-term memo leaves the decision to the investor; the trading desk does not propose it. |
