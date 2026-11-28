# Connector playbook: most signal per call

*Created 2026-11-28. A reference for `watchlist/DAILY_ROUTINE.md` steps 4, 5 and 7. Every endpoint below was checked on our plan on 2026-11-28 (New York 2026-11-27 evening), and each check is logged in `../logs/2026-11-27/connectors.md`. Plans change: before relying on an endpoint, run `search_endpoints` again, and treat `NOT_ENTITLED` as "not on our plan". It never means "no data". Research only.*

## Rules for every call
- **Confirm first.** Massive: `search_endpoints(query=...)` or `search_endpoints(path=...)` before using any path not listed here. Record the path and the result in that day's `logs/<date>/connectors.md`.
- **Share classes:** query Massive with a dot (`BRK.B`); write files with the `master.csv` symbol (dash).
- **Workspace:** one `store_as` workspace handle for the whole run. It is SQLite with a 64 MB cap, so `DROP TABLE <name>` in `query_data` once a large table (grouped bar, Form 4 screen) has been read.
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

### Not on our plan (NOT_ENTITLED on 2026-11-28)
| Endpoint | Path |
|---|---|
| Historical Greeks & IV | `GET /options/v1/analytics` |
| Open Interest by Underlying | `GET /options/v1/open-interest/underlying` (by contract, `/options/v1/open-interest`, not yet tested: one `limit=1` call before use) |
| Unusual Options Trades | `GET /options/v1/unusual-trades` |
| Options chain snapshot, earnings calendar | as rule 20 (since 2026-11-24) |

**Until the plan changes, catalyst options work stays on rule 20's method:** contract reference (`/v3/reference/options/contracts`) plus daily option bars (`/v2/aggs/ticker/O:.../range/1/day/...`), then `python3 tools/implied_move.py` (no network; it calls `engine/earnings.py implied_move` and applies the stale-leg, parity, event-variance and A–D grading steps). The IV ramp, OI strike clusters and unusual-sweep direction **can't be measured on this plan**. Write "not on plan", never a guess. If a run finds these entitled (`search_endpoints`, then one `limit=1` call), log it and use the section below.

## Recipes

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
- **Lens B, cluster buying (one call):** `filings/vX/form-4?transaction_code=P&filing_date.gte=<2-4 weeks back>&limit=250`, stored as a table. Then `query_data` groups by ticker: `COUNT(DISTINCT owner_cik) >= 2` and summed `transaction_value`. Pair the result with MetricDuck `screen_filing_signals` over the same window (e.g. `earnings_guidance_raised_8k`, `transcript_guidance_raised`, `earnings_margin_expanded`). A name counts only when both fire. Then apply the floors and exclusions, then `discovery_log.csv`. `DROP TABLE` afterwards.

### Step 4: EVENT IN N DAYS (e.g. HALO 2026-11-30 UK trial, KURA 2026-12-12 ASH, est.)
1. Implied move (on plan): rule 20's method above, through `python3 tools/implied_move.py`, which records the trade date and volume of every leg and grades the data A–D.
2. IV ramp vs the 90-day baseline, OI strike clustering, unusual sweeps: **not on our plan** (above). Write "not on plan (NOT_ENTITLED 2026-11-28)".
3. Where the event will show in filings: the 8-K sweep with `clinical_trial_results`, `regulatory_decision` and `material_litigation`, from the event date on.
4. Name whose value hangs on one event: size at most 2% (rule in `../CLAUDE.md`), whatever the options say.

### Step 7: weekly calibration
`python3 tools/calibration_audit.py` (no calls). Its hit-rate section compares realized moves with implied moves only where `events/calendar.csv` recorded one. A `MISSING` implied move shows as n/a.
