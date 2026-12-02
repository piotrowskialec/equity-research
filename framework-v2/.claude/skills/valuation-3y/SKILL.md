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
| `prices.csv` | Daily closes used for `worst_drawdown_2y` and the 20-day move: columns `date,close,source`, written by a script from the Massive table, never pasted by hand |
| `report-<YYYY-MM-DD>.md` | From `templates/company-report.md` |

Save each pull to `sources.md` or `prices.csv` as it arrives.

## 1. Check the name is allowed (stop and say why if any fails)
- **In the universe:** an allowed facet (`config/framework.yaml` `universe.sectors`: growth, compounder, financial, biotech, cyclical, real_assets, special_situation; widened 2026-11-28). Growth means revenue growth ≥ 15% in each of the last two trailing-twelve-month periods (`get_metric_history(ticker, "revenues", "TTM", window=9)`). A slower durable business is a compounder (or a cyclical) and clears the same 15% / 5% / strict Gate 4 hurdles: growth is a label, no longer a gate.
- **Banned categories and tickers** in `config/framework.yaml` (`universe`).
- **Size:** market value ≥ $500M at the latest close (Core Tier), or $200M–$500M (Small-Cap Discrepancy Tier).
- **Trading:** average daily value ≥ $5M over the last 20 trading days (Massive daily bars, volume × VWAP), or $1M–$5M for the Small-Cap Tier. A Small-Cap Tier name sets `"small_cap": true` in `model.json`: the engine caps its size at 2%; every gate is the same.
- **Deceptive practice in the last 3 years.** Do every search below and write each one in the `sources.md` ethics table, even when nothing is found. A row says where you looked, the search words and the date. One combined search for several regulators does not count (NMIH, 2026-11-25: the FTC search was skipped that way).
  1. **The 10-K/10-Q legal note** (`get_filing_section(..., "legal_proceedings")` and the contingencies note). List every regulator it names, **foreign ones included** (MSFT: the Irish Data Protection Commission).
  2. **SEC:** web search `"<company name>" site:sec.gov litigation OR "administrative proceeding"`.
  3. **FTC:** web search `"<company name>" site:ftc.gov cases`.
  4. **CFPB:** web search `"<company name>" site:consumerfinance.gov enforcement` (required for financials; do it for all).
  5. **State attorneys general:** web search `"<company name>" "attorney general" settlement deceptive`.
  6. **FDA (biotech):** warning letters and untitled letters for the company.
  7. **Each regulator named in step 1** that isn't covered above (MIAX: the CFTC; RELY: Australia's AUSTRAC).
  8. **The industry's own primary regulator, even when the legal note doesn't name it:**
     - insurers: the home-state insurance department, e.g. Florida's OIR;
     - payments and remittance companies: state money-transmitter regulators;
     - banks: OCC, FDIC or the Fed;
     - brokers: FINRA.
     This is where most findings against small financials are. The 2026-11-26 searches found Florida OIR consent orders against Slide ($250,000) and HCI's TypTap ($150,000) that the other seven searches missed.
  - **One search per regulator.** Searching several companies in one query is fine, but never several regulators: `site:ftc.gov OR site:consumerfinance.gov` returns pages from neither.
  - **A record you can't open:** search for the record itself (e.g. `violationtracker "<subsidiary>" <state> penalty`). Search engines index Violation Tracker and regulators' lists even when this session can't fetch them; ACGL's "undated" $5M penalty turned out to be a 2019 order that way.
  - If any search can't be done, set `hold_reason` starting "Ethics check incomplete:" and name the missing searches. `check_coverage.py` fails a report whose ethics section lacks an SEC, FTC, CFPB or state attorney general row (and FDA for biotech) unless that hold is set.
