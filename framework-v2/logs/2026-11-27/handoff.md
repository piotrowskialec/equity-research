# Handoff: 2026-11-27, start here next run

*Standalone: this note replaces `logs/2026-11-25/handoff.md` (which holds the 2026-11-25 and 2026-11-26 detail). Each run writes the next note from this one: keep what is still true, drop what is finished, add the day (`watchlist/DAILY_ROUTINE.md` step 8). Merged on 2026-11-28 from two same-day runs on separate branches (`claude/cool-brown-mganav` and `claude/compassionate-hamilton-tqepsu`).*

## Where things stand
- **Watchlist:** 37 names in `watchlist/master.csv`; 12 valued. Latest daily report: `watchlist/daily/2026-11-27.md` (closes from `watchlist/prices/2026-11-27.csv`, a half-day session): **no BUY**.
- **Buy windows:** only MIAX ($32.51–35.21; close $37.85, 7.5% above) and RELY ($19.58–20.57; close $21.84, 6.2% above) can become a BUY at some price. The other 10 can't with today's Bad cases (AII is 5.6% from buy-below but has no window). Gate 4 stays strict (user decision 2026-11-26): never loosen a Bad case to open a window.
- **Trim levels:** AX (newly), ACGL, TROW and MSFT are above trim. None is held; nothing to do.
- **Ethics:** no open questions. User precedent (rule 42): claims-handling and data-protection legal-basis findings are not deceptive practice unless the decision says the company misled people.
- **Holds left:** HCI (sum-of-parts for the Exzeo stake), ACGL and AX (first pass only).
- **Daily run:** the scheduled task ran with both connectors on 2026-11-27 (evening): MetricDuck and Massive passed (`logs/2026-11-27/connectors.md`). Its stored prompt was cut off after the date step; the run followed the routine file instead (see Open decisions).
- **SEC filing watermark:** not set yet. The accession-deduplicated filing sweep (`DAILY_ROUTINE.md` step 4) starts with the next run; that run records the newest accession and its acceptance time here. Latest filing read by hand: HALO Q3 10-Q, accession 0001159036-26-000145 (filed 2026-11-05).
- **Universe (widened 2026-11-28, user brief):** every US equity facet (`config/framework.yaml` `universe.sectors`: growth, compounder, financial, biotech, cyclical, real_assets, special_situation; all 11 GICS sectors mapped) plus a Small-Cap Discrepancy Tier ($200M–$500M or $1M–$5M a day, `"small_cap": true`, 2% cap). Growth below 15% is no longer an exclusion. **Gate 4 stays strict and every exclusion is unchanged** (gambling, predatory or payday lending, tobacco, controversial weapons, BRK.A, BRK.B, COST, LLY, 3-year deceptive-practice lookback).
- **Legacy names:** DECK, DHR, GNTX, GRBK, NFLX and PCTY promoted to `LEGACY_REVALUE` on 2026-11-28 (closes were already in `watchlist/prices/2026-11-27.csv`; valued rows byte-identical; exit 0). INTU is `EXCLUDED` until 2027-01-22 (FTC finding 2024-01-22, INTU memo s.7). EIKN is a Small-Cap Tier candidate once its market value is re-measured (master.csv has $299.9M from 2026-11-25 with no measurement date; the 2026-10-13 deep dive said about $380M) and a 20-day average ≥ $1M is verified (one half-day session showed $0.78M).
- **Macro regime as of 2026-11-27 (`python3 tools/macro_regime.py`):** 10Y 4.85% (52nd percentile of monthly levels since 1953; +84bp in 12 months, a change at the 82nd percentile since 1954), 2s10s +24bp, CPI 3.72% YoY (2026-09), core CPI 2.57%, core PCE 3.26%, real 10Y 1.13%, Sahm 0.00pp, SOFR − IORB +4bp, WTI +54% in 12 months (to 2026-10-06), Brent − WTI $29.20 on 2026-10-06 (99.9th percentile of daily spreads since 1987; 5 of 8,409 days were wider: 2026-10-02 $37.62, 2026-09-25 $30.78, 2011-09-23 $29.59, 2011-09-02 $29.47, 2026-10-05 $29.38). Flags on: rates_high, inflation_sticky, term_premium_steep, oil_shock, low_vol (VIX 14.21 dated 2026-09-22: stale). **Active playbook: high rates / sticky inflation** (favours facets B, C, D, G). 155-year analogs (rates rising + CPI 3–5%): 10 episodes, median 3-year CAGR +7.4% (price only), 10th percentile −8.7%, median worst fall −15.4%; closest eras 2000, 2021–23, 1996–97. The CAPE-matched set has only 4 episodes (median +9.9%).
- **Next Discovery Facet:** facets A–H replace lenses A–E (`python3 tools/discovery.py facets`). No facet has run. By rotation A is next (Tuesday 2026-12-01); the active regime favours B, C, D and G, so the run may take **B** first (`DAILY_ROUTINE.md` step 5 allows the tilt) and A on Thursday 2026-12-03. Check `tools/discovery.py seen` first; end with `python3 tools/discrepancy.py triage <candidates.csv>`; log each judged name with `tools/discovery.py add`.
- **Compounder scorecard:** `watchlist/compounder_scores.csv` holds all 37 `master.csv` names as `Unscored` (no numbers until scored from primary sources). Score each name with `tools/compounder.py add` on its next full valuation or material update (`DAILY_ROUTINE.md` step 5).
- **Gate 7 (from 2026-11-28):** an event dated before a model's price date now fails gate 7 until its outcome is recorded and `next_event_date` moves on (rule 49). No coverage model has a past event today, so no rating changed. After HALO's 2026-11-30 trial or any earnings date passes, update the model the same day.
- **Pre-flight:** step 0 is now `git fetch origin` then `python3 tools/session_guard.py --expect-branch claude/cool-brown-mganav` (exit 0 = right branch, nothing diverged). Weekly calibration numbers: `python3 tools/calibration_audit.py`.
- **Connectors (checked 2026-11-28, `logs/2026-11-27/connectors.md`):** Massive's five `/fed/v1/*` Economy endpoints are on our plan (exact fields in `tools/connector_playbook.md`; replies drop all-empty columns and can be dated after the market date); the stored grouped bar has columns `T, v, vw, o, c, h, l, t_2, n` and the workspace cap is 32.0 MB compressed / 250 MB uncompressed (not 64 MB). Massive 8-K Disclosures, Insider Holdings, Insider Activity and Form 4 are on our plan. Historical Greeks & IV, Open Interest by underlying and Unusual Options Trades are **not** (NOT_ENTITLED). MetricDuck has 20 tools; recipes in `tools/connector_playbook.md`.

