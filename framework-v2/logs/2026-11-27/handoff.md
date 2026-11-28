# Handoff: 2026-11-27, start here next run

*Standalone: this note replaces `logs/2026-11-25/handoff.md` (which holds the 2026-11-25 and 2026-11-26 detail). Each run writes the next note from this one: keep what is still true, drop what is finished, add the day (`watchlist/README.md` step 8).*

## Where things stand
- **Watchlist:** 37 names in `watchlist/master.csv`; 12 valued. Latest daily report: `watchlist/daily/2026-11-27.md` (closes from `watchlist/prices/2026-11-27.csv`): **no BUY**.
- **Buy windows:** only MIAX ($32.51–35.21; close $37.85, 7.5% above) and RELY ($19.58–20.57; close $21.84, 6.2% above) can become a BUY at some price. The other 10 can't with today's Bad cases. Gate 4 stays strict (user decision 2026-11-26): never loosen a Bad case to open a window.
- **Ethics:** no open questions. User precedent (rule 42): claims-handling and data-protection legal-basis findings are not deceptive practice unless the decision says the company misled people.
- **Holds left:** HCI (sum-of-parts for the Exzeo stake), ACGL and AX (first pass only).
- **Daily run:** the scheduled task ran for the first time with both connectors on 2026-11-27 (evening): MetricDuck and Massive both passed the connector check.

## Next work, in order
1. **HALO:** European patent trial vs Merck on 2026-11-30. Record the outcome when known (a news/company release; HALO is not valued, so there is no scorecard prediction to score, only a note in `master.csv` and the daily report). The royalty step-down size is still undisclosed (checked 2026-11-27: Q3 10-Q revenue note, FY2025 10-K risk factors, Q3 call Q&A); keep it NOT_ENOUGH_EVIDENCE until a size is found.
2. **KURA:** ASH 2026 oral presentations in early December. Confirm the date, measure the options-implied move, and value it before the data.
3. **NVDA and KLIC:** find the causes of their large recent falls before re-valuing them.
4. **HCI:** sum-of-parts check for the Exzeo stake (its only hold).
5. **ACGL and AX:** full reports (both are first passes).
6. **NMIH:** measure the implied move by 2027-01-10; watch the FHFA guidance on mortgage-insurance cancellation.
7. **Candidates not valued:** QNST, ZION, JANX, WVE, FICO (see `master.csv` next steps).

## Open decisions for the user
- Carried from the 2026-11-25 handoff; no later note records an answer:
  - confirm the 5%/yr compounded-return floor in `config/framework.yaml`;
  - confirm the screen's calls: commodity producers treated as cyclical, not growth; pawn and buy-now-pay-later lenders banned.

## Known gaps
- No analyst-estimate source connected; ClinicalTrials.gov and FDA site access untested.
- Massive options snapshots and the earnings calendar are not on the plan (rule 20); several calendar rows have `MISSING` implied moves.
- floir.gov, dataprotection.ie and Violation Tracker pages could not be fetched from these sessions.
- HALO: size of the royalty cut at rHuPH20 patent expiry (2027 US, others into 2029) is not in the filings.
- A fresh container lacks numpy/pandas: run `python3 -m pip install -r requirements.txt` in the repo root before the root test suite (`tests/test_desk.py`).
- Watch: the ACCC case against Microsoft; Remitly's AUSTRAC investigation; the Axos UFB Direct suits; the SEI Rubicon suits.

## Today (2026-11-27)
- Earlier session: found why the daily run did nothing on 2026-11-26 (no connectors on the scheduled task); made the run compound (handoff, step record, kept notes, `tools/check_daily.py`, lessons rule 43); added the weekly look back.
- Evening scheduled run: connectors passed; saved 36 closes (LONN not US-listed, expected); `tools/daily_watch.py` ran with 0 data problems. No BUY; no big or one-day moves; no event passed. HALO event in 3 days (not valued).
- Step forward: HALO royalty step-down size searched in the filings and the Q3 call; not disclosed. `master.csv` HALO `next_step` updated.
- Mistakes: none found.
- Weekly look back: not due (first trading day of the week is Monday 2026-11-30).
