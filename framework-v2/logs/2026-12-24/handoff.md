# Handoff: market date 2026-12-24 (Friday holiday run 2026-12-25), start here next run

*Standalone. Written 2026-12-25 ~08:45 New York by the scheduled daily run on `claude/cool-brown-mganav` (merged `origin/main`: already up to date; `origin/claude/gifted-mayer-dma6a6` still missing on the remote, twenty-fifth run in a row; the combined fetch failed, refs fetched on their own). Research only, not advice.*

## Today
- **Closes saved:** `watchlist/prices/2026-12-24.csv` (Massive grouped bar, half-day session, 52 tickers). Connectors passed (`connectors.md`). No move over 4% (largest: ETOR +3.7%, EVER +3.1%).
- **New filings since 2026-12-23 (covered names):** none (`list_recent_filings`).
- **Verdict change:** O FAIRLY VALUED\* (26%) → **OVERVALUED\*** (24%) on a price move; no model change.
- **PCTY valued (first time): FAIRLY VALUED\*, 26%** (one point above OVERVALUED; 16% at correlation 0 = OVERVALUED, 29% at 1). $179.185 vs median $135.00, 80% range $75.04-$225.86 (growth model, beta 1.0).
  - fcf0 $220.696M (12.16% of TTM revenue $1,814.8M) = company FCF 416.734 − stock pay 144.065 − deferred-tax add-back above normal 50.779 (ESTIMATE: One Big Beautiful Bill Act accelerated deductions) − after-tax interest on cash 1.194. Net cash $63.3M; 53.721M diluted shares; EV/fcf0 43.3x.
  - Client-fund float: changes run through financing, so OCF is not inflated; float interest $117.85M TTM (6.5% of revenue) is rate-sensitive.
  - Levers: multiples −20% 11%; +20% 40%; beta 1.3 23%; Bad 35% 20%; no tax strip 27%; all generous 59%. Top drivers: multiple (+0.88), margin (+0.87).
  - Stock fell −50% (2025-07-29 → 2026-04-10) and rose +87% back; causes not checked.
  - Eligibility: **Texas Dept. of Banking Consent Order 2025-026** (2025-12-10): unlicensed money transmission via payroll services, $318,750 penalty, licence application required. Read in full: licensing statutes only, no deception finding. Classified not deceptive; no hold. Reported to the user for information. SEC, FTC, CFPB, state-AG searches: nothing.
- **Board at the 2026-12-24 closes: 0 UNDERVALUED, 28 FAIRLY VALUED, 10 OVERVALUED.** Top: YELP 71%\*, GNTX 58%, KURA 57%, AII 52%, NMIH 52%, ZION 48%. PCTY 28th.
- `terminal.py check`: PASS (22 + 38 tests).

## Next work, in order
1. **Daily:** Friday 2026-12-25 is a holiday (expect 0 rows: no prices file). Monday 2026-12-28 morning `market_date.py` still returns 2026-12-24 (no new session): run the filing check and value a candidate. Next closes: 2026-12-28 after 16:15 New York.
2. **Value candidates** with `valuation-3y`: next `CANDIDATE` in `master.csv` (DECK, DHR, GRBK, EIKN, OSPN, MLI, SSD, XZO, CRUS, DFIN).
3. **PCTY follow-ups:** name the FY2025 acquisition (goodwill $108.9M → $343.1M) and its revenue; whether the deferred-tax catch-up is complete (Q2 10-Q); Texas licence status; other states' money-transmitter registers; cause of the 2025-2026 fall and rebound; a measured beta; re-value at Q2 FY2027 (~2027-02-05, est.).
4. **NFLX, DUOL, KLIC follow-ups:** as in the 2026-12-23 handoff.
5. **Beta:** KLIC and DUOL use measured betas; NFLX, PCTY, YELP, ADSK, FICO, NVDA still use 1.0.
6. Items 2-16 of the 2026-12-18 handoff stand unchanged (WVE data, filing audit, JANX, YELP, risk-free rate, ZION, KURA, ADSK, FICO, STC interest gap, QNST/SPG/NVDA, ACGL/AX rebuild, HALO, O, results calendar, KRT, leads).

## Open decisions for the user
1. **QNST: do-not-call consent order** (since 2026-12-15): exclude, or clear as telemarketing compliance. FAIRLY VALUED, 39%.
2. **O: gambling exposure** (since 2026-12-13): gaming 3.1% of ABR. Now OVERVALUED\*.
3. **NVDA: open government investigations** (since 2026-12-11). FAIRLY VALUED\*.
4. **KRT: CBP EAPA 7796 evasion finding** (since 2026-12-07). OVERVALUED.
5. **STC: TDI order 2025-9573** (since 2026-12-06). FAIRLY VALUED\*.
6. **SBC's patient-loan book** (since 2026-12-01). OVERVALUED.
7. **Risk-free rate:** keep 5.06% fixed, or refresh weekly from the 10-year (weekly refresh due since 2026-12-07; not changed).
8. **v3 judgment parameters** (input correlation 0.6; thresholds 75% / 25%).
9. **Scheduled prompt:** drop `claude/gifted-mayer-dma6a6` from the fetch list (ref gone; the combined fetch fails).
10. **Beta method:** measured for KLIC and DUOL; default 1.0 elsewhere. Adopt for all names, or keep 1.0?
11. **New, for information: PCTY's Texas unlicensed-money-transmission order** classified as not deceptive (licensing only). Say so if you want licensing findings held like QNST/STC.
