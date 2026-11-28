# Connector playbook: most signal per call

*Created 2026-11-28. A reference for `watchlist/DAILY_ROUTINE.md` steps 4, 5 and 7. Every endpoint below was checked on our plan on 2026-11-28 (New York 2026-11-27 evening), and each check is logged in `../logs/2026-11-27/connectors.md`. Plans change: before relying on an endpoint, run `search_endpoints` again, and treat `NOT_ENTITLED` as "not on our plan". It never means "no data". Research only.*

## Rules for every call
- **Confirm first.** Massive: `search_endpoints(query=...)` or `search_endpoints(path=...)` before using any path not listed here. Record the path and the result in that day's `logs/<date>/connectors.md`.
- **Share classes:** query Massive with a dot (`BRK.B`); write files with the `master.csv` symbol (dash).
- **Workspace:** one `store_as` workspace handle for the whole run. It is SQLite; on 2026-11-28 it reported **32.0 MB compressed / 250 MB uncompressed** as its cap (older notes said 64 MB). `query_data(action="drop_table", table=<name>)` once a large table (grouped bar, Form 4 screen) has been read.
- **Rate:** about 5 Massive calls a minute (rule 20). Batch, then wait.
- **Quote, don't infer:** an AI-tagged category or a MetricDuck signal is a lead, not a fact. Read the `supporting_text` or the filing section before classifying anything Thesis-Breaking.

## MetricDuck: the verified 20-tool set
On 2026-11-28 the connector had exactly these 20 tools: `compare_companies`, `compare_earnings_calls`, `get_company_events`, `get_company_overview`, `get_earnings`, `get_earnings_reports`, `get_filing_index`, `get_filing_section`, `get_financials`, `get_ir_documents`, `get_metric_history`, `get_metric_lineage`, `get_stock_price`, `get_xbrl_facts`, `list_filings`, `list_recent_filings`, `screen_companies`, `screen_filing_signals`, `search_companies`, `search_sec_filings`. **There is no `get_guidance_vs_actual`.** Guidance accuracy comes from the pipeline below.

