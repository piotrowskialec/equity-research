# Candidate screen, 2026-11-25

Research only. Not investment advice. Fundamentals: MetricDuck (SEC filings, latest TTM to 2026-09-30 unless stated). Prices: MetricDuck closes 2026-11-23 and Massive daily bars to 2026-11-24.

## Bottom line (bad news first)
- **No name is a BUY yet.** A screen finds names worth valuing; only the engine (`python3 -m engine`) can rate one, and none of these has a model file yet.
- **Most "cheap" names were cheap for a reason.** Headline FCF yields collapsed once stock pay was subtracted: PINS 13% → 2%, HUBS 8.5% → 3.8%. Most low P/E financials were earning at a cyclical peak: ALL 37% ROE vs a 6-year average of 14%. Most high-cash biotechs have no dated catalyst inside 3–12 months.
- **Nine names go forward to full 3-year valuation:** three per sector, listed below.

## Shortlist: value these next (valuation-3y skill)

| Sector | Ticker | Why it made the list | Main risk | Next dated event |
|---|---|---|---|---|
| Growth | **EVER** (EverQuote) | FCF after stock pay $92M = **12.5% of EV** ($740M), revenue +24%, no debt, $229M cash | Insurance-ad spend is cyclical (carriers cut ad budgets in bad loss years) | Q4 results, ~late Feb 2027 (estimate) |
| Growth | **QNST** (QuinStreet) | FCF after stock pay $93M = 9.6% of EV, revenue +29% | Thin 3.8% operating margin; same insurance-ad cycle as EVER (overlap) | FQ2 results, ~early Feb 2027 (estimate) |
| Growth | **HALO** (Halozyme) | FCF after stock pay $818M = 6.3% of EV, revenue +45%, royalty model | Patent expiries on its drug-delivery technology later this decade; $3.25bn debt | Q4 results, ~Feb 2027 (estimate) |
| Financial | **ACGL** (Arch Capital) | ROE 18.3% now vs 18.1% 6-year average (not a peak); 11.8% normalized earnings yield | Reinsurance: a big catastrophe year (2022 ROE 11%) | Q4 results, ~Feb 2027 (estimate) |
| Financial | **AX** (Axos Financial) | ROE 15.8–21.4% every year for 6 years; 11.7% normalized earnings yield | Commercial real estate lending; regulator and litigation record not yet checked | FQ2 results, ~late Jan 2027 (estimate) |
| Financial | **ZION** (Zions) | P/B 1.18, ROE 12.8–14.7% 2021–25; 10.8% normalized earnings yield | Regional bank: deposits and commercial real estate | Q4 results, ~late Jan 2027 (estimate) |
| Biotech | **JANX** (Janux) | **Trades below cash:** $645M market value vs $946M cash (EV −$301M); runway ~17 years at current burn | Fell 27.6% on 2026-11-09 after JANX011 data; the market may expect cash to be spent badly | JANX007 prostate cancer data, **1H 2027** (company guidance) |
| Biotech | **WVE** (Wave Life Sciences) | $529M value vs $431M cash; obesity drug WVE-007 | Runway ~8 quarters: only just covers a 2027 readout + 12 months. Phase 1 data already cut the stock in half | WVE-007 six-month Phase 2a data, **2027** (half not given) |
| Biotech → growth | **KURA** (Kura Oncology) | $675M value vs $492M cash; ziftomenib **approved** 2025-11-13, so value it as a commercial company | Launch is small so far ($9.1M Q2-26 sales); front-line Phase 3 timing not found | Combination data (KOMET-007/008), guided 2H 2026: check whether already out |

All nine pass the size floor (≥ $500M) and the trading floor (≥ $5M a day over 20 days; small names measured in `liquidity_20d.csv`, JANX $14.9M over 18 days in `janx_daily_massive.csv`; the rest are $1.5bn+ companies). None is in a banned category. Ethics checks are part of each full report.

## How the screens were run
All screens use MetricDuck `screen_companies`; rerun with the same filters to reproduce.

