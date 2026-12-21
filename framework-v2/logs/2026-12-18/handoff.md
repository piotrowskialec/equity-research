# Handoff: market date 2026-12-18 (Monday pre-market run 2026-12-21), start here next run

*Standalone. Written 2026-12-21 ~08:40 New York by the scheduled daily run on `claude/cool-brown-mganav` (merged `origin/main`: already up to date; `origin/claude/gifted-mayer-dma6a6` still missing on the remote, twenty-first run in a row; the combined fetch failed, each ref fetched on its own). Replaces the Sunday 2026-12-20 handoff for this market date. Research only, not advice.*

## Today
- **No new session** (market date still 2026-12-18; New York was pre-market). Connectors passed (`connectors.md`, Monday section). No new prices file.
- **New filings since 2026-12-18 (covered names + ADSK):** only STC's 8-K 0001104659-26-139152, already read on 2026-12-19. No model change.
- **ADSK valued (first time): FAIRLY VALUED, 44%.** $222.76 vs median $210.04, 80% range $120.00-$342.07 (growth model). Correlation 0 / 1: 41% / 47%, the verdict holds.
  - fcf0 $1,938.17M (23.2% of the FY2027 revenue guide midpoint $8,367.5M): FY2027 FCF guide midpoint 2,737.5 - intangible purchases 128 (ESTIMATE) - stock pay 712.95 + after-tax net interest 41.62. EV/fcf0 25.5x.
  - MaintainX bought 2026-08-03 for $3,538M net of cash; net debt now $2,568M (notes $3,500M + CP $1,000M - cash $1,901M). Present value of after-tax net interest, $233.05M, taken out as an adjustment (2026-12-20 lesson).
  - Organic constant-currency growth about 12-13% (ESTIMATE: MaintainX at most ~$35M of Q3 revenue; Q3 +17% reported, +14% cc).
  - Levers: year-3 multiples -20% gives 26% (one point above OVERVALUED); +20% gives 59%; Bad 15% / Expected 43% gives 54%; beta 1.3 gives 41%. None near UNDERVALUED. Top driver: the year-3 multiple (+0.91).
  - Eligibility: SEC (self-reported 2024 FCF-practices probe) closed 2025-08-19 and the US Attorney 2025-08-21 with no finding; FTC, state AGs, CFPB, BIS/OFAC searched one by one, nothing. Securities class action dismissed with prejudice, on appeal. No hold.
- **Board at the 2026-12-18 closes: 0 UNDERVALUED, 28 FAIRLY VALUED, 6 OVERVALUED.** Top: YELP 74%\*, GNTX 60%, KURA 57%, NMIH 57%, AII 51%, ZION 51%; ADSK 11th (44%).
- `terminal.py check`: PASS (22 + 38 tests).

## Next work, in order
1. **Daily:** next run after 16:15 New York on Monday 2026-12-21. Save `watchlist/prices/2026-12-21.csv`, run `list_recent_filings` for covered names since 2026-12-18 first, then `python3 terminal.py board`.
2. **WVE:** look for the WVE-006 600 mg multidose data (due 4Q 2026) and the registrational trial start. Option strikes are MISSING. Re-value at FY2026 results (~2027-02-26, est.).
3. **Filing audit (from the 2026-12-17 lesson, not yet done):** for every covered name, list filings since the 10-Q its model rests on and confirm each is in `sources.md`. Start with YELP (74%), GNTX, NMIH, KURA, AII, ZION, and SPG/VEEV near 25%.
4. **JANX follow-ups:** one ethics search per regulator; read the 2026-04-28 5.02 8-K; option strikes (MISSING); re-value after the JANX007 data (1H 2027).
5. **YELP:** measure a beta (model uses default 1.00); Q4 results ~2027-02-12 (est.).
6. **Weekly risk-free rate, due since 2026-12-07.** 5.06% was user-set on 2026-12-02. Confirm with the user before overwriting. Not changed today.
7. **ZION follow-ups:** AOCI accretion schedule; exact loan total; affiliate ethics searches by name; re-value at Q4 results (~2027-01-19, est.).
8. **KURA after ASH (2026-12-14):** record the data; re-value only if it changes the frontline chance or the peak-sales evidence.
9. **Value candidates** with `valuation-3y`: next `CANDIDATE` in `master.csv` (KLIC: check whether +81% growth is a cycle peak first; then DUOL, NFLX, PCTY, ...).
9a. **ADSK:** explain the 2026-01-07..02-23 (-26%) and 2026-06-01..22 (-24%) falls (not checked); read the 2026-04-24 5.02 8-K; measure a beta; MaintainX revenue if disclosed; re-value at Q4 FY2027 results (~2027-02-25, est.) with the first FY2028 guide.
9b. **FICO:** watch for the FHFA single-grid effective date and the calendar-2027 mortgage pricing. Read the Q4 FY2026 call for the mortgage revenue share. Explain the 2026-03-10..12 and 2026-10-26 falls. Measure a beta. Re-value at Q1 FY2027 results (~2027-01-28, est.).
9c. **STC interest gap:** at STC's next refresh, subtract the present value of after-tax interest (2026-12-20 lesson).
10. **QNST, SPG, NVDA follow-ups:** as in the 2026-12-17 handoff (HomeBuddy revenue, NOL expiry, Hudson docket; SPG debt ladder; NVDA leases note and beta).
11. **Rebuild ACGL and AX** from the latest 10-Q (first-pass models).
12. **HALO:** record the end of the UK trial on EP 347 (~2026-12-18, est.).
13. **O:** UPREIT reorganization effective ~2027-01-01; check the closing 8-K.
14. **Re-value at results:** ZION (~2027-01-19, est.), SEIC and MSFT (~2027-01-27), FICO (~2027-01-28, est.), GNTX (2027-01-29, est.), SPG (~2027-02-01, est.), JKHY (~2027-02-02, est.), STC and QNST (~2027-02-04, est.), YELP (~2027-02-12, est.), HST (~2027-02-17, est.), ADSK and NVDA (~2027-02-25, est.), JANX and WVE (~2027-02-26, est.), VEEV (~2027-03-03, est.), GAP and TIPT (~2027-03-05, est.), KRT (~2027-03-11, est.), LULU (~2027-03-18, est.).
15. **KRT:** the auditor-change 8-K (Item 4.01, 2026-03-17), not yet read.
16. **Leads not yet judged:** DOX, ENOV (Form 4). UPBD and RM need the predatory-lending check first.

## Open decisions for the user
1. **QNST: do-not-call consent order** (since 2026-12-15): exclude, or clear as telemarketing compliance. FAIRLY VALUED, 38%.
2. **O: gambling exposure** (since 2026-12-13): gaming 3.1% of ABR. FAIRLY VALUED\*.
3. **NVDA: open government investigations** (since 2026-12-11). FAIRLY VALUED\*.
4. **KRT: CBP EAPA 7796 evasion finding** (since 2026-12-07). OVERVALUED.
5. **STC: TDI order 2025-9573** (since 2026-12-06). FAIRLY VALUED\*.
6. **SBC's patient-loan book** (since 2026-12-01). OVERVALUED.
7. **Risk-free rate:** keep 5.06% fixed, or refresh weekly from the 10-year.
8. **v3 judgment parameters** (input correlation 0.6; thresholds 75% / 25%).
9. **Scheduled prompt:** drop `claude/gifted-mayer-dma6a6` from the fetch list (ref gone; the combined fetch fails and also blocks the branch's own fetch).
