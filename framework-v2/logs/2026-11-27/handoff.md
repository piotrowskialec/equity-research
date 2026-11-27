# Handoff: 2026-11-27, start here next run

*Standalone: this note replaces `logs/2026-11-25/handoff.md` (which holds the 2026-11-25 and 2026-11-26 detail). Each run writes the next note from this one: keep what is still true, drop what is finished, add the day (`watchlist/README.md` step 8).*

## Where things stand
- **Watchlist:** 37 names in `watchlist/master.csv`; 12 valued. The last daily report with closes is `watchlist/daily/2026-11-25.md`: no BUY. 2026-11-26 was Thanksgiving (no close; the scheduled run also failed for lack of connectors).
- **Buy windows:** only MIAX ($32.51–35.21) and RELY ($19.58–20.57) can become a BUY at some price. The other 10 can't with today's Bad cases. Gate 4 stays strict (user decision 2026-11-26): never loosen a Bad case to open a window.
- **Ethics:** no open questions. User precedent (rule 42): claims-handling and data-protection legal-basis findings are not deceptive practice unless the decision says the company misled people.
- **Holds left:** HCI (sum-of-parts for the Exzeo stake), ACGL and AX (first pass only).
- **Daily run:** the scheduled task's prompt was rewritten on 2026-11-27 so each run writes the next handoff and must pass `tools/check_daily.py`. It still needs the user to turn on the Massive and MetricDuck connectors for it in claude.ai; until then it stops at the connector check.

## Next work, in order
1. **HALO:** European patent trial vs Merck on 2026-11-30. Not valued (royalty step-down size on the 2027/2029 patent expiries is undisclosed). Record the outcome when known, and value it if the step-down size is found.
2. **KURA:** ASH 2026 oral presentations in early December. Confirm the date, measure the options-implied move, and value it before the data.
3. **NVDA and KLIC:** find the causes of their large recent falls before re-valuing them.
4. **HCI:** sum-of-parts check for the Exzeo stake (its only hold).
5. **ACGL and AX:** full reports (both are first passes).
6. **NMIH:** measure the implied move by 2027-01-10; watch the FHFA guidance on mortgage-insurance cancellation.
7. **Candidates not valued:** QNST, ZION, JANX, WVE, FICO (see `master.csv` next steps).

## Open decisions for the user
- Turn on Massive and MetricDuck for the scheduled task "Equity research: daily watchlist" in claude.ai, and select the `equity-research` environment with this repo.
- Carried from the 2026-11-25 handoff; no later note records an answer:
  - confirm the 5%/yr compounded-return floor in `config/framework.yaml`;
  - confirm the screen's calls: commodity producers treated as cyclical, not growth; pawn and buy-now-pay-later lenders banned.

## Known gaps
- No analyst-estimate source connected; ClinicalTrials.gov and FDA site access untested.
- Massive options snapshots and the earnings calendar are not on the plan (rule 20); several calendar rows have `MISSING` implied moves.
- floir.gov, dataprotection.ie and Violation Tracker pages could not be fetched from these sessions.
- Watch: the ACCC case against Microsoft; Remitly's AUSTRAC investigation; the Axos UFB Direct suits; the SEI Rubicon suits.

## Today (2026-11-27)
- Found why the daily run did nothing on 2026-11-26: the scheduled task had no connectors saved on it (and no repo checkout). The scheduling tool can't attach connectors here, so the user turns them on in claude.ai.
- Made the run compound: it now writes this handoff, records the step it took, keeps hand-written report sections on a re-run, and is blocked from committing by `tools/check_daily.py` if any of that is missing (lessons rule 43).
- Weekly look back added (first trading day of each week).
