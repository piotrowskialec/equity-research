# Handoff: market date 2026-12-22 (Wednesday pre-market run 2026-12-23), start here next run

*Standalone. Written 2026-12-23 ~08:45 New York by the scheduled daily run on `claude/cool-brown-mganav` (merged `origin/main`: already up to date; `origin/claude/gifted-mayer-dma6a6` still missing on the remote, twenty-third run in a row; the combined fetch failed, refs fetched on their own). Research only, not advice.*

## Today
- **Closes saved:** `watchlist/prices/2026-12-22.csv` (Massive grouped bar, 52 tickers). Connectors passed (`connectors.md`).
- **New filings since 2026-12-21 (covered names):** HCI 8-K 5.02 0001193125-26-506816 (2026-12-22): Owen McGill appointed General Counsel. No financial input; no model change.
- **DUOL valued (first time): OVERVALUED\*, 21%.** $172.66 vs median $124.12, 80% range $71.52-$199.08 (growth model, TTM owner FCF on a full-tax basis). Correlation 0 / 1: 9% / 27%: the verdict rests on the correlation judgment (FAIRLY VALUED at 1).
  - fcf0 $164.86M (13.94% of TTM revenue $1,182.3M) = company FCF 394.5 − stock pay 156.6 − deferred-tax add-back 36.5 − after-tax interest 36.6. DTA $203.6M at 50% added back as a +$101.8M adjustment (ESTIMATE). Net cash $1,484.0M; 50.8M fully diluted shares; EV/fcf0 44.2x.
  - Q3 2026: DAUs +29%, paid subscribers +14%, bookings +12%, revenue +14%; FY2026 guide bookings +12%, revenue +18%, adj. EBITDA 26.5%.
  - Beta measured: raw 1.22 vs SPY (2 years weekly), Blume 1.15; cost of equity 10.81%.
  - Levers: multiples +20% 33%; margins +3 points 31%; Bad 10%/Expected 50% 25%; beta 1.0 + Bad 10%/Expected 50% + multiples +20% together 42%. Top drivers: year-3 margin (+0.88), multiple (+0.87).
  - Stock -84% from $544.93 (May 2025) to $87.89 (April 2026), now +96% off the low.
  - Eligibility: FTC, SEC, state AG (general, PA, CA) and COPPA searches found no finding (the 2025 ed-tech FTC cancellation case is Chegg). Open: a ~$5.0M insurance-funded 2026 settlement (10-Q Note 10) not identified; a securities class action (W.D. Pa., 2026-10-07) is an allegation. No hold.
- **Board at the 2026-12-22 closes: 0 UNDERVALUED, 27 FAIRLY VALUED, 9 OVERVALUED.** Top: YELP 72%\*, GNTX 60%, KURA 57%, NMIH 53%, AII 52%, ZION 51%. KLIC fell 7.2% ($60.62 → $56.27) and is now OVERVALUED\* (23%; 19% at its first card), rank 30. DUOL 31st.
- `terminal.py check`: PASS (22 + 38 tests).

## Next work, in order
1. **Daily:** next run after 16:15 New York on Wednesday 2026-12-23. Save `watchlist/prices/2026-12-23.csv`, run `list_recent_filings` for covered names since 2026-12-22 first, then `python3 terminal.py board`. Thursday 2026-12-24 is a half day and Friday 2026-12-25 a holiday (expect 0 rows).
2. **Value candidates** with `valuation-3y`: next `CANDIDATE` in `master.csv` (NFLX, PCTY, DECK, DHR, GRBK, EIKN, OSPN, MLI, SSD, XZO, CRUS, DFIN).
3. **DUOL follow-ups:** identify the ~$5.0M 2026 settlement (10-Q / 10-K text); split the DTA (carryforwards vs timing) in the tax note; pull Q4 2025-Q2 2026 capitalized software (estimated at Q3 × 4); Q4 2025 interest income (estimated $12.0M); re-value at Q4 results (~2027-02-25, est.) with the 2027 bookings guide.
4. **KLIC follow-ups:** FTC and state-AG searches one by one; explain the 2024-12..2025-03 fall (-44%); re-value at Q1 FY2027 results (~2027-02-04, est.).
5. **Beta:** KLIC and DUOL now use measured betas (Massive weekly bars vs SPY, Blume-adjusted). The same method can serve YELP, ADSK, FICO, NVDA.
6. Items 2-16 of the 2026-12-18 handoff stand unchanged (WVE data, filing audit, JANX, YELP, risk-free rate, ZION, KURA, ADSK, FICO, STC interest gap, QNST/SPG/NVDA, ACGL/AX rebuild, HALO, O, results calendar, KRT, leads).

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
10. **Beta method:** measured (Blume-adjusted, 2-year weekly vs SPY) for KLIC and DUOL; default 1.0 elsewhere. Adopt for all names, or keep 1.0 as the default?
