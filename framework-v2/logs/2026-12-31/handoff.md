# Handoff: market date 2026-12-31, start here next run

*Standalone. Written 2027-01-01 ~08:30 New York by the scheduled daily run on `claude/cool-brown-mganav` (merged `origin/main`: already up to date; `origin/claude/gifted-mayer-dma6a6` still missing on the remote, thirty-second run in a row; the combined fetch failed, refs fetched on their own). Replaces the 2026-12-30 handoff (in git history). Research only, not advice.*

## Today
- **Closes for 2026-12-31** (`watchlist/prices/2026-12-31.csv`, 52 names; LONN, MKTX absent as before). Connectors passed (`connectors.md`).
- **New filings since 2026-12-31 (covered names):** MIAX 8-K Item 5.02 (Shelly Brown's employment agreement renewed to 2027-12-31). Not a fundamental change; no re-value.
- **Board at the 2026-12-31 closes: 0 UNDERVALUED, 31 FAIRLY VALUED, 14 OVERVALUED** (45 names, SSD included). Verdicts changed on the new close, both at the 25% line: **KLIC OVERVALUED\* → FAIRLY VALUED\*** (25%), **SPG OVERVALUED\* → FAIRLY VALUED\*** (24% → 26%). O lost its \* (27% → 32%). Top: YELP 74%\* ($17.57 vs median $24.20, still one point below UNDERVALUED), GNTX 60%, KURA 57%, NMIH 56%, AII 53%, ZION 52%.
- **SSD valued (first time): OVERVALUED\*, 23%.** $177.22 vs median $135.90, 80% range $84.18-$206.40 (growth model on 5-year normalized owner FCF, cost of equity 10.06%, beta 1.0 default).
  - fcf0 $254.94M: FY2021-25 FCF-after-stock-pay margin 10.79% × TTM revenue $2,436.5M, less after-tax interest on $183.3M net cash. EV/fcf0 **27.5x**; on the TTM owner basis (19.3% margin, capex paused at $81M vs ~$103M D&A, a receivables release) 15.2x.
  - Recent sales growth is price (tariff and steel pass-through), not demand; US housing starts falling since 2021 (10-Q).
  - Correlation 0 / 1: 10% / 28%: **the verdict rests on the correlation judgment**. Five single levers each reach FAIRLY VALUED (multiples +20% 39%, margins +2 pts 36%, Bad 15% 28%, beta 0.8 26%, TTM fcf0 25%); all generous together 63%. Nothing reaches UNDERVALUED.
  - Eligibility: SEC, FTC and state AG web searches: nothing in the last 3 years (private data-breach and product class actions only). No hold.
- `terminal.py check`: PASS (22 + 38 tests).

## Next work, in order
1. **Daily:** 2027-01-01 (Friday) is a market holiday: expect 0 bars, no prices file. Next closes: 2027-01-04 (Monday), after 16:15 New York. (The 2026-12-30 handoff said "2027-01-02 (Friday)": wrong, 2027-01-02 is a Saturday.)
2. **Value candidates** with `valuation-3y`: next `CANDIDATE` in `master.csv` (XZO, CRUS, DFIN).
3. **YELP at 74%\*:** one point from UNDERVALUED on the price alone. Re-read its card's correlation-0/1 results and levers before writing any conclusion if it crosses 75% (rule 69).
4. **SSD follow-ups:** FY2026 results ~2027-02-08 (est.): FY2027 capex plan, the January 2027 price rise, steel cost; measured beta; a peer EV/FCF-after-stock-pay table.
5. **MLI, OSPN, EIKN, GRBK, DHR, DECK, PCTY, NFLX, DUOL, KLIC follow-ups:** as in the 2026-12-30, 2026-12-29, 2026-12-28 and 2026-12-25 handoffs (git history).
6. **Beta:** KLIC, DUOL, DECK and DHR use measured betas; GRBK keeps 1.0; SSD, MLI, OSPN, EIKN, NFLX, PCTY, YELP, ADSK, FICO, NVDA still use 1.0.
7. Items 2-16 of the 2026-12-18 handoff stand unchanged.

## Open decisions for the user (unchanged from 2026-12-30)
1. **QNST: do-not-call consent order** (since 2026-12-15). FAIRLY VALUED, 42%.
2. **O: gambling exposure** (since 2026-12-13): gaming 3.1% of ABR. FAIRLY VALUED (32%).
3. **NVDA: open government investigations** (since 2026-12-11). FAIRLY VALUED\*.
4. **KRT: CBP EAPA 7796 evasion finding** (since 2026-12-07). OVERVALUED\*.
5. **STC: TDI order 2025-9573** (since 2026-12-06). FAIRLY VALUED\*.
6. **SBC's patient-loan book** (since 2026-12-01). OVERVALUED\*.
7. **Risk-free rate:** keep 5.06% fixed, or refresh weekly (due since 2026-12-07; not changed).
8. **v3 judgment parameters** (input correlation 0.6; thresholds 75% / 25%).
9. **Scheduled prompt:** drop `claude/gifted-mayer-dma6a6` from the fetch list (ref gone; the combined fetch fails).
10. **Beta method:** measured for KLIC, DUOL, DECK, DHR; default 1.0 elsewhere. Adopt for all names?
11. **PCTY's Texas unlicensed-money-transmission order** classified as not deceptive (for information).
12. **DHR: open DOJ investigation of acquired Masimo.** Agree with no hold, or set one?
13. **Rule 46 tool missing:** `tools/session_guard.py` is not in the repo; branch check done by hand.
14. **Homebuilders on normalized FCF** (GRBK at 0.59x book): keep the FCF basis, or allow a book-based cross-model?
15. **Biotech raise price per catalyst outcome** (EIKN).
