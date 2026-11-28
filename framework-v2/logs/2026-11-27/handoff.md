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
- **Next Discovery Lens:** A (Hidden Segment Inflection), on the first Tuesday run, 2026-12-01. No lens has run yet. Check `python3 tools/discovery.py seen <tickers>` first; log each judged name with `tools/discovery.py add`.
- **Compounder scorecard:** `watchlist/compounder_scores.csv` holds all 37 `master.csv` names as `Unscored` (no numbers until scored from primary sources). Score each name with `tools/compounder.py add` on its next full valuation or material update (`DAILY_ROUTINE.md` step 5).
- **Gate 7 (from 2026-11-28):** an event dated before a model's price date now fails gate 7 until its outcome is recorded and `next_event_date` moves on (rule 49). No coverage model has a past event today, so no rating changed. After HALO's 2026-11-30 trial or any earnings date passes, update the model the same day.
- **Pre-flight:** step 0 is now `git fetch origin` then `python3 tools/session_guard.py --expect-branch claude/cool-brown-mganav` (exit 0 = right branch, nothing diverged). Weekly calibration numbers: `python3 tools/calibration_audit.py`.
- **Connectors (checked 2026-11-28, `logs/2026-11-27/connectors.md`):** Massive 8-K Disclosures, Insider Holdings, Insider Activity and Form 4 are on our plan. Historical Greeks & IV, Open Interest by underlying and Unusual Options Trades are **not** (NOT_ENTITLED). MetricDuck has 20 tools; recipes in `tools/connector_playbook.md`.

## Next work, in order
1. **HALO:** UK trial on the '347 patent vs Merck starts Monday 2026-11-30; Halozyme isn't seeking a preliminary injunction (Merck 10-Q). Record the outcome when known (news or company release). HALO isn't valued, so there's no scorecard prediction to score, only a note in `master.csv` and the daily report. The royalty step-down size is still undisclosed (checked 2026-11-27: Q3 10-Q revenue note, FY2025 10-K risk factors, Q3 call Q&A); the US drop is in 2029 per the company, not 2027 (`screens/2026-11-25-candidates/HALO-2026-11-27.md`). Keep it NOT_ENOUGH_EVIDENCE until a size is found.
2. **KURA:** ASH data dated 2026-12-12 (est., KOMET-008 oral #66; secondary source), so it's EVENT IN 15 DAYS. Measure the options-implied move (Massive contract reference plus daily option bars, then `python3 tools/implied_move.py`; snapshots, Greeks/IV, open interest and unusual trades are not on the plan), confirm the date on the ASH program, then value before the data. Run the Massive 8-K Disclosures sweep (`clinical_trial_results`) from the data date on.
3. **Weekly calibration (Monday 2026-11-30, the first one):** `DAILY_ROUTINE.md` step 7. Start with `python3 tools/calibration_audit.py` and paste its numbers into "Today". A dry run on 2026-11-27's files shows every one of the five biggest gap moves since 2026-11-24 includes a buy-below change (Bad cases rebuilt 2026-11-26), so cite model changes separately from price moves.
4. **NVDA and KLIC:** find the causes of their large recent falls before re-valuing them.
5. **HCI:** sum-of-parts check for the Exzeo stake (its only hold).
6. **ACGL and AX:** full reports (both are first passes).
7. **NMIH:** measure the implied move by 2027-01-10; watch the FHFA guidance on mortgage-insurance cancellation.
8. **Candidates not valued:** QNST, ZION, JANX, WVE, FICO (see `master.csv` next steps).

## Discovery & Pruning candidates
- **Discovery (staged, not in `master.csv`):** none yet. The first lens runs 2026-12-01.
- **Pruning nominations:** none yet. The first Bottom-2 nominations come with the 2026-11-30 calibration.
- **Discovery log:** `watchlist/discovery_log.csv` (replaces the planned `screens/rejected-screens.md`): empty; the first lens runs 2026-12-01.

## Open decisions for the user
- **Massive options analytics:** Historical Greeks & IV, Open Interest by underlying and Unusual Options Trades are not on the current plan. Without them, catalyst work (HALO, KURA) gets the implied move but not the IV ramp, strike clustering or sweep direction. Upgrade only if you want those; nothing is blocked without them.
- **Scheduled task prompt:** the stored prompt was cut off after the date step. Re-save it in claude.ai; it can now just say "follow `framework-v2/watchlist/DAILY_ROUTINE.md` on branch `claude/cool-brown-mganav`".
- Carried from the 2026-11-25 handoff; no later note records an answer:
  - confirm the 5%/yr compounded-return floor in `config/framework.yaml`;
  - confirm the screen's calls: commodity producers treated as cyclical, not growth; pawn and buy-now-pay-later lenders banned.

## Known gaps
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
