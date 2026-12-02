# Handoff: 2026-12-01, start here next run

*Standalone: this note replaces `logs/2026-11-27/handoff.md` and the first version of this file (2026-12-01, SBC valuation). **Rewritten on 2026-12-02 (New York market date 2026-12-01)** after the v2.1 rescue session (user brief): the 2026-11-30 and 2026-12-01 daily routines were caught up from saved Massive bars (`logs/2026-11-30/handoff.md` points here), the engine moved to v2.1 and SBC was re-valued on it. Work on branch `claude/cool-pascal-jsq98z`. Anything dated 2026-11-27 or 2026-11-28 below is carried over and still true unless marked.*

## Where things stand
- **Watchlist:** 48 names in `watchlist/master.csv`; 14 valued (12 RATED, 2 FIRST_PASS). Latest daily report `watchlist/daily/2026-12-01.md` (closes `watchlist/prices/2026-12-01.csv`): **no BUY**. `python3 terminal.py dashboard` shows every valued name with its FMV_0 where modelled.
- **Engine v2.1 (2026-12-02):** `framework-v2/terminal.py` is the command center (`dashboard`, `daily [--date]`, `value <T> [--mc] [--pdf]`, `audit <T>`, `doctor [--no-tests]`), from the repo root or `framework-v2/`. New: `engine/fmv.py` (present-day FMV_0 waterfall, cash-haircut sensitivity, 5-year owner-earnings DCF), `engine/montecarlo.py` (core Monte Carlo, seed 42, numpy only; calibration warning outside percentile 40-60), `tools/_paths.py` (ticker / folder / report path from any directory), the v2.1 Gate 4 (trough floor plus loss budget, `engine/common.py`), and the "Inside Management's Mind" report template. 265 framework tests and 22 root tests pass.
- **Gate 4 is two-track (rule 62).** Models with a `historical_trough` block (only SBC) use the v2.1 trough floor and the 2.5% loss budget; the other 13 keep the strict 2026-11-26 test until you decide to migrate them (Open decisions). On 2026-11-30 NMIH and SLDE failed the legacy test only because their prices fell.
- **Buy windows at the 2026-12-01 closes:** MIAX $32.54-35.21 (close $38.76, 10.1% above), RELY $19.61-20.56 (close $23.34, 13.5% above), SBC at or below $4.70 (v2.1; close $5.95, 26.6% above; the analyst hold still blocks it). The other 11 have none. **GNTX** is inside buy-below ($19.89 vs $20.76; expected 16.6%/yr, compounded 12.6%/yr) and fails only the legacy Gate 4 (Bad −33% vs real −44%); migrated to v2.1 it would rate **BUY** (preview, not a rating: Open decisions).
- **SBC (`coverage/SBC/report-2026-12-01.md`, regenerated 2026-12-02 on v2.1, PDF alongside):** WATCH at $5.97 (2026-11-30); scenarios, buy-below $4.70 and trim-above $6.18 unchanged. Gate 4 passes on the trough floor (Bad $2.77 vs floor $3.37), loss budget −1.07% vs −2.5%; fails buy-below, compounded return (1.4%/yr) and the analyst hold (loan book). FMV_0: deterministic base $5.96, scenario-weighted $4.87, Monte Carlo P50 $4.22 (margin of safety −41.4%), mean $4.52; 5-year DCF $5.43. Ke 12.43% (small-cap premium MISSING). **CALIBRATION WARNING:** the Expected case sits at percentile 80.2 of the simulated year-3 prices. Breach reserve is a modelled stress range ($5M / $15M / $25M). "Inside Management's Mind": three falsifiable predictions (fees held in 2027; cash kept, no dividend; weaknesses not remediated in FY2026), checks at the FY2026 10-K (2027-03-26 est.) and Q1 2027 10-Q.
- **Trim levels (2026-12-01 closes):** TROW and MSFT above trim; ACGL was above it on 2026-11-30 ($109.11 vs $107.51) and back below on 2026-12-01 ($105.62). None is held.
- **Ethics:** one open question (SBC's run-off patient-loan book vs rule 57). No new finding.
- **SEC filing watermark (set 2026-12-01 catch-up):** newest accession read **0001104659-26-133368** (STC 8-K, filed 2026-12-01). The sweep of 32 RATED / FIRST_PASS / NOT_ENOUGH_EVIDENCE / CANDIDATE tickers since 2026-11-25 found KRT 8-K 0001758021-26-000040 (buyback authorization +$10M to $25M, chain-account wins) and the STC dividend 8-K: both Noise. Massive 8-K Disclosures not swept on the catch-up days.
- **Macro regime as of 2026-12-01 (`python3 tools/macro_regime.py`):** 10Y 4.93% on 2026-11-30 (+92bp in 12 months, 85th percentile change), real 10Y 1.21%. Flags on: rates_high, inflation_sticky, term_premium_steep, **funding_stress (new)**, oil_shock, low_vol (VIX stale, 70 days). The new flag rests on **one month-end print**: SOFR − IORB +13bp on 2026-11-30 (threshold 10bp, user-locked); credit (HYG/IEF +1.3%) does not confirm stress. The active playbook therefore switched mechanically to "Funding / credit stress"; re-check at the next snapshot before letting it tilt the discovery slot.
- **Cross-asset pulse (2026-11-25 → 2026-12-01, 3 sessions):** SPY +3.1%, credit HYG/IEF 0.8422 (+1.3%), IWM/SPY 0.3728 (−0.6%, small caps lagging), oil +2.6%, gold +1.0%, dollar +1.0%, TLT −2.9%; weakest XLP −1.9%, XLV −1.6%, XLRE −0.7%; strongest XLK +6.3%, XLC +5.2%, XLI +4.3%.
- **Risk feeds:** `watchlist/bars_2y/` extended to 2026-12-01 (15 files, verified). One cluster at |ρ| ≥ 0.60: SEIC + TROW (0.64, 502 days). Stress runs for a past date now read only the bars up to it (rule 63).
- **Next Discovery Facet:** none ran on the catch-up days. By rotation A; the playbook tilt is in doubt (funding flag above), so run **B** or A on Thursday 2026-12-03 after re-checking the flag.
- **Compounder scorecard:** GNTX 55 (T3); SBC and the other 46 `Unscored`.
- **Connectors (2026-12-02):** Massive grouped bars and `/fed/v1/*` worked (9 calls); MetricDuck `list_recent_filings`, `get_filing_section`, `search_sec_filings` worked. Web search worked (Kroll ERP).

## Next work, in order
*Routine items missed on the catch-up days come first.*
1. **HALO: EVENT PASSED (UK '347 trial started 2026-11-30, unrecorded).** Record the start and anything material (company and court news, Massive 8-K Disclosures `material_litigation`), then move `next_event_date` in `master.csv` to the next dated step with its basis, so the alert stops.
2. **Weekly calibration (missed Monday 2026-11-30):** `python3 tools/calibration_audit.py`, sections 1-9, into the next handoff's "Today".
3. **Re-check the funding_stress flag** at the next `/fed/v1/funding-conditions` reply: one month-end print is not a regime.
4. **KURA: full `valuation-3y` report before the 2026-12-12 ASH readout (est.)** (11 days out at 2026-12-01). Unchanged from the earlier note: confirm the ASH slot, read the Q3 10-Q, `"implied_move": 0.1766` (B, upper bound), years 3-5 of the drawdown, single-event 2% cap, ethics searches.
5. **TIPT: check the net-cash case** ($910.0M cash and investments vs $640.4M market value; 10-Q 0001393726-26-000056), then value with `coverage/TIPT/sotp.json` (Small-Cap Tier).
6. **GNTX: measure the options-implied move by 2026-12-30** (Q4 results 2027-01-29, est.). If you migrate it to v2.1 (Open decisions), this is the gate that would stand between it and a BUY at that point.
7. **STC and KRT: value with `valuation-3y`** (STC needs tangible book per share and years 3-5 of its drawdown; KRT the cause of its fall from $54.68 to $29.59, plus its 2026-11-30 buyback 8-K).
8. **JKHY: full report** (owner FCF yield 5.4% + growth 7.5% = 12.9% vs the 15% hurdle; −35.9% 5-year worst fall).
9. **Base-rate review (advisory):** ACGL +50%, AX +63%, HCI +59%, NMIH +28% exits above Gordon-fair P/TBV; MSFT's Expected exit and margin path need a "Base rate:" line at its refresh.
10. **AII, NVDA, KLIC, PCTY, DHR, GRBK, EIKN, ACGL, AX, NMIH, QNST, ZION, JANX, WVE, FICO:** as in the earlier list (AII closest without a window; NMIH implied move by 2027-01-10).
11. **SBC:** measure the implied move by 2027-02-24; at the FY2026 results score the three behavioral predictions and the kill switches; refresh `fmv_config.ke.rf` from the ledger at each re-run.

## Discovery & Pruning candidates
- **First all-market sweep (2026-11-28; raw files in `screens/2026-11-27-discrepancy-sweep/`; `python3 tools/discrepancy.py triage`, 12 names):**

  | Rank | Ticker | Facet | Score | Tag | Why |
  |---|---|---|---|---|---|
  | 1 | **JKHY** | B | 57.8 | CORE_PASS | **Accepted as `CANDIDATE` (user, 2026-11-28).** ROIC 23.3%, EV/FCF 14.0x at its period end and 17.7x at the 2026-11-25 close (MetricDuck), debt/equity 0.04, market value $12.67B; 5-year worst 2-year fall −35.9% (the Gate-4 sweet spot: needs 2.37x asymmetry); ethics clean inside 3 years (SEC 2016 accounting order expired 2019; no FTC, CFPB or AG finding found; `JKHY-ethics.md`). Caveat: owner FCF yield 5.4% + growth 7.5% = 12.9%, below the 15% hurdle, so the valuation has to find the gap or it fails |
  | 2–4 | GNTX, DECK, NFLX | B | 40.0 | FLAGGED | legacy names: drawdown and trading not measured yet (Next work 3) |
  | 5 | MTDR | H | 38.9 | FLAGGED / rejected | 9 insider buyers ($1.26M, filed 2026-11-05..2026-11-24), but the cyclical metrics (5-year normalized FCF, peak-margin test) are not measured and its 2-year fall (−42.5%) is beyond the sweet spot; re-screen in Facet D on normalized FCF |
  | 6 | PCTY | B | 33.9 | FLAGGED | legacy; stock pay 8.0% of revenue |
  | 7 | AOS | B | 29.6 | CORE_PASS / rejected | owner FCF yield + growth 5.3% vs 15%; 5-year worst 2-year fall ≤ −43.5% (outside the sweet spot) |
  | 8–9 | DHR, GRBK | B, D | 18.6, 5.0 | FLAGGED | legacy |
  | 10–12 | ALVO, COHQ, FOXA | H, H, B | 0 | rejected | ALVO: 9-month adjusted revenue $323.4M vs $420.0M a year earlier; full-year guidance of $650–700M kept but now expected toward the lower end, which needs Q4 ≥ $326.6M (6-K 0001171843-26-007377): deterioration, not mispricing; COHQ: a fund share class, not an operating company; FOXA: the Roku merger closed 2026-11-06 (8-K 0001193125-26-451888: 144.5M new shares, $14.1B cash, $10.4B new loans), so the screen's low-debt values predate it |

- **Discovery (staged, not in `master.csv`):** none. JKHY was accepted on 2026-11-28 and is in `master.csv` as `CANDIDATE` (sector compounder; Next work 4).
- **Form 4 leads, judged 2026-11-28:** STC promoted; FUL, HEI and MTDR rejected (numbers in `discovery_log.csv`); SPG's 11 buyers were one plan-style purchase (2026-10-01, one price). Still not judged: DOX, ENOV; UPBD and RM need the predatory-lending check before any work.
- **Facet B shortlist, judged 2026-11-28:** MLI, OSPN and KRT promoted. Excluded on sight: MO (tobacco), SEZL (buy-now-pay-later), PXED and MTCH (FTC history).
- **Expansion blitz #1 (2026-11-28; `screens/2026-11-28-watchlist-expansion/triage-output.md`, 16 names):** promoted STC 65.0 (C), KRT 62.3 (B), TIPT 60.0 (G), SPG 48.6 (E), O 48.3 (E), HST 43.2 (E), OSPN 35.5 (B), MLI 28.5 (D), SSD 25.0 (D); GNTX 63.3 underwritten; rejected ORI and BWFG (above Gordon-fair P/TBV), ELA (−65.9% fall), HIG (CEO resignation 8-K), EOG (CFO retirement 8-K), FUL and MTDR (not fortress balance sheets), HEI (P/E 58.75), VICI (gambling). REIT AFFO and financial P/TBV are proxies in the triage: each valuation replaces them.
- **Pruning nominations (for the user):** DECK (5-year worst 2-year fall at least −65.3%: a window needs a 4.38x Bad-case asymmetry) and NFLX (at least −75.0%: 6.08x). Both stay `LEGACY_REVALUE` until you decide; the 2026-11-30 calibration adds its Bottom-2.
- **Discovery log:** `watchlist/discovery_log.csv`: 12 rows on 2026-11-27 (1 staged, 5 rejected, 6 promoted legacy re-values) and 1 on 2026-11-28 (JKHY promoted; the staged row stays, append-only). Run `tools/discovery.py seen` before the next screen.

## Open decisions for the user
1. **SBC's patient-loan book (open since 2026-12-01).** From February 2023 to November 2025 SBC made unsecured 3-month-to-5-year installment loans to patients of its related-party clinics; no new loans since; run-off $6.29M at 2026-09-30 (0.42% of 9M 2026 revenue as interest). Predatory lending under rule 57, or not? It is the model's `hold_reason` (`_hold_toggle` in `model.json` says what each answer changes). SBC is WATCH on two other gates either way.
2. **Migrate legacy models to the v2.1 Gate 4?** (new, 2026-12-02). Preview at the 2026-12-01 closes on absolute troughs (`python3 terminal.py audit <T>`): **GNTX would rate BUY** at $19.89 (every gate passes); the floor would fail AII, AX, EVER, HCI, NMIH, SEIC and SLDE (their troughs are years old and the models carry no trough multiple, so the preview is harsher than a proper migration); the loss budget would fail EVER, MIAX, MSFT, RELY and TROW at a 5% size, closing MIAX's and RELY's windows. Recommendation: migrate one name at a time at its next full refresh, with a trough multiple on the model's own basis and the net-cash adjustment, starting with GNTX (its implied move is due by 2026-12-30 anyway). Nothing is bought without you.
3. **Confirm the 2.5% single-name loss budget** (`config/framework.yaml` `limits.max_single_name_loss`, judgment set 2026-12-02: half of a full 5% position).
4. **SBC's v2.1 judgment inputs:** 40% cash haircut (with 0% / 60% shown), beta 1.0 (measured 0.57 not used), small-cap premium 0 (MISSING source), 250bp governance spread (your brief). Any you want changed?

Every earlier decision is answered and in force:

| Decided | Decision |
|---|---|
| 2026-11-26 | Gate 4 strict (still in force for every model without a `historical_trough` block); ethics precedent for claims-handling and data-protection findings (rule 42) |
| 2026-11-28 | Widened-universe wording kept; judgment thresholds locked (funding stress SOFR − IORB ≥ 10bp or 90-day CP − 3M bill ≥ 50bp; triage weights 35/25/20/20; 35% skew flag; 0.60 cluster); 2-year daily bars built; base-rate findings advisory; JKHY accepted; HCI hold cleared; Massive upgrade declined for now; the 2026-11-25 policies permanent (rule 57) |
| 2026-12-02 | v2.1 engine adopted (user brief): terminal, trough-floor Gate 4 for migrated models, FMV_0 and core Monte Carlo as cross-checks, management-behaviour section in every new report |

**User action (not a decision):** the scheduled-task prompt still fetches `claude/gifted-mayer-dma6a6` (gone from the remote) and names branch `claude/cool-brown-mganav`; this session worked on `claude/cool-pascal-jsq98z`. Point the scheduled task at the branch you merge into, and drop the dead branch.

## Known gaps
- **SBC gaps (2026-12-01):** cyber-incident costs (company can't estimate); Q4 2025 equipment-prepayment line (UNVERIFIED, to confirm Morningstar's $3.36M capex); DEF 14A ownership table read by model extraction (Form 4 confirms the direct holding verbatim); patient-loan interest rates; the 2026 fee contracts' terms.
- **Archive staleness (`data/history/`, retrieved 2026-10-13):** VIX to 2026-09-22, WTI and Brent to 2026-10-06, S&P 500 and gold to 2026-09, FX to 2026-10-02, 10Y monthly and CPI to 2026-08. The low_vol and oil_shock flags rest on 52–66-day-old data; `macro_regime.py` marks each stale input. A refresh needs the datahub sources (network) and a manifest update.
- **CAPE after 2023-09 is a proxy:** 42.1–48.2 for 2026-09 (Shiller's last complete month is 2023-09; real earnings held flat vs grown at their 2013–2023 rate). Both ends are in the top quintile, so the analog band is unambiguous.
- **No local history for the curve, funding or unemployment:** their percentiles are n/a until `macro/snapshots.csv` accumulates.
- **Base Rate Book margins:** the book gives margin persistence, not a distribution of 3-year changes, so the +500bp flag is judgment.
- **MSFT scenario order, checked 2026-11-28 (no change):** the Bad case's year-3 margin (14%) is above Weak's (12%) on purpose. `coverage/MSFT/sources.md` logs it (2026-11-25): if AI demand disappoints, capex is cut to 38.9% of revenue in Bad while Weak keeps spending at 40.9%. Bad stays the worst case by price ($197.88 vs Weak $236.66, engine) through lower growth and a 22x multiple. `model.json` not edited.
- No analyst-estimate source connected; ClinicalTrials.gov and FDA site access untested.
- Massive options snapshots and the earnings calendar are not on the plan (rule 20); several calendar rows have `MISSING` implied moves.
- Massive Historical Greeks & IV, Open Interest by underlying, Unusual Options Trades and index bars (`I:VIX`) are NOT_ENTITLED (checked 2026-11-28). Open Interest by contract is in the catalog but not yet tested.
- **Thin histories:** AII (391 return days), SLDE (363) and MIAX (324) listed in 2025; their betas rest on one regime. The tape has only 2 dates, so the pulse covers one session until it grows to 21.
- **Unvalued rows have no finished-step check:** `check_coverage.py` checks `next_step` only for covered names (KURA's stale step was fixed by hand, lessons 2026-11-28).
- **HCI sum of parts:** parent-only cash and the Exzeo tax basis are not disclosed in the 10-Q (MISSING; basis taken as 0). Parent debt, in part: on 2026-11-18 a new $300M unsecured revolver (to 2031; debt-to-capital covenant ≤ 35%) refinanced the ~$36M balance of the old $150M facility (8-K 0001193125-26-472405); convertible notes, if any remain, not re-checked; whether the reciprocal exchange's income belongs to HCI holders was not checked. The hold is cleared, but these stay open questions for the stub value.
- **JKHY's 2026-11-27 close** was added to `watchlist/prices/2026-11-27.csv` on 2026-11-28 from one Massive daily-bar call ($182.035, day value $45.76M; source written on the row), because a `CANDIDATE` row needs a close for the daily run.
- Only GNTX has a compounder score (46 of 47 `Unscored`).
- **Expansion blitz gaps:** the 9 new candidates carry 2-year drawdowns only (years 3-5 to pull when valued); DECK's 5-year figure is a bound; REIT AFFO (FCF proxy) and financial P/TBV (P/B proxy) are triage proxies; HIG and EOG to re-screen after their officer transitions; `tools/report_pdf.py` needs `python3 -m pip install markdown` in a fresh container.
- floir.gov, dataprotection.ie and Violation Tracker pages could not be fetched from these sessions.
- HALO: the size of the royalty cut at rHuPH20 patent expiry (US drop in 2029 per the company) is not in the filings.
- A fresh container lacks numpy/pandas: run `python3 -m pip install -r requirements.txt` in the repo root before the root test suite (`tests/test_desk.py`).
- Watch: the ACCC case against Microsoft; Remitly's AUSTRAC investigation; the Axos UFB Direct suits; the SEI Rubicon suits.
- **v2.1 gaps (2026-12-02):** SBC's small-cap premium (no published figure retrieved); the 10-K Item 5 dividend wording (not extracted); who bears the breach costs (SBC or the clinics); the FMV EBIT margins and haircut are judgment. Legacy models have no `fmv_config` or `mc_config` (dashboard shows "—").
- **Catch-up days:** no Massive 8-K Disclosures sweep and no Form 4 check on 2026-11-30 or 2026-12-01; air-pocket leads from the pulse not checked (2026-11-30: BEZ, ANS, ANTQ, ANTY, ANTD, IREZ, SKDD; 2026-12-01: CBRZ, PCVX, APLZ, YARW, DBI).

## Today (2026-12-02 session, market date 2026-12-01)
- **Phase 0, rescue:** `tools/_paths.py` and cwd-independent `check_report.py`, `report_pdf.py`, `check_coverage.py`, `python3 -m engine`; structured warnings for a bad close cell (`daily_watch.py`, `update_bars.py`), a missing prices file, a connector refusal (`implied_move.py` exit 3) and a broken model; point-in-time macro ledger and stress bars; file and SQLite handles closed (0 ResourceWarnings); the 2026-11-24 report generator guarded; `sync_watchlist.py` confirmed a byte-identical no-op from both directories.
- **Phase 1-3:** `terminal.py`; v2.1 Gate 4 and loss budget; `engine/fmv.py`; `engine/montecarlo.py` (rebuilds the retired SBC one-off to 5e-7); template, report-writer agent and skill updated; `check_report.py` traces `monte_carlo_summary.json`; PDF nested-list fix.
- **Phase 4:** seven brittle tests made dynamic; 41 new tests (`tests/test_v21.py`).
- **Phase 5:** SBC re-run (`terminal.py value SBC --mc --pdf`, 0 untraced numbers), `sources.md` "v2.1 inputs and re-run", report and PDF regenerated, `master.csv` next step; daily catch-up for 2026-11-30 and 2026-12-01 (3 Massive grouped bars, 6 Fed calls, MetricDuck sweep); lessons rules 62-66 and dated entries.

## Earlier days (2026-11-27 to 2026-12-01)
- 2026-12-01 (on-demand SBC valuation): On-demand SBC valuation (user brief with LSEG, SmartConsensus and Morningstar PDFs; none used as an input): `coverage/SBC/` model, projection, sources (five discrepancy audits), prices, report, PDF and Monte Carlo; ledgers (`master.csv`, compounder, calendar, scorecard, watchlist); `watchlist/bars_2y/SBC.csv` backfilled by checksum; SBC's 2026-11-27 close added and `daily_watch.py` re-run on 2026-11-27 (1 history row, then byte-identical); `check_report.py` and `report_pdf.py` accept a report path; 6 tests updated or added; lessons rules 60–61. No other model input or rating changed.
- 2026-11-28, watchlist expansion blitz #1 (no existing model input or rating changed; Gate 4 strict; every exclusion unchanged; Massive 23 calls, every table dropped): legacy trio measured (GNTX −43.85% since 2021-11-26; NFLX at least −75.0%; DECK at least −65.3%); facet screens C, D, E, G plus an 8-K sweep; a 16-name triage; 9 new `CANDIDATE`s with one grouped-bar close each, `Unscored` rows and `promoted` discovery rows, 9 rejections logged; **GNTX underwritten** (`coverage/GNTX/`, report and PDF): WATCH, buy-below $20.76 vs $19.87, no buy window, compounder score 55 (T3); beta 0.62, downside beta 0.53, highest correlation 0.38 (AX); daily report regenerated (1 GNTX history row, then byte-identical); lessons rule 58.
- 2026-11-28 (Saturday, 08:04 New York), scheduled re-run on the same market date: connectors 4/4; `session_guard` exit 0; `daily_watch.py` byte-identical (0 history rows); first accession-deduplicated SEC sweep (MetricDuck 12 accessions + Massive 8-K Disclosures 17 rows; all Noise: HCI $300M revolver refinancing, AX bank COO retiring 2027-01-08, TROW plan amendment, annual-meeting votes for AX, JKHY and WVE (WVE +11M plan shares)); watermark set; KURA ASH slot traced to the 2026-11-04 joint release (ASH program still unchecked). Nothing in `master.csv`, a model or a rating changed. Lessons entry 2026-11-28 (Saturday re-run).
- 2026-11-28, final decisions locked (user): JKHY added to `master.csv` as `CANDIDATE` (compounder; next results ~2027-02-02 est.; 5-year worst 2-year fall −35.9%), with an `Unscored` row, a `promoted` discovery row and its 2026-11-27 close (one Massive call); HCI `hold_reason` removed (`model.json`), logged in `sources.md`, update report `coverage/HCI/report-2026-11-28.md` with the sum-of-parts table, `tools/sync_watchlist.py` run (1 watchlist and 1 calendar row), `master.csv` HCI row pointed at it: still WATCH on Gates 2 and 3, no buy window; Massive upgrade declined; 2026-11-25 policies made permanent (rule 57); the 2026-11-27 daily report regenerated (HCI's gate list, the HCI next step and the new JKHY row changed; a second run byte-identical, 0 history rows); 2 new tests.
- 2026-11-28, live activation (no model input, rating or buy window changed; Gate 4 strict; every exclusion unchanged; Massive 25 calls in 5 batches of 5, every table dropped):
  - user decisions 1–4 locked in (Open decisions);
  - `macro/market_tape.csv` (22 ETFs, 2026-11-25 and 2026-11-27) and the Live Cross-Asset & Sector Pulse in `tools/macro_regime.py` (`tape` command; checked by `check_coverage.py`); I:VIX NOT_ENTITLED;
  - `watchlist/bars_2y/` (13 files, checksum-verified) and `tools/update_bars.py` (step 2c; 0 appended, 13 already there for 2026-11-27);
  - `tools/portfolio_stress.py`: daily and downside betas, the 12×12 correlation matrix, pairs and clusters at |ρ| ≥ 0.60 (SEIC + TROW);
  - `tools/catalyst_radar.py` (next 45 days: HALO 11-30, PATH 12-03, KURA 12-12, MU 12-16; INTU's exclusion ends 2027-01-22, 56 days; velocity; freshness: all 12 models inside 30 days) in calibration audit section 9, the routine (steps 4 and 7) and CI;
  - HCI sum of parts (Next work 5); KURA implied move ±17.7% (B, upper bound); EIKN promoted to `CANDIDATE`; KURA's `master.csv` next step rewritten; the 2026-11-27 daily report regenerated (only the EIKN and KURA rows changed; a second run byte-identical, 0 history rows);
  - first all-market sweep (Discovery & Pruning); 12 `discovery_log.csv` rows;
  - lessons rules 55–56; 21 new tests (`tests/test_live_activation.py`), 5 existing tests updated to the new facts.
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
