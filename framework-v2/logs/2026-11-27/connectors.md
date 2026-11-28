# Connector check 2026-11-27 (21:42 New York)

| # | Call | Result |
|---|---|---|
| 1 | MetricDuck `get_stock_price("MSFT")` | ✅ 2026-11-25 close $489.99 (Friday's close not yet loaded) |
| 2 | MetricDuck `get_financials("MSFT", cashflow, 1y)` | ✅ FY2026 cash flow with filing links |
| 3 | Massive `/v2/aggs/ticker/MSFT/prev` | ✅ 2026-11-27 bar, close 492.85 |
| 4 | Web search "MSFT investor relations" | ✅ |

The lowercase `metricduck` server failed to connect (proxy 403). The `MetricDuck` server works, and every call used it.

## Endpoint entitlement check (2026-11-28 UTC, New York 2026-11-27 evening; for `tools/connector_playbook.md`)

Each path confirmed with Massive `search_endpoints`, then one small call (`limit` 2).

| Endpoint | Path | Result |
|---|---|---|
| 8-K Disclosures | `/stocks/filings/8-K/vX/disclosures?tickers=HALO` | ✅ 2 rows (HALO Q3 results 8-K 0001159036-26-000143; director appointment 0001159036-26-000128) |
| 8-K disclosure taxonomy | `/stocks/taxonomies/vX/disclosures` | ✅ full taxonomy; `executive_leadership` is a secondary category, filter on its tertiaries |
| Insider Trading Activity | `/stocks/insiders/vX/activity?tickers=HALO` | first call HTTP 504 (upstream timeout); retry ✅ 2 rows |
| Insider Holdings | `/stocks/insiders/vX/holdings?tickers=HALO` | ✅ 2 rows |
| Form 4, US-wide open-market buys | `/stocks/filings/vX/form-4?transaction_code=P&filing_date.gte=2026-11-20` | ✅ 2 rows |
| Historical Greeks & IV | `/options/v1/analytics?underlying_ticker=KURA` | ❌ NOT_ENTITLED |
| Open Interest by Underlying | `/options/v1/open-interest/underlying?underlying_ticker=KURA` | ❌ NOT_ENTITLED |
| Unusual Options Trades | `/options/v1/unusual-trades` | ❌ NOT_ENTITLED |

MetricDuck tool list (ToolSearch): 20 tools, no `get_guidance_vs_actual` (see `tools/connector_playbook.md`).

## Federal Reserve Economy endpoints (2026-11-28 UTC, New York 2026-11-27 evening; for `tools/macro_regime.py`)

Each path confirmed with Massive `search_endpoints(query=..., market="Economy")` first (all five returned), then one small read-only call (`limit=2`, `sort=date.desc`). All five are **on our plan** (no `NOT_ENTITLED`). The raw replies were transcribed exactly into `macro/snapshots.csv` with `python3 tools/macro_regime.py record`.

| Endpoint | Path | Result | Fields returned (exact names) |
|---|---|---|---|
| Treasury Yields | `/fed/v1/treasury-yields` | ✅ 2 rows (2026-11-25, 2026-11-24) | `date, yield_1_month, yield_3_month, yield_1_year, yield_2_year, yield_5_year, yield_10_year, yield_30_year` |
| Inflation | `/fed/v1/inflation` | ✅ 2 rows (2026-10-01, 2026-09-01) | `date, cpi, cpi_core, pce, pce_core, pce_spending`; a `cpi_year_over_year` column appears only on rows up to 2025-04-01 |
| Inflation Expectations | `/fed/v1/inflation-expectations` | ✅ 2 rows (2026-11-01, 2026-10-01) | `date, model_1_year, model_5_year, model_10_year, model_30_year, market_5_year, market_10_year, forward_years_5_to_10`; the three `market_*`/`forward_*` fields are blank on 2026-11-01 |
| Labor Market | `/fed/v1/labor-market` | ✅ 2 rows (2026-10-01, 2026-09-01) | `date, unemployment_rate, labor_force_participation_rate, avg_hourly_earnings, job_openings`; `job_openings` blank on 2026-10-01 |
| Funding Conditions | `/fed/v1/funding-conditions` | ✅ 2 rows, but dated **2026-11-30 and 2026-11-29** (after the market date) with only `interest_on_reserve_balances` | see below |

**How the replies behave (checked, not assumed):**
- **A column that is empty on every returned row is dropped from the CSV reply.** The first funding call (future-dated rows) returned only `interest_on_reserve_balances`. A second call with `date.lte=2026-11-27` returned `interest_on_reserve_balances, fed_funds_target_upper, fed_funds_target_lower, fed_overnight_reverse_repo_treasury_amount, fed_overnight_repo_treasury_amount, effective_fed_funds_rate` (Thanksgiving week: no SOFR or CP). A third call with `date.lte=2026-11-24` returned all 21 documented fields: `effective_fed_funds_rate, interest_on_reserve_balances, fed_funds_target_upper, fed_funds_target_lower, secured_overnight_financing_rate, sofr_volume, sofr_25th_percentile, sofr_75th_percentile, overnight_bank_funding_rate, obfr_volume, obfr_25th_percentile, obfr_75th_percentile, effective_fed_funds_volume, tri_party_general_collateral_rate, tri_party_general_collateral_volume, tgcr_25th_percentile, tgcr_75th_percentile, fed_overnight_reverse_repo_treasury_amount, fed_overnight_repo_treasury_amount, nonfinancial_commercial_paper_90d_rate, financial_commercial_paper_90d_rate`. The parser therefore treats every field as optional.
- **Rows can be dated after the market date** (IORB is posted every calendar day in advance). `macro_regime.py` never uses a row dated after the as-of date.
- **Commercial paper has source gaps:** on 2026-11-24 the financial 90-day CP rate was blank, on 2026-11-23 the nonfinancial one was.
- **Missing months:** 2025-10-01 has no `cpi`, `cpi_core`, `unemployment_rate` or `labor_force_participation_rate` (cause not checked here; `data/history/cpi_us_monthly.csv` lacks 2025-10 too). Year-over-year inflation uses the latest month whose year-ago month exists.
- **Series basis:** Massive `cpi` 2025-09-01 is 324.245; `data/history/cpi_us_monthly.csv` (BLS CPI-U NSA) has 324.8. They are different series (Massive's looks seasonally adjusted: not confirmed). `macro_regime.py` never mixes them in one ratio: YoY is computed within one series.

**History pulled for the regime maths (read-only, small):** `/fed/v1/inflation` `limit=25` (2024-10-01 to 2026-10-01: YoY and its 12-month change), `/fed/v1/labor-market` `limit=15` (2025-08-01 to 2026-10-01: Sahm rule), `/fed/v1/treasury-yields` `limit=1, date.lte=2025-11-25` (the 10-year a year earlier: 4.01).

## Grouped daily bars in the workspace (2026-11-28 UTC; for `tools/dislocation_sql.py`)

| Call | Result |
|---|---|
| `call_api("/v2/aggs/grouped/locale/us/market/stocks/2026-11-27", store_as="grouped")` | ✅ 12,468 rows; stored columns `T, v, vw, o, c, h, l, t_2, n` (`t` renamed `t_2` because `T` exists; no `otc`); 535.4 KB compressed, 1.1 MB uncompressed; the workspace reported its cap as **32.0 MB compressed / 250 MB uncompressed** |
| `call_api(".../stocks/2026-11-25", store_as="grouped_prev")` (2026-11-26 was a holiday) | ✅ 12,636 rows, same columns |
| `query_data` breadth (SQL from `tools/dislocation_sql.py pulse`) | ✅ 5,118 liquid names; 51 down ≥ 8%; 204 up ≥ 8%; median +1.23% (2026-11-27 was a half-day session) |
| `query_data` extreme air-pocket (first version) | 1 row: a symbol at −28.9% on 113.65x a previous session of about $10k: a thin-baseline artifact. Fixed: the baseline must clear the $1M floor too. Re-run: none at −15%/3x; at the standard −8%/2x, COHQ −28.6% on 2.53x ($6.71M) and ALVO −12.4% on 3.22x ($10.13M): leads only, causes not checked, not covered names |
| `query_data(action="drop_table")` for both | ✅ dropped |

`search_endpoints(path="/v2/aggs/grouped/...")`: reply fields `T, c, h, l, n, o, otc, t, v, vw`. There is no previous close, so a one-day move needs the previous session's table (one call).

## Live activation calls (2026-11-28 UTC 04:38–05:04; market date 2026-11-27)

**Massive: 25 `call_api` calls in 5 batches of 5** (each batch at least 55 seconds after the previous one ended; every raw pull saved to disk before the next batch; every table dropped). One workspace for the run; no table was left behind.

| Batch (UTC) | Calls | Result |
|---|---|---|
| 1 (04:38:35–04:39:25) | grouped bar 2026-11-27 (`grouped`), grouped bar 2026-11-25 (`grouped_prev`), `/v2/aggs/ticker/I:VIX/range/1/day/2026-11-20/2026-11-27`, SPY and ACGL 2-year daily bars (`/v2/aggs/ticker/{T}/range/1/day/2024-11-27/2026-11-27`, `adjusted=true`, `sort=asc`) | grouped 12,468 rows and 12,636 rows (columns `T, v, vw, o, c, h, l, t_2, n`); the 22 tape ETFs selected from both (44 rows, written to `macro/market_tape.csv`); **I:VIX: `NOT_ENTITLED`** (not on our plan; nothing recorded); SPY 501 rows, ACGL 501 rows |
| 2 (04:42:38–04:42:43) | AII, AX, EVER, HCI, MIAX 2-year daily bars | AII 392 rows (listed 2025-05-08), MIAX 325 (listed 2025-08-14), the rest 501 |
| 3 (04:46:24–04:46:31) | MSFT, NMIH, RELY, SEIC, SLDE 2-year daily bars | SLDE 364 rows (listed 2025-06-18), the rest 501 |
| 4 (04:48:47–04:49:25) | TROW 2-year bars; EIKN bars 2026-10-01..2026-11-27; `/v3/reference/options/contracts` (KURA, expiries 2026-12-04..2026-12-24, strikes 6–11); daily bars for `O:KURA261218C00008000` and `O:KURA261218P00008000` | TROW 501; EIKN 41 rows (20-day average trading $2.661M, 2026-10-30..2026-11-27); KURA: 12 contracts, **all expire 2026-12-18** (no weekly before the event); call last traded 2026-11-27 (close 0.80, volume 101), put 2026-11-24 (close 0.70, volume 5) |
| 5 (04:50:43–04:54:45) | `/stocks/filings/vX/form-4` (`transaction_code=P`, filing dates 2026-09-01..2026-11-27, no tickers); `/stocks/filings/8-K/vX/disclosures` (`tickers.any_of=COHQ,ALVO,JKHY,FOXA,MTDR`, from 2026-08-01); JKHY, MTDR, AOS 2-year bars | Form 4: 8,376 rows (1.5 MB compressed), top 40 clusters in `screens/2026-11-27-discrepancy-sweep/form4-clusters.csv`; 8-K: 44 rows; JKHY, MTDR, AOS 501 rows each |

**How the bars were moved without pasting 6,000 closes:** each name's closes were joined to SPY's trading-day rank in SQL and returned as one string with a count, a sum and a position-weighted checksum; `mkbars.py` (scratch) rebuilt every file and re-computed all three before writing. Raw replies: `screens/2026-11-27-bars-2y-raw/`. All 13 matched (count, sum and checksum).

**Two `search_endpoints` calls:** `I:VIX` index bars (`market="Indices"`: the path exists; our plan returns `NOT_ENTITLED`) and `/stocks/filings/vX/form-4` (`detail="more"`, to confirm `transaction_code` and `filing_date` ranges).

**MetricDuck (no rate limit hit):** `get_stock_price` HCI, XZO, EIKN (dated closes cross-checked against Massive), JKHY and AOS 18-month windows 2021-11-26..2024-11-26 (5-year drawdowns); `screen_companies` (Facet B: ROIC ≥ 15%, FCF > 0, debt/equity ≤ 1: 90 matched; then the shortlist and the 6 LEGACY_REVALUE names); `get_metric_history` stock_comp TTM for 9 names; `search_companies` and `search_sec_filings` (COHQ: a fund share class, no operating company); `list_recent_filings` and `get_filing_section` ALVO (6-K 0001171843-26-007377); `get_xbrl_facts` EIKN shares (10-Q 0001193125-26-456835) and HCI noncontrolling interest; `get_filing_section` HCI segment table, liquidity, consolidation and equity footnote (10-Q 0001193125-26-449880); `get_metric_history` XZO total equity.

**Web (JKHY ethics check, 5 searches):** FTC, CFPB, state attorneys general, bank regulators and SEC. Findings and links in `screens/2026-11-27-discrepancy-sweep/JKHY-ethics.md`.

## Final-decisions calls (2026-11-28 UTC ~05:28)
| Call | Result |
|---|---|
| Massive `call_api("/v2/aggs/ticker/JKHY/range/1/day/2026-11-25/2026-11-27", adjusted=true)` (1 call, nothing stored) | 2 rows: 2026-11-25 close 182.08; **2026-11-27 close 182.035**, volume 251,321, VWAP 182.0659 (day value $45.76M). The close matches the saved 2-year pull (`screens/2026-11-27-discrepancy-sweep/8k-disclosures.md`). Written to `watchlist/prices/2026-11-27.csv` for the new JKHY row |
| MetricDuck `get_company_events("JKHY")` | IR calendar not harvested; 8-K Item 2.02 dates listed instead: Q2 FY2026 results 2026-02-03 (and 2026-01-27), Q1 FY2027 2026-11-03 (and 2026-10-29). Next results estimated 2027-02-02 (2026-02-03 + 52 weeks; est.) |

## Saturday re-run (2026-11-28, New York 08:04; market date 2026-11-27)
| # | Call | Result |
|---|---|---|
| 1 | MetricDuck `get_stock_price("MSFT")` | ✅ latest close 2026-11-27 $492.66 (not after the market date) |
| 2 | MetricDuck `get_financials("MSFT", statements=["cashflow"], years=1)` | ✅ cash flow with filing links (Q1 FY2027 10-Q 0001193125-26-436133) |
| 3 | Massive `call_api("/v2/aggs/ticker/MSFT/prev")` | ✅ bar close 492.85 (the 2026-11-27 bar) |
| 4 | Web search | ✅ (KURA ASH search returned results) |

Other calls: MetricDuck `list_recent_filings` (21 tickers, since 2026-11-10: 12 rows) and `get_filing_section` ×10 (outlines and sections of 5 event 8-Ks); Massive `/stocks/filings/8-K/vX/disclosures` (`tickers.any_of` 21 names, `filing_date.gte=2026-11-10`, `limit=250`): 17 rows stored as `disc` (7.9 KB compressed), queried, dropped. No grouped bar re-pulled: `watchlist/prices/2026-11-27.csv` already holds the close. `I:VIX` and the other NOT_ENTITLED endpoints not retried.

## Watchlist expansion blitz #1 (2026-11-28 UTC ~16:08-16:31; market date 2026-11-27)

**Massive: 23 `call_api` calls** in 5 batches (5, 5, 5, 4, 4), each batch at least 55 seconds after the previous one ended; raw summaries saved in `screens/2026-11-28-watchlist-expansion/` before the next batch; all 22 tables dropped.

| Batch | Calls | Result |
|---|---|---|
| A | 2-year daily bars GNTX, DECK, NFLX, MLI, KRT | 500 rows each, **from 2024-11-29** (the plan's 2-year window now rolls with the calendar) |
| B | OSPN, STC, FUL, BWFG, SPG | 500 rows each |
| C | ORI, HIG, O, HST, SSD | 500 rows each |
| D | EOG, TIPT, ELA bars; `/stocks/filings/8-K/vX/disclosures` for 18 tickers since 2026-08-01 | 500 rows each; 85 tagged 8-K rows (HIG CEO resignation, EOG CFO retirement) |
| E | grouped bar 2026-11-27 (one call for all new closes); 8-K `tertiary_category=quarterly_earnings` 2026-01-10..2026-03-20; GNTX insider holdings; GNTX insider activity | grouped 12,468 rows; **the 8-K query was EMPTY** (tag history or filter; dates taken from MetricDuck instead); holdings 36 rows; activity 4 days, 0 purchases |

**MetricDuck:** `get_stock_price` GNTX (2 windows) and NFLX (1 window); `screen_companies` facets C, D, E, G, a holding-company screen and 5 ticker-list screens; `get_metric_history` (FCF, operating margin, ROE, stock pay, revenue); `get_financials` GNTX (annual income and cash flow; quarterly balance); `get_xbrl_facts` GNTX investments; `get_filing_section` TIPT liquidity, GNTX Q3 release and legal notes; `get_company_events` for 10 tickers; `compare_companies` GNTX vs ALV, APTV, VC, BWA, LEA.

**Web:** 5 GNTX ethics searches (SEC, FTC, CFPB, state attorneys general, NHTSA), each logged in `coverage/GNTX/sources.md`.