### Earnings and management-audit pipeline (North Star 4; EVENT PASSED)
| Step | Call | Gives |
|---|---|---|
| 1 | `get_earnings_reports(ticker, limit=8)` | Per-period index: 8-K release, transcript (prepared remarks / Q&A links), 10-Q/10-K, IR deck, webcast. Shows what exists before anything is pulled. |
| 2 | `get_filing_index(ticker, lens="management_outlook", vantage_date=<day before the event>)` | Tone, tone change, forward guidance and **guidance accuracy** as known before the event. Run it again without `vantage_date` for after the event. |
| 3a | `compare_earnings_calls(ticker, n_quarters=8, dimensions=["guidance","hedges","qa"])` | Guidance deltas by metric, Q&A deflection, concerns retained, forward commitments, across up to 8 calls |
| 3b | `get_ir_documents(ticker, fiscal_year=, fiscal_period=, query="<KPI>")` | Slide-deck KPIs and guidance that aren't in the 8-K or XBRL |
| 3c | `get_filing_section(ticker, "<section>", accession_number=...)` | Footnotes, segments (`table_segment_reporting`), the 8-K release (`earnings_press_release`, query `outlook`) |
| 4 | `compare_companies(ticker, custom_peers="A,B,C")` | About 70 curated metrics against peers in one call (stock pay isn't in it: `get_metric_history(…,"stock_comp")`, rule 19) |
| 5 | `screen_companies` / `screen_filing_signals` / `search_sec_filings` | Universe screens and full-text search (discovery, below) |

A prior quarter's guidance and actuals are in that quarter's earnings 8-K: `list_filings(ticker, form_subtype="8-K-earnings")`, then `get_filing_section(..., "earnings_press_release", accession_number=...)`. Transcripts are management's claims, and machine transcripts can mishear numbers.

## Massive: the November 2026 endpoints

### On our plan (checked 2026-11-28)
| Endpoint | Path | Use |
|---|---|---|
| Material Event Disclosures (8-K), AI-tagged | `GET /stocks/filings/8-K/vX/disclosures` (params `tickers`, `tertiary_category`, `filing_date`, `.any_of` / `.gte` variants, `limit`) | Step 4 daily 8-K sweep |
| Disclosure taxonomy | `GET /stocks/taxonomies/vX/disclosures` | The category names (filter only on `tertiary_category`) |
| 8-K text | `GET /stocks/filings/8-K/vX/text` | Item text when `supporting_text` isn't enough (catalog-listed; first use: confirm and log) |
| Insider Holdings | `GET /stocks/insiders/vX/holdings` (`tickers`) | Each insider's current shares and `ownership_pct`, roles, officer title |
| Insider Trading Activity | `GET /stocks/insiders/vX/activity` (`tickers`, `transaction_date`) | Daily aggregate: purchase / sale counts, purchaser count, net shares and value, planned (10b5-1) value |
| Insider Transactions (Form 4) | `GET /stocks/filings/vX/form-4` (`tickers`, `transaction_code`, `filing_date`) | Single trades. US-wide open-market buys: `transaction_code=P`, `filing_date.gte=<date>`, no `tickers` (checked 2026-11-28) |
| Form 3 / Form 5 | `/stocks/filings/vX/form-3`, `/stocks/filings/vX/form-5` | Initial ownership, annual statements (catalog-listed; first use: confirm and log) |
| Built-in functions | `apply` on `call_api`: `bs_delta`, `bs_vega`, `bs_gamma`, `bs_theta`, `bs_price`, `sharpe_ratio`, `sortino_ratio` | Computed locally on returned rows |

| Daily Market Summary (grouped bars) | `GET /v2/aggs/grouped/locale/us/market/stocks/{date}` | Step 2 closes; step 2b pulse; Facet H radar. Reply fields `T, c, h, l, n, o, otc, t, v, vw` (no previous close). **Stored** columns are `T, v, vw, o, c, h, l, t_2, n`: `t` becomes `t_2` (SQLite names are case-insensitive) and `otc` is absent. 2026-11-27: 12,468 rows, 535.4 KB compressed (checked 2026-11-28) |

### Federal Reserve Economy endpoints (on our plan; checked 2026-11-28, `../logs/2026-11-27/connectors.md`)
Each confirmed with `search_endpoints(market="Economy")`, then one `limit=2`, `sort=date.desc` call. All five returned data; none was `NOT_ENTITLED`. Params on all five: `date` (with `.gt/.gte/.lt/.lte`, and `.any_of` except funding), `limit`, `sort`.

| Endpoint | Path | Fields returned (exact) | Seen on 2026-11-28 |
|---|---|---|---|
| Treasury Yields | `/fed/v1/treasury-yields` | `date, yield_1_month, yield_3_month, yield_1_year, yield_2_year, yield_5_year, yield_10_year, yield_30_year` | daily; latest 2026-11-25 (10Y 4.85, 2Y 4.61, 3M 4.34) |
| Inflation | `/fed/v1/inflation` | `date, cpi, cpi_core, pce, pce_core, pce_spending` (+ `cpi_year_over_year` only on rows up to 2025-04) | monthly, rows dated the 1st; latest 2026-10-01; 2025-10-01 has no `cpi`/`cpi_core` |
| Inflation Expectations | `/fed/v1/inflation-expectations` | `date, model_1_year, model_5_year, model_10_year, model_30_year, market_5_year, market_10_year, forward_years_5_to_10` | monthly; the `market_*` and `forward_*` fields blank on 2026-11-01 |
| Labor Market | `/fed/v1/labor-market` | `date, unemployment_rate, labor_force_participation_rate, avg_hourly_earnings, job_openings` | monthly; `job_openings` blank on 2026-10-01; 2025-10-01 has no unemployment rate |
| Funding Conditions | `/fed/v1/funding-conditions` | up to 21 fields: `effective_fed_funds_rate, interest_on_reserve_balances, fed_funds_target_upper, fed_funds_target_lower, secured_overnight_financing_rate, sofr_volume, sofr_25th_percentile, sofr_75th_percentile, overnight_bank_funding_rate, obfr_volume, obfr_25th_percentile, obfr_75th_percentile, effective_fed_funds_volume, tri_party_general_collateral_rate, tri_party_general_collateral_volume, tgcr_25th_percentile, tgcr_75th_percentile, fed_overnight_reverse_repo_treasury_amount, fed_overnight_repo_treasury_amount, nonfinancial_commercial_paper_90d_rate, financial_commercial_paper_90d_rate` | daily; IORB is posted for days **after** the market date (2026-11-29, -30); SOFR and CP absent on Thanksgiving week rows; CP has source gaps |

**Two reply behaviours the parser relies on:** (1) a column empty on every returned row is **dropped** from the CSV, so every field is optional; (2) rows can be dated after the market date, so `tools/macro_regime.py` never uses a row after its as-of date. Save replies only with `python3 tools/macro_regime.py record <endpoint> <file>` (append-only CRLF ledger `macro/snapshots.csv`; a repeated value is skipped, a revision is appended and wins).

### Not on our plan (NOT_ENTITLED on 2026-11-28)
| Endpoint | Path |
|---|---|
| Historical Greeks & IV | `GET /options/v1/analytics` |
| Open Interest by Underlying | `GET /options/v1/open-interest/underlying` (by contract, `/options/v1/open-interest`, not yet tested: one `limit=1` call before use) |
| Unusual Options Trades | `GET /options/v1/unusual-trades` |
| Options chain snapshot, earnings calendar | as rule 20 (since 2026-11-24) |
| Index bars, e.g. spot VIX | `GET /v2/aggs/ticker/I:VIX/range/1/day/...` (`NOT_ENTITLED` 2026-11-28; the path exists under `market="Indices"`). The regime's VIX stays the dated archive value in `../../data/history/`; write "not on plan" for a live level, never a proxy |

**Until the plan changes, catalyst options work stays on rule 20's method:** contract reference (`/v3/reference/options/contracts`) plus daily option bars (`/v2/aggs/ticker/O:.../range/1/day/...`), then `python3 tools/implied_move.py` (no network; it calls `engine/earnings.py implied_move` and applies the stale-leg, parity, event-variance and A–D grading steps). The IV ramp, OI strike clusters and unusual-sweep direction **can't be measured on this plan**. Write "not on plan", never a guess. If a run finds these entitled (`search_endpoints`, then one `limit=1` call), log it and use the section below.

## Recipes

### Cheap data shapes (learned 2026-11-28, watchlist expansion blitz)
- **Many metrics for many names in one call:** `screen_companies(tickers=[...up to 50], filters=[permissive filters, one per metric wanted])` returns one compact row per ticker (FCF, growth, margins, ROE, P/B, payout ratio...). A filter on a metric some rows lack drops those rows ("no value for N"): group tickers by type (financials, REITs, operating companies).
- **Verbose replies:** `get_metric_history` repeats long source URLs (about 2-5k tokens even for one row) and an 18-month `get_stock_price` window is about 10k tokens. Use the ticker screen first; pull full price windows only for a name being valued (rule 59).
- **Massive 2-year daily bars roll with the calendar:** on 2026-11-28 `/v2/aggs/ticker/{T}/range/1/day/2024-11-27/2026-11-27` returned 500 rows from 2024-11-29. Summarize in SQL (count, last close, 20-day mean of v*vw, running-max drawdown, sum of closes as a checksum) instead of reading rows.
- **Last year's results date:** Massive 8-K Disclosures with `tertiary_category=quarterly_earnings` for 2026-01-10..2026-03-20 returned EMPTY on 2026-11-28. MetricDuck `get_company_events(ticker)` lists 8-K Item 2.02 dates when the IR calendar is not harvested; use the same release + 52 weeks (est.).
- **Closes for new watchlist rows:** one grouped-bar call (`/v2/aggs/grouped/locale/us/market/stocks/<date>`, columns `T, v, vw, o, c, h, l, t_2, n`), one `SELECT T, c, ROUND(v*vw/1e6,2) ... WHERE T IN (...)`, cross-checked against each name's own last daily bar, then drop the table.

### Step 4: daily AI-tagged 8-K sweep (even on flat-price days)
1. One call for the watchlist: `call_api("/stocks/filings/8-K/vX/disclosures", params={"tickers.any_of": "<RATED, FIRST_PASS, NOT_ENOUGH_EVIDENCE and CANDIDATE tickers, dots for classes>", "filing_date.gte": "<SEC watermark date>", "limit": 250})`. Page with the returned cursor.
2. Flag these `tertiary_category` values as possible thesis-breakers:
   - guidance: `guidance_issuance_or_update`, `guidance_withdrawal`;
   - executive leadership (the secondary category `executive_leadership`; filter on its tertiaries): `ceo_departure`, `cfo_departure`, `executive_officer_departure`, `ceo_appointment`, `cfo_appointment`;
   - charges: `material_charge_or_gain`, `goodwill_impairment`, `asset_impairment`;
   - integrity: `financial_restatement`, `accounting_error_correction`, `internal_control_weakness`, `auditor_resignation`, `auditor_dismissal`, `going_concern`;
   - risk: `cybersecurity_incident`, `regulatory_investigation`, `material_litigation`, `covenant_violation`, `payment_default`;
   - biotech: `clinical_trial_results`, `regulatory_decision`.
3. Deduplicate by `accession_number` against the SEC watermark and each name's `sources.md` (as the MetricDuck sweep does). Read `supporting_text`. Classify each item Thesis-Confirming, Thesis-Breaking or Noise with a one-line reason. A Thesis-Breaking item, or one near a Kill Switch, is Tier 1.

### Step 4 and 5: insider conviction
- **Deep dive (Tier 1 or 3):** `insiders/vX/holdings?tickers=<T>` gives each officer's and director's `ownership_pct` and `shares_owned`. It feeds `owner_alignment_15` in `compounder_scores.csv` and is cited by accession or date.
- **Per name:** `insiders/vX/activity?tickers=<T>&transaction_date.gte=<90 days back>`. Count open-market purchases (`purchase_count`, `purchaser_count`), not sales under a plan (`planned_sale_value`), grants or option exercises.
- **US-wide run (2026-11-28, Facet H):** one call, `transaction_code=P`, filing dates 2026-09-01..2026-11-27, `limit=10000`, returned 8,376 rows (1.5 MB compressed, 9.1 MB uncompressed: fits the workspace). Filter in SQL to officers or directors, not under a 10b5-1 plan, price ≥ $3, ≥ 2 distinct buyers and ≥ $250k; 40 clusters (`../screens/2026-11-27-discrepancy-sweep/form4-clusters.csv`). Strip the `["..."]` brackets from `tickers` before grouping; a row with no ticker (the top "cluster", WILSON BANK HOLDING CO, 106 buyers, has none) is not a listed name to screen. Screen the exclusions before reading further: two of the 40 (UPBD, a rent-to-own and lease-to-own lender, and RM, a consumer installment lender) need the predatory-lending check before any work.
- **Lens B, cluster buying (one call):** `filings/vX/form-4?transaction_code=P&filing_date.gte=<2-4 weeks back>&limit=250`, stored as a table. Then `query_data` groups by ticker: `COUNT(DISTINCT owner_cik) >= 2` and summed `transaction_value`. Pair the result with MetricDuck `screen_filing_signals` over the same window (e.g. `earnings_guidance_raised_8k`, `transcript_guidance_raised`, `earnings_margin_expanded`). A name counts only when both fire. Then apply the floors and exclusions, then `discovery_log.csv`. `DROP TABLE` afterwards.

### Step 4: EVENT IN N DAYS (e.g. HALO 2026-11-30 UK trial, KURA 2026-12-12 ASH, est.)
1. Implied move (on plan): rule 20's method above, through `python3 tools/implied_move.py`, which records the trade date and volume of every leg and grades the data A–D. Worked example (2026-11-28): KURA, one `options/contracts` call (expiries bracketing the event, strikes ±30% of spot) returned only the 2026-12-18 monthly, so the straddle on the strike nearest spot (8) is an **upper bound** on the event move (it also prices 6 more sessions); two option daily-bar calls gave a call that traded on 2026-11-27 and a put last traded 2026-11-24 (stale leg, delta-adjusted): ±17.7%, grade B. Files: `../screens/2026-11-27-kura-implied-move/`.
2. IV ramp vs the 90-day baseline, OI strike clustering, unusual sweeps: **not on our plan** (above). Write "not on plan (NOT_ENTITLED 2026-11-28)".
3. Where the event will show in filings: the 8-K sweep with `clinical_trial_results`, `regulatory_decision` and `material_litigation`, from the event date on.
4. Name whose value hangs on one event: size at most 2% (rule in `../CLAUDE.md`), whatever the options say.

### Step 1b: macro snapshot (weekly, and on Fed / CPI / jobs release days)
1. Five calls, one per Economy endpoint above, `sort=date.desc`. Small limits cover the regime maths: treasury-yields `limit=2` plus one `date.lte=<a year back>` `limit=1` (the 12-month change); inflation `limit=25` (YoY and its 12-month change); labor-market `limit=15` (Sahm rule); inflation-expectations and funding-conditions `limit=2` (add `date.lte=<market date>` for funding so the future-dated IORB rows don't crowd out SOFR and CP).
2. Save each reply text to a file and `record` it (above). Then `python3 tools/macro_regime.py` (no calls).

### Step 2b: daily market pulse (1 extra call) and the cross-asset tape (0 extra calls)
After step 2's `grouped` table, store the previous session as `grouped_prev`, run the two queries from `python3 tools/dislocation_sql.py pulse`, then drop both tables. Before dropping `grouped`, select the 22 tape ETFs:

```sql
SELECT '<date>' AS date, T AS ticker, c AS close, ROUND(v*vw/1e6, 2) AS day_value_mn,
       'Massive grouped daily bar <date>' AS source
FROM grouped WHERE T IN ('SPY','QQQ','IWM','HYG','LQD','IEF','TLT','USO','GLD','UUP','XLK','XLC','XLV','XBI',
                         'XLF','XLI','XLY','XLP','XLB','XLE','XLU','XLRE') ORDER BY T
```

Save the reply as a CSV and run `python3 tools/macro_regime.py tape <file>` (idempotent; a conflicting close is refused). Seeded 2026-11-28 with 2026-11-25 and 2026-11-27 (44 rows). Then `python3 tools/update_bars.py` (step 2c) appends SPY and the valued names to `watchlist/bars_2y/`. Checked live on 2026-11-28 (2026-11-27 vs 2026-11-25): 5,118 liquid names, 51 down ≥ 8%, 204 up ≥ 8%, median +1.23%; extreme air-pockets with a liquid baseline: none.

### Facet H: full-market anomaly radar (weekly)
`python3 tools/dislocation_sql.py budget --tables 21` first (21 grouped bars ≈ 11 MB compressed), then store today plus the last 20 sessions (`g_<date>` tables, about 4 minutes at 5 calls a minute), run `python3 tools/dislocation_sql.py full --today g_<today> --history g_<prev>,...` (newest first), and intersect the hits with one US-wide Form 4 call (`transaction_code=P`), the 8-K Disclosures sweep and MetricDuck `screen_filing_signals`. Drop every table afterwards. Hits are leads: a name counts only once its cause is cited.

### Step 7: weekly calibration
`python3 tools/calibration_audit.py` (no calls). Its hit-rate section compares realized moves with implied moves only where `events/calendar.csv` recorded one. A `MISSING` implied move shows as n/a. Sections 5–8 add the macro regime, the asymmetry matrix, the base-rate findings and the portfolio stress, all offline.
