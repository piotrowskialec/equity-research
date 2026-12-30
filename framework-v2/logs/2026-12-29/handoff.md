# Handoff: market date 2026-12-29, start here next run

*Standalone. Written 2026-12-30 ~09:00 New York by the scheduled daily run on `claude/cool-brown-mganav` (merged `origin/main`: already up to date; `origin/claude/gifted-mayer-dma6a6` still missing on the remote, thirtieth run in a row; the combined fetch failed, refs fetched on their own). Replaces the 2026-12-28 handoff (in git history, commit 8d0e2a8). Research only, not advice.*

## Today
- **Closes for 2026-12-29** (`watchlist/prices/2026-12-29.csv`, 52 names; LONN, MKTX absent as before). Connectors passed (`connectors.md`).
- **New filings since 2026-12-29 (covered names):** none (`list_recent_filings`, 43 tickers, to 2026-12-30 07:45 ET).
- **Board at the 2026-12-29 closes: 0 UNDERVALUED, 28 FAIRLY VALUED, 15 OVERVALUED** (43 names, OSPN included). One verdict changed on the new close: **PCTY FAIRLY VALUED → OVERVALUED\*** (25.2% → 24.5%, price $181.01 → $182.40; on the threshold). Top: YELP 73%\*, GNTX 59%, KURA 57%, NMIH 53%, AII 52%, ZION 49%, DECK 48%.
- **OSPN valued (first time): OVERVALUED, 16%.** $27.05 vs median $16.25, 80% range $8.99-$30.85 (growth model, cost of equity 10.06%, beta 1.0 default).
  - fcf0 $30.782M (TTM FCF after stock pay, less interest on cash): EV/fcf0 **31.1x**, up from ~8.3x at the 2026-03-27 low ($10.165; the stock is +166% since).
  - Growth: 9M revenue +5.6% includes Build38 and Nok Nok and FX; organic ~3-4% (est.). ARR $195.5M +9%; FY2026 guide $254-258M revenue.
  - Correlation 0 / 1: 7% / 21%, the verdict holds. Levers: multiples +20% alone gives 25% (the line); all generous together 40%; a year-3 multiple held at ~30x gives 51%. No lever reaches UNDERVALUED.
  - Eligibility: SEC, FTC, state AG and CFPB web searches: nothing in the last 3 years (2020 revenue overstatement led to a private class action only). No hold.
- `terminal.py check`: PASS (22 + 38 tests).

## Next work, in order
1. **Daily:** after 16:15 New York on 2026-12-30, save the closes and re-run the board. 2027-01-01 is a market holiday (expect 0 bars).
2. **Value candidates** with `valuation-3y`: next `CANDIDATE` in `master.csv` (MLI, SSD, XZO, CRUS, DFIN).
3. **OSPN follow-ups:** a peer EV/FCF-after-stock-pay table (the year-3 multiple is the weakest input); measured beta; FY2026 results ~2027-02-25 (est.) with FY2027 guidance: re-value.
4. **EIKN, GRBK, DHR, DECK, PCTY, NFLX, DUOL, KLIC follow-ups:** as in the 2026-12-28 and 2026-12-25 handoffs (git history, commits 8d0e2a8 and 48b2e13).
5. **Beta:** KLIC, DUOL, DECK and DHR use measured betas; GRBK keeps 1.0; OSPN, EIKN, NFLX, PCTY, YELP, ADSK, FICO, NVDA still use 1.0.
6. Items 2-16 of the 2026-12-18 handoff stand unchanged.

## Open decisions for the user (1-15 unchanged from 2026-12-28)
1. **QNST: do-not-call consent order** (since 2026-12-15). FAIRLY VALUED, 41%.
2. **O: gambling exposure** (since 2026-12-13): gaming 3.1% of ABR. OVERVALUED\*.
3. **NVDA: open government investigations** (since 2026-12-11). FAIRLY VALUED\*.
4. **KRT: CBP EAPA 7796 evasion finding** (since 2026-12-07). OVERVALUED.
5. **STC: TDI order 2025-9573** (since 2026-12-06). FAIRLY VALUED\*.
6. **SBC's patient-loan book** (since 2026-12-01). OVERVALUED\*.
7. **Risk-free rate:** keep 5.06% fixed, or refresh weekly (due since 2026-12-07; not changed).
8. **v3 judgment parameters** (input correlation 0.6; thresholds 75% / 25%).
9. **Scheduled prompt:** drop `claude/gifted-mayer-dma6a6` from the fetch list (ref gone; the combined fetch fails).
10. **Beta method:** measured for KLIC, DUOL, DECK, DHR; default 1.0 elsewhere. Adopt for all names?
11. **PCTY's Texas unlicensed-money-transmission order** classified as not deceptive (for information).
12. **DHR: open DOJ investigation of acquired Masimo.** Agree with no hold, or set one?
13. **Rule 46 tool missing:** `tools/session_guard.py` is not in the repo; branch check done by hand (`git ls-remote`: `claude/cool-pascal-jsq98z`, `claude/sleepy-pascal-6ngg48` and `muse/integration-2026-12-19` exist; not merged).
14. **Homebuilders on normalized FCF** (GRBK at 0.59x book): keep the FCF basis, or allow a book-based cross-model?
15. **Biotech raise price per catalyst outcome** (EIKN).
