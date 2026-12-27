# Handoff: market date 2026-12-25 (Sunday run 2026-12-27), start here next run

*Standalone. Written 2026-12-27 ~08:45 New York by the scheduled daily run on `claude/cool-brown-mganav` (merged `origin/main`: already up to date; `origin/claude/gifted-mayer-dma6a6` still missing on the remote, twenty-seventh run in a row; the combined fetch failed, refs fetched on their own). Replaces the Saturday 2026-12-26 handoff for this market date (that run valued DECK; its text is in git history, commit 70d3d9f). Research only, not advice.*

## Today
- **No new session:** market date still 2026-12-25 (Christmas holiday, confirmed 2026-12-26). Board still at the 2026-12-24 closes. Connectors passed (`connectors.md`).
- **New filings since 2026-12-24 (covered names):** none (`list_recent_filings`; newest filing in the feed accepted 2026-12-23).
- **DHR valued (first time): OVERVALUED\*, 23%** (13% at correlation 0, **28% at 1: FAIRLY VALUED there**, so the verdict rests on the correlation judgment). $239.49 vs median $188.61, 80% range $120.38-$276.64 (growth model, measured beta 0.85, cost of equity 9.31%).
  - Pro forma for Masimo (closed 2026-06-10, $9.8bn) and StatLab (2026-09-28, $1.4bn cash): revenue0 $26,891M (ESTIMATE), fcf0 $5,275M (19.6%) = TTM FCF 5,727 − stock pay 329 + acquired FCF at 12% (ESTIMATE) 154 − full-year Masimo debt interest 142 − after-tax interest on cash 135. Net debt $22,200M incl. StatLab. 703.53M shares. EV/fcf0 **36.1x** (~25x at the 2026-05-15 low of $161.92).
  - Expected case (35%): +5%/+6% growth, 21% margin, 32x → $227 today. Bad (20%): $106.
  - Levers: multiples +20% 44%, margins +2 pts 34%, Bad 10% 28% (each flips to FAIRLY VALUED); multiples −20% 3%; all generous 57%. None reaches UNDERVALUED. Top drivers: multiple (+0.92), margin (+0.82).
  - Eligibility: SEC, FTC, state-AG, CFPB, DOJ (Masimo) searches: no regulator finding of deception. Open DOJ False Claims Act / grand-jury investigation of Masimo's Rad-G recall and returns (company's possible loss $5M-$40M): **noted, not set as a hold** (see question 12).
- **Board at the 2026-12-24 closes: 0 UNDERVALUED, 29 FAIRLY VALUED, 11 OVERVALUED.** Top: YELP 71%\*, GNTX 58%, KURA 57%, AII 52%, NMIH 52%, ZION 48%. DHR 32nd.
- `terminal.py check`: PASS (22 + 38 tests).

## Next work, in order
1. **Daily:** Monday 2026-12-28 morning `market_date.py` returns 2026-12-25 (holiday): no new closes; run the filing check and value a candidate. Next closes: 2026-12-28 after 16:15 New York.
2. **Value candidates** with `valuation-3y`: next `CANDIDATE` in `master.csv` (GRBK, EIKN, OSPN, MLI, SSD, XZO, CRUS, DFIN).
3. **DHR follow-ups:** pull Masimo's own last-year FCF (cik 0000937556) to replace the 12% estimate; read the DEF 14A and the CEO-transition 8-Ks; source DHR's all-time high (only 2021-08-25..09-15 read); the Apple judgment ($818M with interest, under appeal) is not counted; Q4 2026 results ~2027-01-27 (est.): re-value.
4. **DECK follow-ups:** source UGG's past fashion cycles; read the DEF 14A; remaining IEEPA refunds; Q3 FY2027 results ~2027-01-28 (est.).
5. **PCTY, NFLX, DUOL, KLIC follow-ups:** as in the 2026-12-24 and 2026-12-23 handoffs.
6. **Beta:** KLIC, DUOL, DECK and DHR use measured betas; NFLX, PCTY, YELP, ADSK, FICO, NVDA still use 1.0.
7. Items 2-16 of the 2026-12-18 handoff stand unchanged.

## Open decisions for the user (1-11 unchanged from 2026-12-24)
1. **QNST: do-not-call consent order** (since 2026-12-15). FAIRLY VALUED, 39%.
2. **O: gambling exposure** (since 2026-12-13): gaming 3.1% of ABR. OVERVALUED\*.
3. **NVDA: open government investigations** (since 2026-12-11). FAIRLY VALUED\*.
4. **KRT: CBP EAPA 7796 evasion finding** (since 2026-12-07). OVERVALUED.
5. **STC: TDI order 2025-9573** (since 2026-12-06). FAIRLY VALUED\*.
6. **SBC's patient-loan book** (since 2026-12-01). OVERVALUED.
7. **Risk-free rate:** keep 5.06% fixed, or refresh weekly (due since 2026-12-07; not changed).
8. **v3 judgment parameters** (input correlation 0.6; thresholds 75% / 25%).
9. **Scheduled prompt:** drop `claude/gifted-mayer-dma6a6` from the fetch list (ref gone; the combined fetch fails).
10. **Beta method:** measured for KLIC, DUOL, DECK, DHR; default 1.0 elsewhere. Adopt for all names?
11. **PCTY's Texas unlicensed-money-transmission order** classified as not deceptive (for information).
12. **DHR (new): open DOJ investigation of acquired Masimo** (Rad-G recall and returns; False Claims Act CID 2024, grand-jury subpoena 2026-02-27; possible loss $5M-$40M). Treated as eligible without a hold because it is an open investigation of one acquired unit, not a finding, unlike NVDA's whole-company investigations. Agree, or set a hold?
13. **Rule 46 tool missing:** `tools/session_guard.py` (lessons rule 46) is not in the repo; the branch check was done by hand (`git ls-remote`: `claude/cool-pascal-jsq98z`, last commit 2026-12-03, and `muse/integration-2026-12-19`, 2026-12-20, both older than 48 hours, so nothing to merge). Restore the tool or retire the rule?
