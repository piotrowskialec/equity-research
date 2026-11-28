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