- **Classify each finding within 3 years:** is it a finding (a decision, order or settlement, not just a charge) of **deceptive practice** (misleading customers, investors or regulators)? Privacy, antitrust or safety findings are not deceptive practice unless the decision says the company misled people. If you can't tell without reading the decision, or the call is close, **don't decide it yourself**: set `hold_reason` naming the finding, and put the question to the user in your final message. Record the date it stops counting (decision date + 3 years).
  - **Precedents set by the user (2026-11-26): these are not deceptive practice.**
    - Claims-handling procedure violations: late acknowledgements, unappointed adjusters, and required disclosure statements left out (Florida OIR orders against Slide and TypTap, 2025).
    - Data-protection findings on legal basis, transparency or fairness (the Irish DPC's LinkedIn decision, 2024).
    - Each of these counts only if the decision itself says the company misled people.
    - Classify such findings yourself, cite this precedent in the ethics table, and don't hold the name.
  - **A lawsuit or investigation is not a finding.** Example: the ACCC's suit against Microsoft. Write it in the ethics table as "watch". If it ends in a finding or an admission that the company misled people, it counts from that date.

## 2. Pick the model
| The company… | Type |
|---|---|
| is a bank, insurer, broker or lender (book value drives earnings) | `financial` |
| is a capital-light financial: asset manager, exchange, platform (price above ~3x tangible book) | `growth` (FCF after stock pay; set `dividend_payout_of_fcf` for dividend payers) |
| has no approved product, or one drug or trial drives most of its value | `biotech` |
| has an approved product but still burns cash | `biotech`, with the approved drug at stage `approved` and `years_to_approval: 0`, plus the pipeline |
| has an approved product and positive FCF after stock pay | `growth` |
| is a REIT, infrastructure owner or regulated utility (AFFO drives value) | `real_asset` |
| is a cyclical: industrial, materials, energy, homebuilder | `growth` on **5-year normalized** owner FCF (never TTM); a TTM margin above 1.35x its 5-year median is a peak-margin trap: build the Bad case on trough margins |
| is a holding company, spin-off or net-cash stub (the parts are worth more than one multiple says) | `growth` or `financial` for the operating stub, plus `coverage/<T>/sotp.json` and `python3 tools/sotp_check.py coverage/<T>`; keep `hold_reason` until the report quotes its output |
| anything else (compounders included) | `growth` |

The growth model refuses to price a year with FCF ≤ 0 (critical warning). If any scenario has FCF ≤ 0 in year 3, the company belongs in `biotech` or needs a different method: say so.

## 3. Gather data (load tools with ToolSearch: `+MetricDuck`, `+Massive`)
- **Price:** Massive previous-day bar `/v2/aggs/ticker/{T}/prev`. Record its date as `price_date`. Fallback: MetricDuck `get_stock_price`, labelled end-of-day.
- **Price history:** Massive `/v2/aggs/ticker/{T}/range/1/day/{from}/{to}`, 5 years (or since listing). Our plan returns only about 2 years. Pass one workspace handle to every `store_as` call. Compute the drawdown, 20-day move and 20-day trading with `query_data` SQL.
  - **Always fill the first 3 years from MetricDuck** `get_stock_price(ticker, start_date, end_date, limit=800)` (IEX closes) in windows of **18 months or less**. A longer reply is cut at about 20K characters and silently keeps the newest rows, so check that each reply's first row is the start date you asked for. On 2026-11-25 the 2-year figure understated the real worst fall for 2 of 3 names: ACGL −16% vs −26%, AX −35% vs −46%.
  - **No gap:** the MetricDuck windows must run all the way to the day before Massive's first bar. NMIH's first run stopped at 2023-06-30 and left 17 months unchecked, including the stock's highest close.
  - **Record each window as `start..end`** in the source column of `watchlist/drawdowns/<T>.csv` (e.g. `MetricDuck get_stock_price (IEX) 2023-06-01..2024-11-25; first close of the window`), with each window's first and last close. `check_coverage.py` reads those ranges and fails on a gap over 5 days or windows that stop short of Massive's 2 years.
  - A high before the Massive window can pair with a low inside it: check highs in the 2 years before Massive's first date.
  - **Exact method (2026-11-26):** from each MetricDuck window, save the window's first close and its extreme closes (each high and the lowest close after it) to `watchlist/drawdowns/<T>.csv`. Then compute the worst fall in one Massive `query_data` over the Massive table plus those points as a `VALUES` list. Save the pair, the first close and the last close in `prices.csv`; `tools/drawdown.py` must reproduce `worst_drawdown_2y`.
  - A stock listed less than 5 years ago: set `listed_on` and `drawdown_since` to its first close.
  - `prices.csv` (`date,close,source`): Massive closes written by a script; MetricDuck closes can't be scripted, so save only the closes the figures use, with their source.
  - `worst_drawdown_2y` = the worst fall from a closing high to a later closing low within any 2-year window, as a negative decimal (−0.55 = −55%).
  - **20-day move:** if the price moved more than 15% in the last 20 trading days, find and cite the cause before writing scenarios.
- **Statements:** MetricDuck `get_financials` (annual 3 years + last 4 quarters). Quote from `raw_data`, not the rounded table.
- **Stock pay:** `get_metric_history(ticker, "stock_comp", period_type="TTM")`. `compare_companies` does not serve it.
- **FCF:** rebuild from the company's own reconciliation in the earnings release when it has one (`get_filing_section(..., "earnings_gaap_reconciliation")`). MetricDuck's capex can miss capitalized software.
- **Shares, cash, debt:** latest balance sheet. For biotech, the diluted share count including options and warrants.
- **Financials only:** **tangible** book per share (equity − goodwill − intangibles) ÷ shares, with goodwill and intangibles from the **latest 10-Q** (`get_xbrl_facts(ticker, "goodwill,intangible", form_type="10-Q")`; often one fact, `IntangibleAssetsNetIncludingGoodwill`), not goodwill alone from the 10-K (NMIH: 3.244 → 3.634), and ROE on tangible equity. The model's `roe_y1`/`roe_y3` are returns on tangible equity. Pull 6 years of ROE (`get_metric_history(ticker, "roe", "FY", window=6)`). Enter `payout_ratio` from the filings; the engine refuses to assume one. Take dividends from the consolidated cash flow statement (`get_financials`, quarterly). MetricDuck's FY `dividends_paid` can be a subsidiary paying its parent, a fact tagged to a legal-entity member (NMIH: $98.4M a year to the parent, $0 to shareholders).
- **Organic growth:** check goodwill (`get_metric_history(ticker, "goodwill", "Q")`). A jump means acquired revenue: base the growth path on organic growth.
- **Next event and its basis:**
  - Earnings: last year's release date from `list_filings(ticker, form_subtype="8-K-earnings")`, plus one year, labelled "(est.)" until the company confirms it. The basis must produce the date written: if you move it to the same weekday, say so ("the Tuesday one year after ...").
  - Biotech: the trial (ClinicalTrials.gov ID, endpoint, size) and any FDA date, from the company's filings or releases.
  - Record `next_event_date` and `next_event_basis` in the model.
- **What the market expects:** Massive's options chain snapshot is not on our plan. Use:
  - option contracts: `/v3/reference/options/contracts` for the underlying;
  - daily option bars for the at-the-money call and put: `/v2/aggs/ticker/O:.../range/1/day/...`;
  - `python3 tools/implied_move.py <input.json>` (no network; `--template` prints the input, `--json` for machine-readable output). Give it the spot and its date, the event date and basis, and the ATM call and put closes on the expiry before and after the event, each with its trade date, volume and strike. It moves a stale leg by delta 0.5, fills a missing leg by put-call parity (flagged), takes the event-only move m_event² = m_post² − (m_pre² ÷ N_pre) × (N_post − 1) with US market holidays skipped, warns and clamps to 0.0 in the shock regime (m_event² ≤ 0), and grades the data A–D. With no pre-event expiry it reports the post-event move as an upper bound. (Same method as the 2026-11-24 screen, `screens/2026-11-24-finviz-implied-move/`, kept there as the record; a test rebuilds that screen's scores with the tool.)
  - Paste its Markdown into `sources.md` (each leg's trade date and volume, the grade) and its `market_expects` cell into `events/calendar.csv`. Write `implied_move` in the model.
  - **An event within 30 days of the price date with no `implied_move` blocks a BUY.**
- **Earnings history:** 9+ quarters of diluted EPS (`get_metric_history(ticker, "eps_diluted", "Q", window=12)`) → `engine.earnings.surprise_score`. If the earnings releases name one-offs per share (investment gains and losses, tax items, deal costs), compute the score both ways, raw and with them removed, and report both with the source (MSFT: OpenAI gains and losses).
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
- **Tax losses running out:** if operating cash flow adds back deferred tax, or the company recently released a tax valuation allowance, find the tax-loss carryforwards (XBRL `OperatingLossCarryforwards`). If they run out within the horizon, rebuild FCF at a full tax rate: operating income (stock pay already in it) × (1 − effective rate) + depreciation − capex. EVER: screen yield 12.5% → 9.1% fully taxed.
- **Royalty and licensing companies:** find when the patents behind the royalties expire, and what happens to the royalty rate then (10-K risk factors and revenue note). If it is inside the horizon and the step-down size isn't disclosed, write "not enough evidence" rather than guess. HALO: core patents expire 2027 and 2029; size of the step-down not disclosed.
- **Dividends larger than FCF after stock pay** (MSFT: ~$29bn of dividends on $26.7bn): `dividend_payout_of_fcf` can't exceed 1, so set it to 0. All FCF then counts as kept cash, and total value is the same. Say in the report that the dividend is being paid partly from the balance sheet.
- **Investment phase:** when capex (plus new finance leases) as a share of revenue has risen by more than 10 points in 3 years, FCF today is depressed by choice. Show the 3–5 year margin history, build each scenario's year-3 margin in the build sheet (step 4), and report the engine's "Expected path needs" line next to that history.
- Biotech: if cash runs out before year 3, enter `planned_raise_mn` and `raise_price`. Otherwise the engine flags it critical.
- **Net cash hides in investments** (GNTX, 2026-11-28): the balance sheet's cash line can omit debt securities. Search the 10-Q XBRL (`get_xbrl_facts(ticker, "investments", form_type="10-Q")`, concept `InvestmentsFairValueDisclosure`, short- and long-term members), add them to net cash, leave out venture or equity stakes (say so), then remove after-tax interest on that cash from FCF.
- **Acquired revenue inside TTM** (GNTX's VOXX, closed 2025-04-01): when a deal closed inside the last two TTM windows, TTM growth mixes in acquired quarters. Say so and do not use it as organic growth.
- **Next-event basis when no IR calendar is harvested:** `get_company_events(ticker)` lists the 8-K Item 2.02 results dates; last year's same release + 52 weeks, labelled est. (Massive's tagged 8-K history did not reach January-March 2026 on 2026-11-28).
- **Massive's 2 years roll with the calendar:** on 2026-11-28 the 2-year pull started 2024-11-29, not 2024-11-27. The second MetricDuck window must run to the day before Massive's first bar.
- **PDF:** `tools/report_pdf.py` needs the Python `markdown` package (in `requirements.txt` since 2026-11-28) and Playwright's Chromium.
- **Net cash hides in investments** (GNTX, 2026-11-28): the balance sheet's cash line can omit debt securities. Search the 10-Q XBRL (`get_xbrl_facts(ticker, "investments", form_type="10-Q")`, concept `InvestmentsFairValueDisclosure`, short- and long-term members), add them to net cash, leave out venture or equity stakes (say so), then remove after-tax interest on that cash from FCF.
- **Acquired revenue inside TTM** (GNTX's VOXX, closed 2025-04-01): when a deal closed inside the last two TTM windows, TTM growth mixes in acquired quarters. Say so and do not use it as organic growth.
- **Next-event basis when no IR calendar is harvested:** `get_company_events(ticker)` lists the 8-K Item 2.02 results dates; last year's same release + 52 weeks, labelled est. (Massive's tagged 8-K history did not reach January-March 2026 on 2026-11-28).
- **Massive's 2 years roll with the calendar:** on 2026-11-28 the 2-year pull started 2024-11-29, not 2024-11-27. The second MetricDuck window must run to the day before Massive's first bar.
- **PDF:** `tools/report_pdf.py` needs the Python `markdown` package (in `requirements.txt` since 2026-11-28) and Playwright's Chromium.
- **Related-party revenue** (SBC, 2026-12-01): when most revenue comes from entities a controlling family runs, the fee level is a decision that can be reversed (SBC's fees were cut on 2025-04-01 and raised on 2026-06-01). Read the related-party note's revenue table, put a reversal in the Bad case, and never lift the Expected margin to pay for it.
- **SPAC listings:** `listed_on` is the first trading day under the new ticker; pre-merger prints (trust value, squeezes) are a recorded sensitivity, not the drawdown. Massive's daily bars may not reach the listing day: fill from MetricDuck and say which close is first.
- **Lumpy related-party working capital:** when TTM operating cash flow swings by tens of millions on related-party receivables, use a multi-quarter average for `fcf0` and show the alternatives in `sources.md`.
- **A newly valued name** also needs its `watchlist/bars_2y/` backfill (checksum), its close in the latest `watchlist/prices/` file, a `tools/daily_watch.py` re-run, and the test suite (lessons rule 60).
- **Report checks take a path or a folder:** `python3 tools/check_report.py coverage/<T>/report-<date>.md` and `python3 tools/report_pdf.py coverage/<T>/report-<date>.md` work as well as the folder form (2026-12-01).

## 4. Write `model.json` and run
Format: `engine/examples/<type>-example.json`.

**Before the first run, write a scenario build sheet in `sources.md`.** For each scenario, show the arithmetic behind each input from today's figures:
- **Growth:** year-3 margin = operating cash flow − capex − new finance leases − stock pay, each as a share of revenue.
- **Financial:** ROE from the components you expect to change, e.g. credit losses, margin and payout.
- **Biotech:** peak sales = patients × share × price.

Check each scenario hangs together. A Bad case with weak demand but capex still at its peak is not a scenario.

**After the first run, inputs are frozen.** If you change any input after seeing engine output, add a row to a "Changes after the first run" table in `sources.md`: date, field, old → new, why, and what it did to the price and rating. Say so in the report too. A change that moves the rating toward BUY needs a reason that has nothing to do with the result.

**Required in every file:**
- `type`, `ticker`, `price`, `price_date`
- `worst_drawdown_2y` and `drawdown_since` (first close behind it). The engine fails gate 4 unless the history covers 5 years, or the stock listed later and you set `listed_on`. Run `python3 tools/drawdown.py coverage/<TICKER>/prices.csv` to get both.
- `next_event_date`, `next_event_basis`
- `single_event`: true when one event decides the value, e.g. hurricane-exposed insurers or a single-asset biotech
- `implied_move`, when the event is within 30 days

**Optional:** `hold_reason`.

**By type:**
- Growth: `shares_mn`, `net_debt_mn` (negative = net cash), `revenue0_mn`, `fcf0_mn` (after stock pay); per scenario `growth_y1`, `growth_y3`, `margin_y3`, `multiple_y3`, `share_change`.
- Financial: `tangible_book_per_share`, `payout_ratio`; per scenario `roe_y1`, `roe_y3`, `price_to_book_y3`, `share_change`.
- Biotech: `shares_mn`, `cash_mn`, `burn_per_year_mn`, `drugs` (each with `stage`, `peak_sales_mn`, `years_to_approval`, `cost_after_year3_mn`, plus `chance` and `chance_source` only when overriding the industry rate), `catalyst` (`drug`, `date`), `market` scenarios.
- Real asset: `affo_per_share0` (TTM, from the company's AFFO reconciliation), `payout_ratio` (dividends ÷ AFFO; above 1.0 is a critical warning), `net_debt_to_ebitda` (required; above 7x needs `leverage_note`), optional `nav_per_share`; per scenario `affo_growth_y1`, `affo_growth_y3` (growth of TOTAL AFFO), `price_to_affo_y3`, `share_change` (per-share AFFO grows by (1 + total growth) ÷ (1 + share_change) − 1). Format: `engine/examples/real-asset-example.json`.
- Any type: `small_cap: true` for the Small-Cap Tier (default false).

**Never put targets** (buy or trim returns) in a model file: the engine refuses them. They live in `config/framework.yaml`.

**Scenario rules:**
- Growth and financial models: exactly four scenarios, named `Bad`, `Weak`, `Expected`, `Strong`. Chances add to 100%. Write the Bad case first.
- Biotech: scenarios come from success / fail × the `market` block.
- The Bad case must be at least as bad as `worst_drawdown_2y`; the engine checks.
- The Expected case should not beat the company's own guidance or long-range target without a stated reason.
- Biotech pass rates default to the industry averages in `config/framework.yaml` (`biotech_defaults`). Override one drug only with a cited reason in `chance_source`.
- Year-3 multiples: justify them from what similar companies trade at today, with sources. They are judgment: say so.
- **Match the basis.** The model's multiple is EV ÷ FCF *after stock pay (and leases, when counted)*. Headline multiples (MetricDuck `ev_fcf`, data sites) are on FCF *before* stock pay, which is larger, so they look lower. Convert any multiple you cite: multiple × headline FCF ÷ our FCF. Show the conversion in `sources.md`. (MSFT: 28.6–50.9x headline was 49.5–61.1x on our basis; the first draft compared across bases and drew the wrong conclusion.)

```bash
python3 -m engine coverage/<TICKER>/model.json coverage/<TICKER>/projection.csv
```

The engine prints the scenarios, expected and compounded return, chance of loss, worst case, buy-below and trim-above. For growth models it also prints the FCF growth the price assumes for 10 years and **what the Expected path alone needs to return 15% a year** (year-3 margin at its multiple, or multiple at its margin), so you don't work out sensitivities by hand. It also prints **the same with year-3 multiples 20% lower**, any warnings, and the decision gate by gate:
1. fresh price
2. price at or below buy-below
3. compounded return ≥ 5%/yr
4. bad case at least as bad as the real drawdown
5. no critical warning
6. no analyst hold
7. implied move known before a near event (an event dated before the price date fails: record its outcome and date the next one)

If a gate fails because an input is wrong, fix the input and say so in `sources.md`. Never fix it by bending the inputs toward a BUY.

**Then run the base-rate audit:** `python3 tools/base_rates.py <TICKER>` (no network). It tests the year-3 exit against the live 10-year yield (an FCF yield below r_f − 1% in Expected or Strong needs > 15% year-3 growth; a financial exit more than 25% above the Gordon-fair P/TBV), the Expected revenue CAGR against the Base Rate Book's size class (top-decile persistence is a FLAG), FCF margin expansion of +500bp or more, and how much of the expected value the Strong case supplies. Answer every WARNING and FLAG in the report; a top-decile FLAG also needs a line in `sources.md` starting "Base rate:" saying why this company beats it. The audit never changes a gate, and an answer never loosens an input.

**Buy window.** The engine also prints the prices at which the three price gates (buy-below, compounded floor, drawdown) pass together. "No price passes" means the Bad case is too mild to stay as bad as the real drawdown at any price that also returns 15%: say so in the report. The stock cannot become a BUY by falling; only new evidence or a rebuilt Bad case can change that. This is deliberate: the user chose (2026-11-26) to keep gate 4 strict. Never loosen a Bad case to open a window; rebuild it only for a reason that has nothing to do with the result, and log it.

**Changing a model after its report:**
- Only the Bad case changed: `python3 tools/update_report.py <T> "<what changed>" "<new Bad case>"` writes a dated update report from the engine and refuses if any other scenario's price changed.
- No scenario changed (for example, an ethics hold restated): `python3 tools/update_report.py <T> "<what changed>" --section <file.md>`. It copies every scenario row and adds your section (e.g. "## 6. Ethics check (updated)") after Position.
- The update report always carries the engine's buy window. It never overwrites: a second update on the same day is `report-<date>b.md`, and it updates the first.
- Then update the name's `watchlist/master.csv` row (research, date, next step); `check_coverage.py` fails if it is stale.
- Then `python3 tools/sync_watchlist.py` rewrites the watchlist row and the calendar's "our view", and `tools/csvrow.py` adds a scorecard row that supersedes the old one.

**Re-running a name that already has a report** (e.g. "value NMIH again, no mistakes"):
1. Audit the previous report and `sources.md` against this skill as it stands today, item by item:
   - 5-year price history in contiguous, recorded windows;
   - tangible book with intangibles from the latest 10-Q;
   - dividends from the consolidated cash flow statement;
   - all seven ethics searches, each with date and expiry;
   - an event basis that gives the date written;
   - the earnings score;
   - the buy window stated.
   Every miss is a finding.
2. Re-pull anything older than the latest filing or close. Log every input change in "Changes after the first run" (data fixes too).
3. Write a full new report. Its subtitle says which report it replaces, and it carries a **correction** paragraph for anything the old report said that was wrong.
4. Add a scorecard row that supersedes the old prediction. Update the `master.csv` row, run `sync_watchlist.py`, and run the checks.
5. **Then look for the same mistake in every other covered name.** NMIH's errors were in 9 other reports.

## 5. Write the report
Use `templates/company-report.md` (v2.1, 2026-12-02: executive verdict with FMV_0, section 3 Monte Carlo, section 5 Inside Management's Mind with Filed Facts kept apart from labelled Behavioral Inferences). For a v2.1 model add `historical_trough`, `fmv_config` and `mc_config` to `model.json` (SBC is the worked example) and run `python3 terminal.py value <T> --mc --pdf`:
- Plain words. Bad case first.
- Copy the engine's numbers, gates and warnings exactly; no number in the text that the engine run didn't produce or `sources.md` doesn't hold.
- **Never write "it becomes a buy at <buy-below>" or "buy up to X% at ≤ <buy-below> once every gate passes".** The price at which a name becomes a buy is the engine's buy window, and it is often none: below buy-below the Bad case can be a smaller fall than the real drawdown. Quote the engine's "Buy window" line in the report: its range, or that no price passes (with the Bad case's fall at buy-below, which the engine prints). `check_coverage.py` fails a latest report that doesn't state it. (NMIH's 2026-11-25 report said "a buy at $32.89"; AII, SEIC and SLDE said "buy ... at ≤ buy-below once every gate passes"; every window was empty.)
- **Every computed number comes from the engine or `sources.md`.** The tracer matches whole-number percents loosely, so a figure worked out in your head can pass by coincidence (NMIH's "−32%" did, before the engine printed it). If you compute it, write the computation into `sources.md`.
- Mark every estimate and every `MISSING` item.
- **Then run `python3 tools/check_report.py coverage/<TICKER>`.** Each UNTRACED number is either wrong (fix it) or computed in your head (write the computation into `sources.md`). Repeat until it reports 0. A pass means a matching number exists in the sources; it doesn't prove it's the right one, so still re-read the headline numbers.

## 6. Finish
- **Append event rows with `python3 tools/csvrow.py <file> '<row>'`** (keeps `\r\n`, checks the column count).
- **`events/calendar.csv`:** add the event (columns `date,ticker,event,market_expects,our_view,source,added`). The file uses Windows line endings (`\r\n`): keep them. If the event is more than 30 days out, `market_expects` says `measure implied move by <event date − 30 days>` so the scanner picks it up. Fill `our_view` with `python3 tools/sync_watchlist.py` ("<rating>, buy below <x> (coverage/<T>/<report>)"); `check_coverage.py` fails if it goes stale.
- **`events/scorecard.csv`:** add the prediction (scenario prices and chances). Never edit an existing row: a correction is a new row, with the old one marked superseded.
- **`portfolio/watchlist.md`:** update the row, or move the name out of the candidates section.
- **`watchlist/compounder_scores.csv`:** score the name with `python3 tools/compounder.py add <TICKER> --date <today> --roiic … --fcf … --moat … --owner … --variant … --kill "…; …" --source coverage/<TICKER>/report-<date>.md` (the tool computes the total and tier; the five criteria are in `watchlist/DAILY_ROUTINE.md`, North Star). Each subscore needs evidence cited in the report; if any can't be scored from primary sources, leave the name `Unscored`, never guess. The kill switches are the report's 2–3 quantitative "what would prove us wrong" items. The score never changes the engine's decision.
- **PDF, when asked:** `python3 tools/report_pdf.py coverage/<TICKER>` renders the latest report (after the checks pass) and writes the PDF next to it; commit it with the report. Edit the markdown, never the PDF.
- **Commit** the model, CSVs, sources and report together. Run `python3 -m unittest discover tests`, `python3 tools/check_report.py coverage/<TICKER>` and `python3 tools/check_coverage.py` first; all must be clean. A first-pass model with no report needs `_note` starting "FIRST PASS" and a `hold_reason`.
- **Tell the user:**
  - the engine's rating and its failed gates;
  - price vs buy-below, and the buy window (or that there is none);
  - the scenario table;
  - the 20%-lower-multiples result;
  - the event date with its basis, and the implied move;
  - the size limit;
  - the weakest data point;
  - any question only the user can settle (an unclassified ethics finding, a judgment call), asked plainly.
- **Lessons:** if the run taught something, add a dated entry to `../docs/lessons-learned.md` and update this skill.
