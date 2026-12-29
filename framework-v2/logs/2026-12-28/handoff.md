# Handoff: market date 2026-12-28, start here next run

*Standalone. Written 2026-12-29 ~08:45 New York by the scheduled daily run on `claude/cool-brown-mganav` (merged `origin/main`: already up to date; `origin/claude/gifted-mayer-dma6a6` still missing on the remote, twenty-ninth run in a row; the combined fetch failed, refs fetched on their own). Replaces the 2026-12-25 handoff (in git history). Research only, not advice.*

## Today
- **First new closes since 2026-12-24** (`watchlist/prices/2026-12-28.csv`, 52 names; LONN, MKTX absent as before). Connectors passed (`connectors.md`).
- **New filings since 2026-12-26 (covered names):** none (`list_recent_filings`, 45 tickers, to 2026-12-29 07:45 ET).
- **Board at the 2026-12-28 closes: 0 UNDERVALUED, 29 FAIRLY VALUED, 13 OVERVALUED** (42 names). No verdict changed on the new closes. Top: YELP 73%\*, GNTX 58%, KURA 57%, AII 52%, NMIH 52%, ZION 48%, MIAX 48%.
- **EIKN valued (first time): OVERVALUED, 21%.** $5.55 vs median $1.79, 80% range $1.10-$6.99 (biotech model, cost of equity 10.06%).
  - Cash $461.7M at 2026-09-30 (~$387M at year end, est.); burn ~$340M a year (est.; runway guide "into Q1 2028"); needs ~$650M before year 3: at $4.72 (15% discount, est.) that is 137.7M new shares, 2.5x today's count.
  - Catalyst: TeLuRide-006 (EIK1001 melanoma) interim for advancement to Phase 3, 1H 2027 (default Phase 2 pass 28.9%). Fail branches (72%) are worth $1.10-2.31.
  - Stock fell 24% on the full TeLuRide-005 NSCLC data (2026-10-26, $7.24 → $5.535).
  - Levers: one at a time stays OVERVALUED except a raise priced after success (29%, FAIRLY VALUED); raise at $5.55 + burn $300M + costs after year 3 halved + NSCLC peak $4,000M together give **UNDERVALUED 82%**. The verdict rests on the raise, the burn and the NSCLC peak together.
  - Eligibility: SEC, FDA, FTC and California AG web searches: nothing found. No hold.
- `terminal.py check`: PASS (22 + 38 tests).

## Next work, in order
1. **Daily:** after 16:15 New York on 2026-12-29, save the closes and re-run the board.
2. **Value candidates** with `valuation-3y`: next `CANDIDATE` in `master.csv` (OSPN, MLI, SSD, XZO, CRUS, DFIN).
3. **EIKN follow-ups:** Seven and Eight royalty rate (FY2025 10-K "License and Collaboration Agreements"); option strikes; FDA warning-letter database directly; any financing or ATM; Q4 10-K ~2027-03 (est.); TeLuRide-006 interim 1H 2027: re-value.
4. **GRBK, DHR, DECK, PCTY, NFLX, DUOL, KLIC follow-ups:** as in the 2026-12-25 handoff (git history, commit 48b2e13).
5. **Beta:** KLIC, DUOL, DECK and DHR use measured betas; GRBK keeps 1.0; EIKN, NFLX, PCTY, YELP, ADSK, FICO, NVDA still use 1.0.
6. Items 2-16 of the 2026-12-18 handoff stand unchanged.

## Open decisions for the user (1-14 unchanged from 2026-12-28)
1. **QNST: do-not-call consent order** (since 2026-12-15). FAIRLY VALUED, 41%.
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
12. **DHR: open DOJ investigation of acquired Masimo.** Agree with no hold, or set one?
13. **Rule 46 tool missing:** `tools/session_guard.py` is not in the repo; branch check done by hand (`git ls-remote`: `claude/cool-pascal-jsq98z`, `claude/sleepy-pascal-6ngg48` and `muse/integration-2026-12-19` exist; not merged).
14. **Homebuilders on normalized FCF** (GRBK at 0.59x book): keep the FCF basis, or allow a book-based cross-model?
15. **New: biotech raise price.** The engine uses one raise price in every branch, so a company that must raise before year 3 (EIKN: 2.5x its share count) is understated after success and overstated after failure. Allow a raise price per catalyst outcome?
