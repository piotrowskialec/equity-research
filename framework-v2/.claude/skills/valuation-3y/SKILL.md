---
name: valuation-3y
description: Build a 3-year company report for one biotech, financial or growth stock, before its next event (earnings, trial result, FDA decision). Gathers sourced data, writes the model file, runs the engine (growth, financial or biotech model), and writes the report with scenarios, buy and trim prices, event plan and position size. Use for "value X", "what is X worth", "report on X", "should I buy X before earnings / the readout", or any single-stock deep dive in this framework. Not for multi-stock screens.
---

# Company report, 3-year horizon

Run everything from `framework-v2/` (`cd framework-v2`): every path below is relative to it. This is the repo's only valuation method since 2026-11-24. First read the standing rules at the top of `../docs/lessons-learned.md`; they override anything here that disagrees.

**The engine rates. You never do.** `python3 -m engine` returns BUY only when every gate passes, otherwise WATCH with the failed gates listed. PASS (don't follow the name) is an analyst call, written in the report with its reason. If something the engine can't see should block a buy, put it in the model as `hold_reason`.

## Output, in `coverage/<TICKER>/`
| File | Contents |
|---|---|
| `model.json` | Engine inputs (format below) |
| `projection.csv` | Engine output |
| `sources.md` | Every figure: value, link, date, and how it was computed |
| `prices.csv` | Daily closes used for `worst_drawdown_2y` and the 20-day move |
| `report-<YYYY-MM-DD>.md` | From `templates/company-report.md` |

Save each pull to `sources.md` or `prices.csv` as it arrives.

## 1. Check the name is allowed (stop and say why if any fails)
- **In the universe:** an allowed sector (`config/framework.yaml` `universe.sectors`). For growth names, revenue growth ≥ 15% in each of the last two trailing-twelve-month periods (`get_metric_history(ticker, "revenues", "TTM", window=9)`).
- **Banned categories and tickers** in `config/framework.yaml` (`universe`).
- **Size:** market value ≥ $500M at the latest close.
- **Trading:** average daily value ≥ $5M over the last 20 trading days (Massive daily bars, volume × VWAP).
- **Deceptive practice in the last 3 years:** search regulator actions (SEC, FTC, CFPB, state regulators, and the FDA for biotech) and the 10-K legal-proceedings note. Record each finding with its date and the date it stops counting. "None found" must say where you looked.

## 2. Pick the model
| The company… | Type |
|---|---|
| is a bank, insurer, broker or lender (book value drives earnings) | `financial` |
| is a capital-light financial: asset manager, exchange, platform (price above ~3x tangible book) | `growth` (FCF after stock pay; set `dividend_payout_of_fcf` for dividend payers) |
| has no approved product, or one drug or trial drives most of its value | `biotech` |
| has an approved product but still burns cash | `biotech`, with the approved drug at stage `approved` and `years_to_approval: 0`, plus the pipeline |
| has an approved product and positive FCF after stock pay | `growth` |
| anything else | `growth` |

The growth model refuses to price a year with FCF ≤ 0 (critical warning). If any scenario has FCF ≤ 0 in year 3, the company belongs in `biotech` or needs a different method: say so.

## 3. Gather data (load tools with ToolSearch: `+MetricDuck`, `+Massive`)
- **Price:** Massive previous-day bar `/v2/aggs/ticker/{T}/prev`. Record its date as `price_date`. Fallback: MetricDuck `get_stock_price`, labelled end-of-day.
- **Price history:** Massive `/v2/aggs/ticker/{T}/range/1/day/{from}/{to}`, 5 years (or since listing). Our plan returns only about 2 years: record the first date you got and say the drawdown may be understated. Pass one workspace handle to every `store_as` call. Save to `prices.csv`.
  - `worst_drawdown_2y` = the worst fall from a closing high to a later closing low within any 2-year window, as a negative decimal (−0.55 = −55%).
  - **20-day move:** if the price moved more than 15% in the last 20 trading days, find and cite the cause before writing scenarios.
- **Statements:** MetricDuck `get_financials` (annual 3 years + last 4 quarters). Quote from `raw_data`, not the rounded table.
- **Stock pay:** `get_metric_history(ticker, "stock_comp", period_type="TTM")`. `compare_companies` does not serve it.
- **FCF:** rebuild from the company's own reconciliation in the earnings release when it has one (`get_filing_section(..., "earnings_gaap_reconciliation")`). MetricDuck's capex can miss capitalized software.
- **Shares, cash, debt:** latest balance sheet. For biotech, the diluted share count including options and warrants.
- **Financials only:** **tangible** book per share (equity − goodwill − intangibles) ÷ shares, and ROE on tangible equity. The model's `roe_y1`/`roe_y3` are returns on tangible equity. Pull 6 years of ROE (`get_metric_history(ticker, "roe", "FY", window=6)`). Enter `payout_ratio` from the filings; the engine refuses to assume one.
- **Organic growth:** check goodwill (`get_metric_history(ticker, "goodwill", "Q")`). A jump means acquired revenue: base the growth path on organic growth.
- **Next event and its basis:**
  - Earnings: last year's release date from `list_filings(ticker, form_subtype="8-K-earnings")`, plus one year, labelled "(est.)" until the company confirms it.
  - Biotech: the trial (ClinicalTrials.gov ID, endpoint, size) and any FDA date, from the company's filings or releases.
  - Record `next_event_date` and `next_event_basis` in the model.
- **What the market expects:** Massive's options chain snapshot is not on our plan. Use:
  - option contracts: `/v3/reference/options/contracts` for the underlying;
  - daily option bars for the at-the-money call and put: `/v2/aggs/ticker/O:.../range/1/day/...`;
  - the method in `screens/2026-11-24-finviz-implied-move/implied_move_score.py`. Take the straddles on the expiry before and after the event; the earnings-only move is m_event² = m_post² − (m_pre² ÷ N_pre) × (N_post − 1); `engine.earnings.implied_move` = straddle ÷ price.
  - Record each leg's trade date and volume. Grade the data A–D. Write `implied_move` in the model.
  - **An event within 30 days of the price date with no `implied_move` blocks a BUY.**
- **Earnings history:** 9+ quarters of diluted EPS (`get_metric_history(ticker, "eps_diluted", "Q", window=12)`) → `engine.earnings.surprise_score`.
- **Guidance and risks:** `get_filing_index` → `get_filing_section` (risk factors, MD&A, debt, legal). What management says on calls is a claim: label it, and note when a transcript is machine-made.

### Traps seen before
- News-site prices differ from the closing price. Use the feed.
- Don't count cash twice: if net cash is in the model, remove after-tax interest on it from FCF. The engine adds kept FCF to cash each year and ignores interest on it.
- Adjust for deals that closed or close within 3 months.
- Don't double a seasonal half-year.
- One-off gains (investment, derivative, business sale, tax valuation-allowance release) come out of ROE and earnings (MIAX, RELY).
- A current ROE above 1.5× its 6-year average is a peak. The Expected case should not assume it lasts.
- Holding company with a listed stake (HCI owns 83.6% of Exzeo): book value misprices it. Set `hold_reason` until a sum-of-parts check is done.
- Life insurers' earnings move with derivative and reserve marks: say the book model is a poor fit.
- **Finance leases are capex:** companies that lease capacity (data centers, stores, fleets) don't show it in cash capex. Subtract new finance-lease assets (XBRL `RightOfUseAssetObtainedInExchangeForFinanceLeaseLiability`, TTM) from FCF and add the finance-lease liability (`FinanceLeaseLiability`) to net debt. Report leases signed but not started (`UnrecordedUnconditionalPurchaseObligationBalanceSheetAmount`, Finance Lease) as a commitment (MSFT: $364.6bn).
- If no interest-income fact is tagged, use management's own statement on net interest (labelled Issuer-published) and say so.
- Customer money (payments, payroll, card float) can inflate operating cash flow: find where it sits before trusting OCF.
- Biotech: if cash runs out before year 3, enter `planned_raise_mn` and `raise_price`. Otherwise the engine flags it critical.

## 4. Write `model.json` and run
Format: `engine/examples/<type>-example.json`.

**Required in every file:**
- `type`, `ticker`, `price`, `price_date`
- `worst_drawdown_2y`
- `next_event_date`, `next_event_basis`
- `single_event`: true when one event decides the value, e.g. hurricane-exposed insurers or a single-asset biotech
- `implied_move`, when the event is within 30 days

**Optional:** `hold_reason`.

**By type:**
- Growth: `shares_mn`, `net_debt_mn` (negative = net cash), `revenue0_mn`, `fcf0_mn` (after stock pay); per scenario `growth_y1`, `growth_y3`, `margin_y3`, `multiple_y3`, `share_change`.
- Financial: `tangible_book_per_share`, `payout_ratio`; per scenario `roe_y1`, `roe_y3`, `price_to_book_y3`, `share_change`.
- Biotech: `shares_mn`, `cash_mn`, `burn_per_year_mn`, `drugs` (each with `stage`, `peak_sales_mn`, `years_to_approval`, `cost_after_year3_mn`, plus `chance` and `chance_source` only when overriding the industry rate), `catalyst` (`drug`, `date`), `market` scenarios.

**Never put targets** (buy or trim returns) in a model file: the engine refuses them. They live in `config/framework.yaml`.

**Scenario rules:**
- Growth and financial models: exactly four scenarios, named `Bad`, `Weak`, `Expected`, `Strong`. Chances add to 100%. Write the Bad case first.
- Biotech: scenarios come from success / fail × the `market` block.
- The Bad case must be at least as bad as `worst_drawdown_2y`; the engine checks.
- The Expected case should not beat the company's own guidance or long-range target without a stated reason.
- Biotech pass rates default to the industry averages in `config/framework.yaml` (`biotech_defaults`). Override one drug only with a cited reason in `chance_source`.
- Year-3 multiples: justify them from what similar companies trade at today, with sources. They are judgment: say so.

```bash
python3 -m engine coverage/<TICKER>/model.json coverage/<TICKER>/projection.csv
```

The engine prints the scenarios, expected and compounded return, chance of loss, worst case, buy-below and trim-above. It also prints **the same with year-3 multiples 20% lower**, any warnings, and the decision gate by gate:
1. fresh price
2. price at or below buy-below
3. compounded return ≥ 5%/yr
4. bad case at least as bad as the real drawdown
5. no critical warning
6. no analyst hold
7. implied move known before a near event

If a gate fails because an input is wrong, fix the input and say so in `sources.md`. Never fix it by bending the inputs toward a BUY.

## 5. Write the report
Use `templates/company-report.md`:
- Plain words. Bad case first.
- Copy the engine's numbers, gates and warnings exactly; no number in the text that the engine run didn't produce or `sources.md` doesn't hold.
- Mark every estimate and every `MISSING` item.

## 6. Finish
- **`events/calendar.csv`:** add the event (columns `date,ticker,event,market_expects,our_view,source,added`). The file uses Windows line endings (`\r\n`): keep them.
- **`events/scorecard.csv`:** add the prediction (scenario prices and chances). Never edit an existing row: a correction is a new row, with the old one marked superseded.
- **`portfolio/watchlist.md`:** update the row, or move the name out of the candidates section.
- **Commit** the model, CSVs, sources and report together. Run `python3 -m unittest discover tests` first.
- **Tell the user:**
  - the engine's rating and its failed gates;
  - price vs buy-below;
  - the scenario table;
  - the 20%-lower-multiples result;
  - the event date with its basis, and the implied move;
  - the size limit;
  - the weakest data point.
- **Lessons:** if the run taught something, add a dated entry to `../docs/lessons-learned.md` and update this skill.
