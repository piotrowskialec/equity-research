---
name: valuation-3y
description: Build a 3-year company report for one biotech, financial or growth stock, before its next event (earnings, trial result, FDA decision). Gathers sourced data, writes the model file, runs the engine (growth, financial or biotech model), and writes the report with scenarios, buy and trim prices, event plan and position size. Use for "value X", "what is X worth", "report on X", "should I buy X before earnings / the readout", or any single-stock deep dive in this framework. Not for multi-stock screens.
---

# Company report, 3-year horizon

Run everything from `framework-v2/` (`cd framework-v2`): every path below is relative to it. This is the repo's only valuation method since 2026-11-24. Read `../docs/lessons-learned.md` first.

Output, in `coverage/<TICKER>/`:
- `model.json`: inputs for the engine, each with its source
- `projection.csv`: engine output
- `sources.md`: every figure, its link and date
- `report-<YYYY-MM-DD>.md`: from `templates/company-report.md`

## 1. Check the name is allowed
Sector, size, trading volume, banned categories and the deceptive-practice check in `CLAUDE.md`. If it fails, stop and say why.

## 2. Pick the model
| The company… | Type |
|---|---|
| is a bank, insurer, broker or lender (book value drives earnings) | `financial` |
| is a capital-light financial: asset manager, exchange, platform (price above ~3x tangible book) | `growth` (FCF after stock pay; set `dividend_payout_of_fcf` for dividend payers) |
| has no approved product, or one drug or trial drives most of its value | `biotech` |
| otherwise (including commercial-stage biotech with positive cash flow) | `growth` |

## 3. Gather data (load tools with ToolSearch: `+MetricDuck`, `+Massive`)
- **Price:** Massive previous-day bar (`/v2/aggs/ticker/{T}/prev`). Write the date. Fallback: MetricDuck `get_stock_price`, labelled end-of-day.
- **Statements:** MetricDuck `get_financials` (annual 3 years + last 4 quarters). Quote from `raw_data`, not the rounded table.
- **Shares, cash, debt:** latest balance sheet; diluted share count including options and warrants for biotech.
- **Next event:** MetricDuck `get_company_events`; for biotech also the trial (ClinicalTrials.gov ID, end point, size) and any FDA decision date from the company's filings or releases.
- **What the market expects:** Massive options chain → at-the-money call + put nearest after the event → `engine.earnings.implied_move`. For earnings, also MetricDuck `get_earnings` history and `engine.earnings.surprise_score`.
- **Guidance and risks:** MetricDuck `get_filing_index` → `get_filing_section` (risk factors, MD&A, debt, legal).
- Write each figure into `sources.md` as you go.

### Traps seen before
- News-site prices differ from the closing price. Use the feed.
- Stock pay is a real cost. Subtract it from free cash flow.
- Don't count cash twice: if net cash is added to value, remove interest earned on it from cash flow.
- Adjust for deals that closed or close within 3 months.
- Don't double a seasonal half-year.
- Holding companies with a listed stake (HCI owns 83.6% of Exzeo): book value misprices them. Say so and don't rate until a sum-of-parts check is done.
- Strip one-off gains (investment, derivative, business-sale) from ROE before using it (MIAX).
- Biotech: check the cash runway against the event date. Running out before year 3 means a share sale: put it in `planned_raise_mn`.
- Stock pay comes from `get_metric_history(ticker, "stock_comp", period_type="TTM")`; `compare_companies` does not serve it.
- Financials: use six years of ROE, not the latest year. A current ROE above 1.5× its average is a peak; the Expected case should not assume it lasts.
- Growth from acquisitions (a goodwill jump in `get_metric_history(ticker, "goodwill", "Q")`) is not organic: base the growth path on organic growth.
- `worst_drawdown_2y`: compute it from Massive daily closes (worst peak-to-trough fall inside any 2-year window) and save the series in `coverage/<TICKER>/`.
- If the stock moved more than 15% in the last 20 days, find and cite the cause before writing scenarios.

## 4. Write `model.json` and run
Format: see `engine/examples/<type>-example.json`. Required in every file: `price_date`, `worst_drawdown_2y` (real worst 2-year fall from Massive closes) and `single_event`. Biotech also: catalyst `date`, `cost_after_year3_mn` per drug, `chance_source` for any overridden chance. Never put targets (buy or trim returns) in a model file: the engine refuses them. Rules:
- 3–4 scenarios (biotech: success / fail × market conditions). Chances add to 100%. Start from the bad case.
- Biotech pass rates default to industry averages (see `engine/biotech.py`). Change one only with a cited reason (e.g. the same drug class has a better record).
- Year-3 multiples: justify from what similar companies trade at today, with sources. They are judgment: say so.

```bash
python3 -m engine coverage/<TICKER>/model.json coverage/<TICKER>/projection.csv
```

The engine prints warnings and the decision gate by gate. **Use its rating; never set one by hand.** Then check:
- Does the expected scenario match the company's own guidance? If it beats it, say why.
- Does the answer flip if the year-3 multiple is 20% lower? Run it and report.
- Is the bad case bad enough? Compare it with the company's worst past drawdown (Massive price history).

## 5. Write the report
Use `templates/company-report.md`. Plain words. Bad case first. Every number linked or marked as an estimate.

## 6. Finish
- Add the event to `events/calendar.csv` and the prediction (scenario prices and chances) to `events/scorecard.csv`.
- Update `portfolio/watchlist.md`.
- Commit model, CSV, sources and report together.
- Tell the user: rating, price vs buy-below, the scenario table, the event date and plan, size, and the weakest data point.