## Next work, in order
0. **Monday 2026-11-30, new steps:** step 1b macro snapshot (first trading day of the week: five Fed calls, `tools/macro_regime.py record`), step 2b market pulse (one extra call for the previous session; `tools/dislocation_sql.py pulse`), and the weekly calibration now prints sections 5–8 (macro, asymmetry matrix, base rates, portfolio stress).
1. **HALO:** UK trial on the '347 patent vs Merck starts Monday 2026-11-30; Halozyme isn't seeking a preliminary injunction (Merck 10-Q). Record the outcome when known (news or company release). HALO isn't valued, so there's no scorecard prediction to score, only a note in `master.csv` and the daily report. The royalty step-down size is still undisclosed (checked 2026-11-27: Q3 10-Q revenue note, FY2025 10-K risk factors, Q3 call Q&A); the US drop is in 2029 per the company, not 2027 (`screens/2026-11-25-candidates/HALO-2026-11-27.md`). Keep it NOT_ENOUGH_EVIDENCE until a size is found.
2. **KURA:** ASH data dated 2026-12-12 (est., KOMET-008 oral #66; secondary source), so it's EVENT IN 15 DAYS. Measure the options-implied move (Massive contract reference plus daily option bars, then `python3 tools/implied_move.py`; snapshots, Greeks/IV, open interest and unusual trades are not on the plan), confirm the date on the ASH program, then value before the data. Run the Massive 8-K Disclosures sweep (`clinical_trial_results`) from the data date on.
3. **Weekly calibration (Monday 2026-11-30, the first one):** `DAILY_ROUTINE.md` step 7. Start with `python3 tools/calibration_audit.py` and paste its numbers into "Today". A dry run on 2026-11-27's files shows every one of the five biggest gap moves since 2026-11-24 includes a buy-below change (Bad cases rebuilt 2026-11-26), so cite model changes separately from price moves.
4. **NVDA and KLIC:** find the causes of their large recent falls before re-valuing them.
5. **HCI:** sum-of-parts check for the Exzeo stake (its only hold). The tool now exists: build `coverage/HCI/sotp.json` from sourced numbers only (Exzeo shares 75,000,000 of 89,715,825 from the 10-Q XBRL, already in `sources.md`; a dated Exzeo close from Massive; HCI's parent-only cash and debt from the 10-Q; tax basis from the filings or `MISSING`), run `python3 tools/sotp_check.py coverage/HCI`, quote its table in an update report, then decide the hold.
5b. **Base-rate findings (`python3 tools/base_rates.py`), to answer at each name's next refresh (no input changes for the result's sake):** MSFT's Expected exit (32x, a 3.12% FCF yield, below r_f − 1% = 3.85%, 14% year-3 growth), its top-decile revenue path (12.9%/yr real; 9.8% of >$50B companies did it) and +828bp FCF margin path need a "Base rate:" line in `coverage/MSFT/sources.md` or a rebuilt Expected case; the Bad cases of ACGL (+50%), AX (+63%), HCI (+59%) and NMIH (+28%) exit above Gordon-fair P/TBV.
5c. **Legacy re-values (Tier 3):** DECK, DHR, GNTX, GRBK, NFLX, PCTY: pull 5-year drawdowns (Massive 2 years + MetricDuck), then value with `valuation-3y` (B compounders; GRBK as a D cyclical on 5-year normalized owner FCF). EIKN: verify the 20-day average trading (Massive daily bars) before any status change.
6. **ACGL and AX:** full reports (both are first passes).
7. **NMIH:** measure the implied move by 2027-01-10; watch the FHFA guidance on mortgage-insurance cancellation.
8. **Candidates not valued:** QNST, ZION, JANX, WVE, FICO (see `master.csv` next steps).

## Discovery & Pruning candidates
- **Market-pulse leads (2026-11-27 vs 2026-11-25, not staged):** no extreme air-pocket (−15% on 3x with a liquid baseline). At the standard −8% on 2x: COHQ −28.6% on 2.53x ($6.71M) and ALVO −12.4% on 3.22x ($10.13M). Causes, ethics and floors not checked; leads only.
- **Discovery (staged, not in `master.csv`):** none yet. The first lens runs 2026-12-01.
- **Pruning nominations:** none yet. The first Bottom-2 nominations come with the 2026-11-30 calibration.
- **Discovery log:** `watchlist/discovery_log.csv` (replaces the planned `screens/rejected-screens.md`): empty; the first lens runs 2026-12-01.

## Open decisions for the user
- **Root `CLAUDE.md` and `README.md`:** their universe line now says every US equity facet (it said biotech, financials and growth), to match `config/framework.yaml` after the 2026-11-28 brief. Confirm, or say which wording you want.
- **Judgment thresholds added 2026-11-28** (each named in code so it can be changed in one place): funding stress at SOFR − IORB ≥ 10bp or 90-day CP − 3M bill ≥ 50bp (no local history to calibrate); the triage score weights 35/25/20/20 and their ramps; a 35% Strong-case share as the skew flag; a 0.60 correlation as a cluster. Confirm or set them.
- **Price history for overlap:** most `coverage/*/prices.csv` hold only the closes behind each drawdown, so correlations and betas are n/a (beta 1.0 assumed for 12 of 12). Storing daily closes in a separate file per name (not `prices.csv`, which `check_coverage.py` ties to the drawdown) would make them real; about 2 Massive calls a name. Say if you want it.
- **Massive options analytics:** Historical Greeks & IV, Open Interest by underlying and Unusual Options Trades are not on the current plan. Without them, catalyst work (HALO, KURA) gets the implied move but not the IV ramp, strike clustering or sweep direction. Upgrade only if you want those; nothing is blocked without them.
- **Scheduled task prompt:** the stored prompt was cut off after the date step. Re-save it in claude.ai; it can now just say "follow `framework-v2/watchlist/DAILY_ROUTINE.md` on branch `claude/cool-brown-mganav`".
- Carried from the 2026-11-25 handoff; no later note records an answer:
  - confirm the 5%/yr compounded-return floor in `config/framework.yaml`;
  - confirm the screen's calls: commodity producers treated as cyclical, not growth; pawn and buy-now-pay-later lenders banned.

## Known gaps
- **Archive staleness (`data/history/`, retrieved 2026-10-13):** VIX to 2026-09-22, WTI and Brent to 2026-10-06, S&P 500 and gold to 2026-09, FX to 2026-10-02, 10Y monthly and CPI to 2026-08. The low_vol and oil_shock flags rest on 52–66-day-old data; `macro_regime.py` marks each stale input. A refresh needs the datahub sources (network) and a manifest update.
- **CAPE after 2023-09 is a proxy:** 42.1–48.2 for 2026-09 (Shiller's last complete month is 2023-09; real earnings held flat vs grown at their 2013–2023 rate). Both ends are in the top quintile, so the analog band is unambiguous.
- **No local history for the curve, funding or unemployment:** their percentiles are n/a until `macro/snapshots.csv` accumulates.
- **Base Rate Book margins:** the book gives margin persistence, not a distribution of 3-year changes, so the +500bp flag is judgment.
- **MSFT scenario order, checked 2026-11-28 (no change):** the Bad case's year-3 margin (14%) is above Weak's (12%) on purpose. `coverage/MSFT/sources.md` logs it (2026-11-25): if AI demand disappoints, capex is cut to 38.9% of revenue in Bad while Weak keeps spending at 40.9%. Bad stays the worst case by price ($197.88 vs Weak $236.66, engine) through lower growth and a 22x multiple. `model.json` not edited.
- No analyst-estimate source connected; ClinicalTrials.gov and FDA site access untested.
- Massive options snapshots and the earnings calendar are not on the plan (rule 20); several calendar rows have `MISSING` implied moves.
- Massive Historical Greeks & IV, Open Interest by underlying and Unusual Options Trades are NOT_ENTITLED (checked 2026-11-28). Open Interest by contract and 8-K text are in the catalog but not yet tested.
- No name has a compounder score yet (all 37 `Unscored`).
- floir.gov, dataprotection.ie and Violation Tracker pages could not be fetched from these sessions.
- HALO: the size of the royalty cut at rHuPH20 patent expiry (US drop in 2029 per the company) is not in the filings.
- A fresh container lacks numpy/pandas: run `python3 -m pip install -r requirements.txt` in the repo root before the root test suite (`tests/test_desk.py`).
- Watch: the ACCC case against Microsoft; Remitly's AUSTRAC investigation; the Axos UFB Direct suits; the SEI Rubicon suits.

## Today (2026-11-27)
- 2026-11-28, generational all-market upgrade (no model input, rating or buy window changed; Gate 4 strict; every exclusion unchanged):
  - connector checks: five Fed endpoints on plan, each field recorded; the grouped-bar workspace schema and cap measured; 270 values saved to `macro/snapshots.csv` (CRLF, append-only);
  - `tools/macro_regime.py`: 5-axis state with percentiles, causal 155-year analogs counted by episode, relaxation ladder, playbook, `record`;
  - `tools/base_rates.py`: exit FCF yield vs the live 10Y, Gordon-fair P/TBV, Base Rate Book size buckets (parsed from the PDF, exhibit cited), margin and skew checks;
  - `engine/real_assets.py` (`type: real_asset`, stressed on `price_to_affo_y3`), the small-cap size cap in `decide()`, `tools/sotp_check.py` (traced by `check_report.py`), examples for both;
  - `tools/discrepancy.py` (asymmetry matrix: only MIAX and RELY have a window; AII is closest without one at 2.36x vs 2.43x needed) and `triage`; `tools/dislocation_sql.py` (validated on sqlite3 and live; thin-baseline fix); `tools/portfolio_stress.py` with sourced `portfolio/risk_tags.csv` (AII, HCI, SLDE share Florida hurricane risk; hypothetical book 51%, single-event 6% of the 10% cap);
  - discovery facets A–H; calibration audit sections 5–8; CI runs the four read-only tools; lessons rules 50–54; 67 new tests (`tests/test_generational.py`).
- Earlier session: found why the daily run did nothing on 2026-11-26 (no connectors on the scheduled task); made the run compound (handoff, step record, kept notes, `tools/check_daily.py`, lessons rule 43); added the weekly look back.
- Evening scheduled run (run twice, on two branches, merged 2026-11-28): connectors passed; saved 36 closes (LONN not US-listed, expected); `tools/daily_watch.py` ran with 0 data problems. No BUY; no big or one-day moves; no event passed. HALO event in 3 days, KURA in 15 (neither valued).
- Step forward: HALO royalty step-down size searched in the filings and the Q3 call; not disclosed. HALO note written; `master.csv` HALO row updated.
- Mistakes: KURA's ASH event was undated, so no alert fired (fixed: dated, `UNDATED EVENT` alert and test, rule 44); HALO's US step-down year was read as 2027 (it's 2029); two same-day runs on separate branches (merged; routine step 0 now fetches same-day branches first).
- Weekly look back: not due (first trading day of the week is Monday 2026-11-30).
- 2026-11-28 (Saturday, no close): routine moved into `watchlist/DAILY_ROUTINE.md`; `tools/connector_check.md` hardened against future and weekend dates.
- 2026-11-28, engine upgrades (no new prices or valuations; every number in the files comes from data already in the repo or from the connector checks):
  - `tools/session_guard.py`: step 0 pre-flight;
  - `watchlist/compounder_scores.csv` and `tools/compounder.py`: quality scorecard, all names `Unscored`;
  - `watchlist/discovery_log.csv` and `tools/discovery.py`: discovery log;
  - `tools/calibration_audit.py`: weekly numbers;
  - `tools/connector_playbook.md`: verified MetricDuck tools and Massive endpoints, with recipes;
  - `daily_watch.py` shows tier and score once a valued name is scored, and the report is unchanged while all are `Unscored`; `check_coverage.py` validates both ledgers and the CRLF files;
  - `DAILY_ROUTINE.md` steps 0, 4, 5, 7 and 9, the market-scanner agent and the `valuation-3y` skill updated;
  - the routine now uses MetricDuck's verified earnings pipeline (the nonexistent guidance-vs-actual tool is gone from it);
  - lessons rules 46–48; 32 new tests.
- 2026-11-28, final hardening pass (no new prices or valuations; no model input changed; every rating unchanged):
  - gate 7 fails an event dated before the price date (rule 49);
  - `decide()` and `tools/update_report.py` default to the New York date; the four agents take `<date>` from `tools/market_date.py`;
  - `tools/implied_move.py`: reusable, no-network implied-move CLI; a test rebuilds the 2026-11-24 screen's 12 two-expiry rows exactly; skill, playbook, market-scanner and routine point to it;
  - `sync_watchlist.py` skips report-less folders, `csvrow.py` refuses raw line breaks, `update_report.py` gives a clear error on a bad title;
  - CI also runs compileall, `check_coverage.py`, `check_daily.py`, `check_report.py` on every folder and `calibration_audit.py`;
  - root `.mcp.json` (a duplicate unauthenticated `metricduck` server) removed; root README data-sources table refreshed;
  - `portfolio/watchlist.md` candidate notes synced (ACGL ethics cleared, HALO 2029 US drop and 2026-11-30 UK trial, KURA 2026-12-12 est.);
  - 27 new tests (`tests/test_hardening.py`).
