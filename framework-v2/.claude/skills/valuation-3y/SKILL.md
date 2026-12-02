---
name: valuation-3y
description: Measure one company's fair value against its market price. Gathers sourced data, writes the model file (3-year scenarios, bad case first), runs the fair value Monte Carlo and writes the fair value card (UNDERVALUED / FAIRLY VALUED / OVERVALUED, median fair value, 80% range, chance it is worth more than its price). Use for "value X", "what is X worth", "is X undervalued", "fair value of X", or any single-stock deep dive in this framework. Not for multi-stock screens.
---

# Fair value of one company

Run from `framework-v2/` (`cd framework-v2`). One goal: **measure what the company is worth today and compare it with its market price.** Read the standing rules at the top of `../docs/lessons-learned.md` first.

**The engine values; you never type a fair value.** `python3 terminal.py value <TICKER>` writes `coverage/<T>/fair_value.md` and `fair_value.json` from the model. Your job is the inputs, each with a source.

## Output, in `coverage/<TICKER>/`
| File | What |
|---|---|
| `model.json` | The inputs (format: `engine/examples/<type>-example.json`) |
| `sources.md` | Every input with its link and date, and the scenario build sheet |
| `fair_value.md`, `fair_value.json` | Written by `terminal.py value`, never by hand |

Then add or update the name's row in `watchlist/master.csv` (`python3 tools/csvrow.py` keeps the CRLF line endings).

## 1. Is the name allowed?
US-listed, and not in `config/framework.yaml` `universe.never` / `never_tickers` (gambling, predatory or payday lending (pawn and buy-now-pay-later included), tobacco, controversial weapons, BRK.A, BRK.B, COST, LLY). Search for a regulator finding of deceptive practice in the last 3 years (SEC, FTC, CFPB, state attorneys general, plus any regulator the 10-K legal note names) and record the searches in `sources.md`. A finding excludes the name; a question you can't settle goes in the model as `hold_reason` (the board flags it ⚑) and to the user.

## 2. Pick the model (`"type"`)
| Company | `type` | 3-year value comes from |
|---|---|---|
| Growth, compounders, cyclicals (on 5-year normalized owner FCF, never peak margins), asset managers, exchanges | `growth` | FCF after stock pay × year-3 EV/FCF multiple, plus kept cash |
| Banks, insurers, brokers, lenders | `financial` | Tangible book per share grown by kept earnings × year-3 P/TBV |
| REITs, infrastructure, regulated utilities | `real_asset` | AFFO per share × year-3 P/AFFO |
| Clinical-stage biotech | `biotech` | Each drug's peak sales × chance of approval, plus cash, minus burn |
Every model adds the dividends paid over the 3 years.

## 3. Gather data (ToolSearch: `+MetricDuck`, `+Massive`)
- **Price:** Massive `/v2/aggs/ticker/{T}/prev`; record `price_date`. The board re-prices daily from `watchlist/prices/`.
- **Statements:** MetricDuck `get_financials` (annual 3 years + last 4 quarters); quote `raw_data`, not the rounded table.
- **Stock pay:** `get_metric_history(ticker, "stock_comp", period_type="TTM")`.
- **FCF:** rebuild from the company's own reconciliation (`get_filing_section(..., "earnings_gaap_reconciliation")`); subtract stock pay.
- **Shares, cash, debt:** latest balance sheet (biotech: diluted count with options and warrants).
- **Financials:** tangible book per share from the latest 10-Q (`get_xbrl_facts(ticker, "goodwill,intangible", form_type="10-Q")`); ROE on tangible equity.
- **Organic growth:** a goodwill jump (`get_metric_history(ticker, "goodwill", "Q")`) means bought revenue.

### Traps seen before
- Don't count cash twice: with net cash in the model, remove after-tax interest on it from FCF (the engine adds kept FCF to cash).
- Finance leases are capex: subtract new finance-lease assets from FCF and add the lease liability to net debt.
- One-off gains come out of earnings and ROE; a ROE above 1.5× its 6-year average is a peak.
- Customer money (payments, payroll float) can inflate operating cash flow.
- Tax losses running out inside 3 years: rebuild FCF at the full tax rate.
- Adjust for deals that closed or close within 3 months. Don't double a seasonal half-year.
- Royalty businesses: if a patent step-down falls inside 3 years and its size isn't disclosed, write "not enough evidence".
- A holding company with a listed stake: book value misprices it; value the stake separately in `adjustments`.

## 4. Write `model.json`
- 3-4 scenarios whose chances add to 100%, **Bad first**. Before the first run, write a build sheet in `sources.md`: for each scenario, the arithmetic behind each input from today's figures. Chances and multiples are judgment: say why.
- After the first run, inputs are frozen: log any change in a "Changes after the first run" table in `sources.md` with the reason.
- Optional, each with a note and a source in `sources.md`:
  - `beta` and `premiums` (e.g. `{"governance": 0.025}`) change the cost of equity (default: risk-free + 1.0 × 5% from `config/framework.yaml`);
  - `adjustments`: one-off items today in $M (`[{"label": ..., "amount_mn": -80.97}]`, e.g. a haircut on cash a controlling holder keeps);
  - `contingent`: a cost the company can't estimate (`median_mn`, `p95_mn`, `label`: a modelled stress range, never a filed figure);
  - `warrants` (`count_mn`, `strike`), `fx_vol` (a business reported in another currency).
- SBC (`coverage/SBC/model.json`) uses all of them; GNTX none.

## 5. Run and read
```
python3 terminal.py value <TICKER> [--pdf]
```
The card gives the median fair value and its 80% range, the chance the stock is worth more than its price, the upside, the scenario table, and which inputs move fair value most. **UNDERVALUED** needs at least 75% of the 10,000 simulated fair values above the price (`config/framework.yaml` `verdict`). If one input dominates the drivers table, check its source first: that is where the answer is most fragile. The card also gives the chance at input correlation 0 and 1: if the verdict changes there, say that it rests on the correlation judgment and name the inputs (from the drivers table) and adjustments that would move it.

## 6. Finish
Set the company's `watchlist/master.csv` row to `VALUED` with `research` = `coverage/<T>/fair_value.md` and the next re-value date in `next_step` (`python3 tools/csvrow.py watchlist/master.csv --set <T> status=VALUED research=coverage/<T>/fair_value.md next_step='...'`; the file is CRLF). `python3 terminal.py check` (models, cards, master statuses, ledgers, tests) must pass, then commit the model, sources and card together. Tell the user: the verdict, price vs median fair value, the chance it is undervalued, the top driver and the weakest input.
