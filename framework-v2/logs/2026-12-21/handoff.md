# Handoff: market date 2026-12-21 (Tuesday pre-market run 2026-12-22), start here next run

*Standalone. Written 2026-12-22 ~08:30 New York by the scheduled daily run on `claude/cool-brown-mganav` (merged `origin/main`: already up to date; `origin/claude/gifted-mayer-dma6a6` still missing on the remote, twenty-second run in a row; the combined fetch failed, refs fetched on their own). Research only, not advice.*

## Today
- **Closes saved:** `watchlist/prices/2026-12-21.csv` (Massive grouped bar, 52 tickers). Connectors passed (`connectors.md`).
- **New filings since 2026-12-18 (covered names):** only STC's 8-K 0001104659-26-139152, already read on 2026-12-19. No model change.
- **KLIC valued (first time): OVERVALUED, 19%.** $60.62 vs median $37.18, 80% range $18.88-$72.00 (growth model on 5-year normalized owner FCF). Correlation 0 / 1: 9% / 23%, the verdict holds.
  - The master.csv question ("is +81% a cycle peak?"): the evidence says an upswing near its top. FY2026 revenue $1,182.9M (+80.9%) after FY2023 fell 50.6%; Q4 run-rate $1.64bn is above the FY2021 peak; Q1 FY2027 guide flat at $410M; ball bonders +162%; 56.3% of revenue to China-headquartered customers; backlog $720M.
  - fcf0 $108.82M = 9.20% (FY2022-26 owner FCF after stock pay and after-tax interest income ÷ revenue) × FY2026 revenue. Net cash $517.0M, no debt. EV/fcf0 25.1x.
  - Beta measured for the first time from Massive weekly bars: raw 1.68 vs SPY (2 years), Blume-adjusted 1.45 in the model; cost of equity 12.31%.
  - Levers: beta 1.0 22%; multiples +20% 27%; margins +3 points 31%; beta 1.0 + Bad 15%/Expected 45% + multiples +20% together 37%. Top driver: year-3 margin (+0.95).
  - Stock -55% from its $135.80 high (week of 2026-06-28); -20.8% the week of the Q4 release (secondary sources only).
  - Eligibility: SEC and BIS web searches found nothing; 10-K legal proceedings routine. FTC / state AG searches not done one by one (B2B equipment; open follow-up). No hold.
- **Board at the 2026-12-21 closes: 0 UNDERVALUED, 29 FAIRLY VALUED, 6 OVERVALUED.** Top: YELP 71%\* (was 74%), GNTX 60%, KURA 57%, NMIH 55%, AII 54%, LULU 51%; KLIC 31st (19%).
- `terminal.py check`: PASS (22 + 38 tests).

## Next work, in order
1. **Daily:** next run after 16:15 New York on Tuesday 2026-12-22. Save `watchlist/prices/2026-12-22.csv`, run `list_recent_filings` for covered names since 2026-12-21 first, then `python3 terminal.py board`. Thursday 2026-12-24 is a half day and Friday 2026-12-25 a holiday (expect 0 rows).
2. **Value candidates** with `valuation-3y`: next `CANDIDATE` in `master.csv` (DUOL, NFLX, PCTY, DECK, DHR, GRBK, EIKN, OSPN, MLI, SSD, XZO, CRUS, DFIN).
3. **KLIC follow-ups:** FTC and state-AG searches one by one; explain the 2024-12..2025-03 fall (-44%); re-value at Q1 FY2027 results (~2027-02-04, est.) with bookings and the Q2 guide.
4. **Beta:** KLIC is the first model with a measured beta (Massive weekly bars vs SPY, Blume-adjusted). The same method can serve YELP, ADSK, FICO, NVDA (open "measure a beta" items).
5. Items 2-16 of the 2026-12-18 handoff stand unchanged (WVE data, filing audit, JANX, YELP, risk-free rate, ZION, KURA, ADSK, FICO, STC interest gap, QNST/SPG/NVDA, ACGL/AX rebuild, HALO, O, results calendar, KRT, leads).

## Open decisions for the user
1. **QNST: do-not-call consent order** (since 2026-12-15): exclude, or clear as telemarketing compliance. FAIRLY VALUED, 38%.
2. **O: gambling exposure** (since 2026-12-13): gaming 3.1% of ABR. FAIRLY VALUED\*.
3. **NVDA: open government investigations** (since 2026-12-11). FAIRLY VALUED\*.
4. **KRT: CBP EAPA 7796 evasion finding** (since 2026-12-07). OVERVALUED.
5. **STC: TDI order 2025-9573** (since 2026-12-06). FAIRLY VALUED\*.
6. **SBC's patient-loan book** (since 2026-12-01). OVERVALUED.
7. **Risk-free rate:** keep 5.06% fixed, or refresh weekly from the 10-year (weekly refresh due since 2026-12-07; not changed).
8. **v3 judgment parameters** (input correlation 0.6; thresholds 75% / 25%).
9. **Scheduled prompt:** drop `claude/gifted-mayer-dma6a6` from the fetch list (ref gone; the combined fetch fails).
10. **Beta method:** measured (Blume-adjusted, 2-year weekly vs SPY) for KLIC; default 1.0 elsewhere. Adopt for all names, or keep 1.0 as the default?