**1. Growth** (55 matches): revenue growth ≥ 15% TTM and ≥ 15% 3-year average, FCF yield ≥ 5%, market value ≥ $500M; sectors TECH, HEALTH, CONS_STAPLES, CONS_DISC, IND, ENERGY, UTIL, MAT, COMM (financials and real estate excluded: FCF means little for them). Then:
- **Banned:** EZPW (pawn lending), SEZL (buy-now-pay-later consumer lending).
- **Excluded as cyclical, not growth:** oil, gas, coal, gold and memory producers (REPX, PR, SUN, ET, USAC, NESR, ARIS, CNR, NEM, CDE, MU). Their growth is commodity prices at a peak.
- **Excluded, cash flow not repeatable:** NRIX (collaboration upfront), BCRX and ZVRA (cash flow positive despite losses), CRMD (revenue boosted by a temporary Medicare add-on payment).
- **Excluded, customer money in cash flow** (lesson from RELY): PAYS, FLYW, MELI. **Construction advances:** TPC, AGX.
- **Ranked on FCF after stock pay ÷ EV** for the remaining 23 (`growth_raw.csv`; stock pay from `get_metric_history stock_comp`, debt and cash from `screen_companies`). Mostly acquisition-driven growth: OMC, ALSN, DNOW, GVA, LYTS, JBTM. NBIX, DUOL, FRSH: debt and cash missing from the screen, ranked on market value only (NBIX 5.0%, the best of the three).

**2. Financials** (30 matches): ROE ≥ 15%, P/E 0–10, P/B ≤ 2.5, market value ≥ $500M, sector FIN (`financials_raw.csv`). Then:
- **Excluded:** TIPT (one-off sale gain), LNC, FG, CRBG (life insurers: earnings move with derivative and reserve marks), WTM (holding company), EEFT (payments: growth model), Florida homeowners HRTG, UVE (single-event, like HCI and SLDE already covered), MCY (California wildfire).
- **6-year ROE history** for the ten cheapest (`financials_roe_history.csv`, filing-linked): CARE (ROE 27% now, 5% average) and TMP (19% now, 11% average) are one-offs; ALL, HIG and AXS earn well above their averages. Ranked on **average ROE ÷ P/B at the latest close** (an earnings yield on normal profits).
- **Note:** P/B here is on total book, not tangible book. The full reports must use tangible book (the financial model's input).

**3. Biotech** (50 matches): sector HEALTH, tag `pharmaceutical_discovery`, market value ≥ $500M, cash ≥ $200M, FCF < 0 (`biotech_raw.csv` has the 25 cheapest by market value ÷ cash). Then a web search for the next dated readout of the five cheapest with enough runway:
- **JANX:** JANX007 data 1H 2027 ([Zacks / 247wallst summaries](https://247wallst.com/cards/janux-therapeutics-q3-2026-earnings-janx-01m6pwn5887h8mfy3dc5cgmgcj)). JANX011 data came out 2026-11-09; the coverage found didn't describe the result, but the stock fell 27.6% that day (Massive).
- **WVE:** six-month Phase 2a WVE-007 data in 2027 ([Wave at ObesityWeek 2026](https://finviz.com/news/422570/wave-life-sciences-highlights-wve-007-inhbe-sirna-progress-at-obesityweek-2026)).
- **KURA:** ziftomenib approved ([FDA](https://www.fda.gov/drugs/resources-information-approved-drugs/fda-approves-ziftomenib-relapsed-or-refractory-acute-myeloid-leukemia-npm1-mutation)).
- **NKTR: dropped.** First Phase 3 data mid-2028, outside the 3–12 month window ([Zacks](https://www.zacks.com/stock/news/2958183/nktr-up-on-start-of-phase-iii-program-on-rezpeg-for-atopic-dermatitis)).
- **GLUE: dropped for now.** Dates too vague (2H 2026, 2H 2027).
- **ALMS: dropped.** Runway ~5 quarters fails the runway rule.

## Estimates, proxies and limits
- **Event dates** for earnings are estimates from last year's timing; none is confirmed.
- **Runway** = cash ÷ TTM cash burn. Burn can rise into Phase 3.
- **EV** = market value at the 2026-11-23 close + debt − cash and short-term investments at 2026-09-30. Leases and preferred stock are not included.
- **FCF after stock pay** uses MetricDuck's TTM FCF (capex = property and equipment only) and TTM stock pay. Each full report must rebuild it from the company's own reconciliation (RELY lesson).
- **Not checked yet:** the options-implied move for each next event, and the real worst 2-year drawdown (needed by the engine before any rating).

## Files
| File | What it holds |
|---|---|
| `growth_raw.csv` | Growth names: price, market value, FCF, stock pay, debt, cash, growth |
| `financials_raw.csv` | Financial screen output with first-pass reason for each name |
| `financials_roe_history.csv` | 6-year ROE, P/B at close, normalized earnings yield |
| `biotech_raw.csv` | Biotech cash, market value, burn |
| `liquidity_20d.csv`, `janx_daily_massive.csv` | Trading-floor checks |
