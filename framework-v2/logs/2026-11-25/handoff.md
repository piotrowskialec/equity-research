# Handoff: end of 2026-11-25, start here next session

## Where things stand
- **Engine:** audited and fixed (PR #22, merged): implied-move formula, growth-model cash and buybacks, decision gates in the engine, biotech and financial model fixes. 32 tests pass.
- **Screen:** `screens/2026-11-25-candidates/` on branch `claude/cool-brown-mganav` (not yet merged to `main`). Shortlist of 9, no ratings yet.
- **Watchlist:** 7 names from 2026-11-24, all WATCH (`portfolio/watchlist.md`). RELY and MIAX are blocked until their bad cases are rebuilt.
- **Lessons:** `../docs/lessons-learned.md` now opens with 20 standing rules. Read them first.

## Late update (2026-11-25): valuation-3y audited before its first run
- The engine now has 7 gates: added `hold_reason` (HCI is held until a sum-of-parts check) and "implied move known before an event within 30 days". It prints the 20%-lower-multiples run automatically. A missing `payout_ratio` is critical. Biotech defaults come only from the config. 36 tests pass.
- Every model file now needs `next_event_date` and `next_event_basis` (added to the 7 existing models).
- The skill and the report template were rewritten to match. The first full run should follow the skill exactly.

## Start-of-session steps
1. Run `tools/connector_check.md` (MetricDuck, Massive).
2. Merge or open a PR for the 2026-11-25 screen branch if the user wants it on `main`.
3. Refresh prices for the 9 shortlisted names: the screen used 2026-11-23/24 closes.

## Next work, in order
1. **KURA first:** ASH 2026 oral presentations are in early December (inside 30 days). Pull the options-implied move and value it before the data.
2. **Full 3-year valuations** (`valuation-3y`) for the other 8: EVER, QNST, HALO, ACGL, AX, ZION, JANX, WVE. For each: rebuild FCF from the company reconciliation, `worst_drawdown_2y` from Massive closes, tangible book for the financials, ethics check, then `python3 -m engine`.
3. **Rebuild the bad cases** for RELY (−45% vs a real −55% fall) and MIAX (−34% vs −48%).

## Open decisions for the user
- Confirm the 5%/yr compounded-return floor in `config/framework.yaml`.
- Confirm the screen's judgment calls: commodity producers treated as cyclical, not growth; pawn and buy-now-pay-later lenders banned.

## Known gaps
- Debt and cash missing from the screen for NBIX, DUOL, FRSH.
- Organic growth not measured for the acquisition names (OMC could be revisited).
- No analyst-estimate source connected; ClinicalTrials.gov and FDA site access untested.

## Later on 2026-11-25: MSFT run and skill fixes
- **MSFT valued** (`coverage/MSFT/`): WATCH, buy below $232.19 vs $496.13. Failed gates: buy-below, compounded return, analyst hold (ethics). The Expected path alone needs a 30.7% year-3 margin (or 63.0x) to return 15% a year.
- **Skill fixed from the run** (lessons rules 21–24):
  - scenario build sheet before the first run, and logged input changes;
  - multiples converted to our FCF basis;
  - `tools/check_report.py` must pass;
  - seven logged ethics searches, with an unclear finding going to the user;
  - one-off-adjusted surprise score;
  - dividends above FCF;
  - investment-phase companies;
  - scripted `prices.csv`;
  - measure-by date for the implied move.
- **MSFT report corrected:** the multiples were called "generous" but are below history on a like-for-like basis (49.5–61.1x). The post-run Bad-case change is now logged.
- **User decisions:**
  - classify the Irish DPC / LinkedIn GDPR finding;
  - whether to finish MSFT's SEC, CFPB and state ethics searches (the rating is WATCH on price either way).

## Later on 2026-11-25: "best ticker now" run
- **Answer given: no BUY today.**
  - **EVER (full report):** WATCH, buy below $23.19 vs $27.53. Expected 8.6% a year, compounded 1.3%. The screen's 12.5% yield was flattered by an expiring tax shield.
  - **ACGL (first pass):** WATCH, buy below $81.79; compounded 3.2%. Ethics hold: an undated $5M NY penalty needs classifying.
  - **AX (first pass):** WATCH, buy below $66.33; compounded 2.3%.
  - **HALO:** not enough evidence. Patents behind its royalties expire in 2027 and 2029, and the royalty step-down size is undisclosed.
- **Not valued:**
  - QNST and ZION;
  - JANX, WVE and KURA (biotech);
  - RELY and MIAX: their 2026-11-24 reports show higher compounded returns (9.9%, 10.3%), but their Bad cases still fail the drawdown gate. Rebuild before trusting.
- **User decisions:** classify the Arch $5M NY penalty once its date and type are found (the Violation Tracker host is blocked here).
- **"Diamond" screen (same day):**
  - NMIH (mortgage insurer) is the best name found: WATCH, but it passes 6 of 7 gates, including compounded return (6.0%/yr).
  - Buy below $32.89 vs $39.33.
  - Watch: FHFA guidance on the 2026-10-22 mortgage-insurance cancellation Executive Order, and Q4 results ~2027-02-09.
- **Code fixes (same day):**
  - drawdown gate needs 5 years of history;
  - string dates in `decide()`;
  - `tools/check_coverage.py`, `tools/drawdown.py`, `tools/csvrow.py`;
  - engine prints dividends;
  - `check_report.py` reads `projection.csv` and cited files.
  - All reports trace and all coverage matches the engine; both checks run in CI.
- **Still to do:** pull 5-year drawdowns for MSFT, RELY, AII, HCI, SEIC, MIAX, TROW, SLDE. Each now fails gate 4 on 2 years of history.
- **Daily watchlist (same day):**
  - `framework-v2/watchlist/` holds `master.csv` (37 names ever researched), daily prices, daily reports and `history.csv`.
  - Run with `python3 tools/daily_watch.py`; the routine is in `watchlist/README.md`.
  - First run (2026-11-24 closes): no BUY. Nearest: RELY +0.1%, MIAX +4.0% and AII +8.4% above buy-below, all blocked by the drawdown gate (2 years of history).
  - HALO's patent trial is 2026-11-30.

## 2026-11-26: 5-year drawdowns, buy windows
- **5-year drawdowns for all 12 valued names.**
  - Bad cases rebuilt for RELY, HCI, TROW and MIAX; update reports `report-2026-11-26.md`.
  - AII, MIAX and SLDE use their listing dates.
- **Buy windows:** only **MIAX ($32.51–35.21)** and **RELY ($19.58–20.57)** can become a BUY at some price. The other 10 can't with today's Bad cases.
  - **Question for the user:** should gate 4 compare the Bad case to the historical fall from today's price, or stay strict?
- **Daily run 2026-11-25 done:** no BUY. RELY and MIAX are 5–7% above their windows. HALO's patent trial is 2026-11-30.
- **Unvalued names have 2-year drawdowns in `master.csv`.** Big recent falls (NVDA −47.5% in six weeks to 2026-11-20, KLIC −59%, WVE −88%): causes not yet checked.
- **Next steps:**
  - classify the ACGL and MSFT ethics questions (user);
  - value KURA before ASH;
  - find the cause of the NVDA and KLIC falls before re-valuing them.
- **User decision (2026-11-26): the drawdown gate (gate 4) stays strict.**
  - Only MIAX and RELY have buy windows.
  - The other 10 stay WATCH until new evidence changes their Bad case.
  - Bad cases are never loosened to open a window.

## 2026-11-26 (later): the open agenda
- **Ethics: both questions are with the user. Neither is decided here.**
  - **MSFT / LinkedIn:** Irish DPC decision IN-18-08-3, notified 2024-10-22, under appeal. Summaries describe no valid legal basis (Article 6), unclear information to users (Articles 13 and 14) and a fairness breach (Article 5(1)(a)). None says LinkedIn misled anyone. The decision text could not be fetched. `hold_reason` restated as the question; update report `coverage/MSFT/report-2026-11-26.md`. Rating unchanged (WATCH on price).
  - **ACGL:** extended search found no record of the $5M NY penalty. Violation Tracker and NY DFS could not be fetched. Hold kept.
  - **To finish either:** someone reads the decision (DPC summary PDF, linked in `coverage/MSFT/sources.md`) or the Violation Tracker record, or the user decides.
- **Environment:** a personal `equity-research` environment allowing dataprotection.ie, www.dfs.ny.gov and violationtracker.goodjobsfirst.org was created, and this session moved onto it. The fetch tool still could not resolve those hosts, and a direct download was refused.
- **Stale rows fixed:** 7 `master.csv` rows still asked for finished drawdowns, and 4 pointed at superseded reports. `check_coverage.py` now checks `master.csv` rows.
- **`update_report.py`:** supports updates with no scenario change (`--section`), and same-day re-runs no longer update themselves.
- **Connectors on the daily task:** still none. Only the user can add them (see the final message of this session).
- **Next steps:** the user's two ethics answers; value KURA before ASH; find the causes of the NVDA and KLIC falls.

## 2026-11-26 (later): NMIH re-run
- **NMIH: WATCH, buy below $32.88, and no buy window.** Price $39.46 (2026-11-25); expected 8.2%/yr; compounded 5.8%/yr. Only the buy-below gate fails. No price passes every gate: the Bad case matches the real −42% fall only above $38.35. Report: `coverage/NMIH/report-2026-11-26.md`.
- **Fixed:**
  - the price-history gap (2023-07 → 2024-11);
  - tangible book with intangibles;
  - dividends confirmed $0;
  - all seven ethics searches (none found);
  - event basis;
  - earnings score;
  - a wrong "buy at $32.89" claim.
- **Calendar:** `our_view` is now synced and checked by tools; 7 rows rewritten.
- **Next steps:** measure the NMIH implied move by 2027-01-10; watch the FHFA cancellation-pilot details; the user's two ethics answers (MSFT, ACGL).

## 2026-11-26 (later): skill audit after the NMIH report
- **Same mistakes elsewhere, now fixed:**
  - Buy window now stated in all 10 latest reports. AII, SEIC, SLDE and EVER implied a buy at buy-below; corrected.
  - Update reports written: `report-2026-11-26.md` for AII, SEIC, SLDE and EVER; `report-2026-11-26b.md` for TROW, HCI, MSFT, RELY and MIAX.
- **Ethics:**
  - RELY and MIAX fully searched: no finding. Watch the AUSTRAC investigation of RELY's Australian arm.
  - AII, HCI, SEIC, SLDE, TROW: hold until the SEC, FTC, CFPB and attorney general searches are done.
  - MSFT: still has three searches outstanding.
- **Drawdowns:** ACGL, AX and EVER re-verified over contiguous windows; figures unchanged.
- **New checks:** `check_coverage.py` rules 8–10. Update reports never overwrite. PDFs come from `tools/report_pdf.py`.
- **Next steps:**
  - the ethics searches for the five held names, then MSFT's;
  - the user's two ethics answers (MSFT, ACGL);
  - KURA before ASH;
  - the NMIH implied move by 2027-01-10.

## 2026-11-26 (later): ethics searches done for every held name
- **Cleared:**
  - AII, SEIC, TROW: holds removed;
  - ACGL: the $5M penalty is the 2019 DFS order, expired; still a first pass;
  - AX: no regulator finding; first pass;
  - RELY, MIAX: done earlier.
- **Questions for the user (holds kept):**
  1. SLDE: Florida OIR's $250,000 consent order, 2025-10-29;
  2. HCI: the $150,000 order against TypTap, 2025-08-18; the sum-of-parts check is also still open;
  3. MSFT: the LinkedIn DPC decision.
  Is any of these deceptive practice?
- **Watch:**
  - the ACCC case against Microsoft (Australia);
  - Remitly's AUSTRAC investigation;
  - the UFB Direct rate suits against Axos;
  - the Rubicon custody suits against SEI.
- **Gaps filled:** RELY's CEO change, EVER's Bear Cave report, MIAX's Bermuda and Guernsey regulators.
- **Next steps:** the user's three ethics answers; KURA before ASH; the NMIH implied move by 2027-01-10; HCI's sum-of-parts.

## 2026-11-26 (later): user ethics decisions
- **User decision:** the Slide and TypTap OIR orders and the LinkedIn DPC decision are not deceptive practice. This is now a precedent in the skill (rule 42).
- **Holds left:** HCI (sum-of-parts), ACGL and AX (first pass).
- **No open ethics questions remain.**
- **Watch:** the ACCC case against Microsoft; Remitly's AUSTRAC investigation; the Axos UFB Direct suits; the SEI Rubicon suits.
- **Next steps:** KURA before ASH; the NMIH implied move by 2027-01-10; HCI's sum-of-parts; full reports for ACGL and AX.
