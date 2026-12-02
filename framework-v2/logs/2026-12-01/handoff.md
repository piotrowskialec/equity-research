# Handoff: 2026-12-01, start here next run

*Standalone: this note replaces `logs/2026-11-27/handoff.md` (which holds the 2026-11-27 and 2026-11-28 detail). Written by the scheduled run of Wednesday 2026-12-02 08:13 New York on the **2026-12-01** close. There was **no run for 2026-11-30** (lessons 2026-12-01); its weekly steps ran today.*

## Where things stand
- **Watchlist:** 47 names in `watchlist/master.csv`; 13 valued. Latest daily report: `watchlist/daily/2026-12-01.md` (closes from `watchlist/prices/2026-12-01.csv`, Massive grouped bar): **no BUY**.
- **Buy windows (2026-12-01 closes, engine):** only MIAX ($32.54–35.21; close $38.76, 10.1% above the top) and RELY ($19.61–20.56; close $23.34, 13.5% above). Both moved away since 2026-11-24 (MIAX +6.0 pts, RELY +13.4 pts, partly rebuilt models: `tools/catalyst_radar.py`). The other 11 have no window under the strict Gate 4. **GNTX** is inside buy-below ($19.89 vs $20.76; expected 16.6%/yr, compounded 12.6%/yr) but has no window (Bad case −33% vs the real −44%). **AII** is 5.1% above buy-below ($28.89 vs $27.49), no window.
- **Trim levels:** TROW ($104.77 ≥ $98.00) and MSFT ($475.46 ≥ $305.12) are above trim. None is held; nothing to do. (ACGL and AX are now just under trim: $105.62 vs $107.84, $86.17 vs $87.15.)
- **Ethics:** no open questions. INTU's exclusion ends 2027-01-22 (52 days).
- **Holds left:** none in a model. ACGL and AX are first passes.
- **Connectors (2026-12-01, `logs/2026-12-01/connectors.md`):** MetricDuck and Massive both pass. The prompt's `git fetch` of `claude/gifted-mayer-dma6a6` failed again (branch gone).
- **SEC filing watermark (set 2026-12-01):** newest accession read **0001104659-26-133368** (STC 8-K, filed 2026-12-01). Next sweep starts at filing date 2026-12-01 and drops that accession and KRT 0001758021-26-000040 (2026-11-30). Swept 31 RATED / FIRST_PASS / NOT_ENOUGH_EVIDENCE / CANDIDATE tickers since 2026-11-25: MetricDuck 3 accessions, Massive 8-K Disclosures 4 rows on the same 3; all Noise (AX COO retirement already read; STC Q4 dividend $0.55; KRT buyback +$10M to $25M and a "business update regarding new chain account wins").
- **HALO:** the 2026-11-30 date was the opening of the UK trial window. [2026] EWHC 1838 (Pat), Mellor J, 2026-07-20 (https://caselaw.nationalarchives.gov.uk/ewhc/pat/2026/1838): only EP 347 remains (Halozyme submitted to revocation of EP 622); trial "listed to begin in a window starting on 23 November 2026", "a current estimate of 15 days". Start not confirmed by any source found; no judgment; no HALO 8-K. `next_event_date` moved to **2026-12-18 (est.)**, the likely end of trial; the judgment is reserved after that, date unknown.
- **Macro regime as of 2026-12-01 (`python3 tools/macro_regime.py`):** 10Y 4.93% (2026-11-30; 52nd percentile since 1953; +92bp in 12 months, 85th percentile), 2s10s +19bp, 3M-10Y +61bp; CPI 3.72% YoY (2026-09, stale 62 days), core PCE 3.26% (2026-10), real 10Y 1.21%, 1-year expected inflation 3.04% (2026-11), unemployment 4.1% (2026-10), Sahm 0.00pp. **SOFR − IORB +13bp on 2026-11-30**, which switches on `funding_stress` and the STRESS playbook; it is one month-end print (+2bp and +4bp on 2026-11-23/24), so read it as month-end until a mid-month print confirms (lessons 2026-12-01 observation). Flags on: rates_high, inflation_sticky, term_premium_steep, funding_stress, oil_shock (stale), low_vol (stale). Active playbooks: STRESS, HIGH_RATES_STICKY_INFLATION. 155-year analogs (rates rising + CPI 3–5%): 10 episodes, median 3-year CAGR +7.4%, 10th percentile −8.7%, median worst fall −15.4%; closest eras 2000-04, 2023-08, 1997-02.
- **Cross-asset pulse (tape 2026-11-25 → 2026-12-01, 3 dates):** SPY +3.1%, HYG/IEF 0.8422 (+1.3%, risk-on), IWM/SPY 0.3728 (−0.6%), USO +2.6%, GLD +1.0%, UUP +1.0%, TLT −2.9%. Weakest XLP −1.9%, XLV −1.6%, XLRE −0.7%; strongest XLK +6.3%, XLC +5.2%, XLI +4.3%. Spot VIX not on plan.
- **Market pulse 2026-12-01 vs 2026-11-30:** 6,072 liquid names; 63 down ≥ 8%, 235 up ≥ 8%; median +0.27%. Extreme air-pockets (−15% or worse on ≥ 3x volume), cause **not checked**, leads only: CBRZ −34.3% ($50.7M), PCVX −23.1% ($796.8M), APLZ −20.3%, YARW −17.3%, DBI −16.7%. PCVX is a clinical biotech (facet F) — a possible lead once the cause is cited.
- **Next Discovery Facet:** none has run. Today (Tuesday) the weekly calibration took the Tier 2 slot (`DAILY_ROUTINE.md` step 7). **Thursday 2026-12-03 runs facet B** (regime favours B, C, D, G; STRESS playbook adds caution, never a gate), then A. Check `tools/discovery.py seen` first; end with `python3 tools/discrepancy.py triage`; log with `tools/discovery.py add`.
- **Compounder scorecard:** GNTX 55 (T3); 46 of 47 `Unscored`.
- **Risk (calibration section 8, hypothetical book of 13 valued names, 56% weight):** engine Bad cases cost −28.5%; crisis templates 1973-74 −16.8%, 2000-02 −16.4%, 2008 −19.7%, 2022 −7.8%. One cluster at |ρ| ≥ 0.60: SEIC + TROW.
- **Pre-flight:** `python3 tools/session_guard.py --expect-branch claude/cool-brown-mganav` now also prints `MISSED SESSIONS` (new 2026-12-01).

## Next work, in order
1. **KURA: full `valuation-3y` report before the 2026-12-12 ASH readout (est.; 11 days on 2026-12-01).** Confirm the abstract number, session date and time on the ASH program (2026-11-04 joint Kura / Kyowa Kirin release: Oral #66, Session 617, 2026-12-12 10:45 a.m. CST). Cash and burn from the Q3 10-Q (0001193125-26-455455). Implied move ±17.7% (grade B, upper bound, `screens/2026-11-27-kura-implied-move/`); re-measure if a December weekly exists. Biotech model with `chance_source`, `cost_after_year3_mn`, years 3-5 of the drawdown from MetricDuck, 2% cap, full ethics search set, `tools/base_rates.py KURA`. If it can't be finished before 2026-12-12, write why in the daily report.
2. **Thursday 2026-12-03: discovery facet B** (above).
3. **HALO:** check on or after 2026-12-18 whether the trial ended and a judgment is out (National Archives caselaw site; 8-K sweep `material_litigation`). Keep NOT_ENOUGH_EVIDENCE until the royalty step-down size is found.
4. **TIPT: check the net-cash case** (cash and investments $910.0M vs market value $640.4M, 10-Q 0001393726-26-000056): every liability, years 3-5 of the drawdown, then `valuation-3y` plus `coverage/TIPT/sotp.json` (Small-Cap Tier on trading, 2% cap).
5. **GNTX: measure the options-implied move by 2026-12-30** (Q4 results 2027-01-29, est.).
6. **STC and KRT: value with `valuation-3y`.** STC needs tangible book per share from the 10-Q and years 3-5 of its drawdown; KRT needs the cause of its fall from $54.68 (2026-10-05) to $29.59 (2026-11-20) first: start with the 2026-11-30 8-K (0001758021-26-000040, chain account wins, buyback to $25M).
7. **JKHY: full `valuation-3y` report** (owner FCF yield 5.4% + growth 7.5% = 12.9% vs the 15% hurdle; 5-year worst 2-year fall −35.9%; legal note in the 10-K unread).
8. **Base-rate review (advisory):** at each name's next refresh answer why the Bad case exits above Gordon-fair P/TBV (ACGL +50%, AX +63%, HCI +59%, NMIH +28%); MSFT needs a "Base rate:" line or a rebuilt Expected case (exit FCF yield 3.12% < r_f − 1% = 3.93%; top-decile revenue path; +828bp FCF margin).
9. **AII:** closest without a window (5.1% above buy-below); watch for new evidence (Q4 print, reserve development).
10. **NVDA and KLIC:** find the causes of their large falls before re-valuing.
11. **Legacy re-values and EIKN:** PCTY, DHR, GRBK; EIKN drawdown then value (biotech, Small-Cap Tier).
12. **ACGL and AX:** full reports (first passes).
13. **NMIH:** implied move by 2027-01-10; FHFA MI-cancellation guidance.
14. **Candidates not valued:** QNST, ZION, JANX, WVE, FICO.

## Discovery & Pruning candidates
- **Staged discovery names:** none. Full history in `watchlist/discovery_log.csv` (lens yield in calibration section 3: B 8 of 12 promoted, C 1/4, D 3/6, E 3/4, G 1/2, H 0/3; A and F not run).
- **Leads from today's pulse (cause not checked, not a view):** PCVX −23.1% on 5.9x volume, CBRZ −34.3% on 28x.
- **Still not judged from the 2026-11-28 Form 4 pass:** DOX, ENOV; UPBD and RM need the predatory-lending check first.
- **Weekly Top-3 Conviction (engine: compounded return, then worst case; nomination only, none is a BUY):** GNTX 12.6%/yr compounded, worst −33% (T3, 55); AII 9.0%/yr, worst −39% (Unscored); NMIH 7.6%/yr, worst −41% (Unscored).
- **Bottom-2 prune nominations (for the user):** DECK (5-year worst 2-year fall at least −65.3%: a window needs 4.38x Bad-case asymmetry) and NFLX (at least −75.0%: 6.08x). Both stay `LEGACY_REVALUE` until you decide. Among valued names the weakest are MSFT (−11.9%/yr compounded at $475.46) and HCI (−2.2%/yr); both are price, not thesis, so not nominated.

## Open decisions for the user
1. **Prune DECK and NFLX?** (nominated 2026-11-28, repeated by today's calibration.) Pruning changes their status only; rows stay.
2. **Funding-stress threshold at month-end:** keep SOFR − IORB ≥ 10bp on any print (it fired on the 2026-11-30 month-end print, +13bp), or ignore the last and first business day of a month? The threshold is unchanged until you decide.

Decided earlier and in force (no need to ask again): Gate 4 strict (2026-11-26); ethics precedent rule 42; widened universe; locked judgment thresholds; 2-year daily bars; base rates advisory; JKHY accepted; HCI hold cleared; Massive upgrade declined for now; the 2026-11-25 policies permanent (rule 57).

**User action (not a decision), second reminder:** step 1 of the scheduled prompt still fetches and merges `claude/gifted-mayer-dma6a6`, which is not on the remote; drop it. Also check why the task did not run (or did not push) for 2026-11-30.

## Known gaps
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
- **No 2026-11-30 close in the repo** (the run was missed): `history.csv` and `bars_2y/` skip that date; the day move in today's pulse uses Massive's 2026-11-30 grouped bar directly.
- **Funding history is short:** SOFR − IORB has a handful of prints in `macro/snapshots.csv`, so a month-end effect can't be measured yet.
- **Expansion blitz gaps:** the 9 new candidates carry 2-year drawdowns only (years 3-5 to pull when valued); DECK's 5-year figure is a bound; REIT AFFO (FCF proxy) and financial P/TBV (P/B proxy) are triage proxies; HIG and EOG to re-screen after their officer transitions; `tools/report_pdf.py` needs `python3 -m pip install markdown` in a fresh container.
- floir.gov, dataprotection.ie and Violation Tracker pages could not be fetched from these sessions.
- HALO: the size of the royalty cut at rHuPH20 patent expiry (US drop in 2029 per the company) is not in the filings.
- A fresh container lacks numpy/pandas: run `python3 -m pip install -r requirements.txt` in the repo root before the root test suite (`tests/test_desk.py`).
- Watch: the ACCC case against Microsoft; Remitly's AUSTRAC investigation; the Axos UFB Direct suits; the SEI Rubicon suits.

## Today (2026-12-01)
- Scheduled run 2026-12-02 08:13 New York on the 2026-12-01 close. `git fetch` of the gone `claude/gifted-mayer-dma6a6` failed; fetched and merged `main` (already up to date). `session_guard` exit 0. Connectors 4/4.
- Closes for all 46 listed names (LONN not US-listed) from the 2026-12-01 grouped bar; `tools/daily_watch.py`: 13 valued, 0 data problems, 13 history rows; **no BUY**. 22-ETF tape (22 rows), `tools/update_bars.py` (14 bars). Massive 10 calls; every table dropped.
- Alerts worked: GNTX and AII NO BUY PRICE (no window; nothing new); TROW and MSFT above trim (not held); HALO EVENT PASSED → recorded and re-dated (Tier 1 step); KURA event in 11 days (implied move measured; not valued: Next work 1).
- SEC sweep (watermark above): 2 new accessions, both Noise.
- Weekly steps owed by the missed Monday: macro snapshot (5 Fed calls; `macro/snapshots.csv` +43 rows, 1 revision: labor market) and calibration (`python3 tools/calibration_audit.py`): hit rate none yet (0 of 16 live predictions scored, none past due); 2 of 13 names with a window; base-rate notes unchanged; research all inside 30 days; Top-3 / Bottom-2 above.
- **Weekly look back (causes):** toward a buy since 2026-11-24, all on price, no model change: MSFT −9.0 pts (fell from $532.02 on 2026-10-20 to $475.29, MetricDuck; cause not checked, still +104.7% above buy-below), ACGL −5.4, NMIH −5.4, SLDE −4.6, AII −3.3. Away: RELY +13.4 pts (+9.1 price, the rest the rebuilt model), TROW +8.4, HCI +8.1 (model rebuilt; price −2.1), MIAX +6.0. No event was scored this week.
- Code: 9 repo-state tests that pinned 2026-11-27 data rewritten as invariants (they failed on today's appended, correct data); `tools/session_guard.py` MISSED SESSIONS check + `MissedSessionsTest`; `DAILY_ROUTINE.md` step 0 line. Lessons entry 2026-12-01.
