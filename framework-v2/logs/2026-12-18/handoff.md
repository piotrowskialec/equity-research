# Handoff: market date 2026-12-18 (Sunday run 2026-12-20), start here next run

*Standalone. Written 2026-12-20 ~08:30 New York by the scheduled daily run on `claude/cool-brown-mganav` (merged `origin/main`: already up to date; `origin/claude/gifted-mayer-dma6a6` still missing on the remote, twentieth run in a row; the combined fetch failed, each ref fetched on its own). Replaces the Saturday 2026-12-19 handoff for this market date. Research only, not advice.*

## Today
- **No new session** (market date still 2026-12-18). Connectors passed (`connectors.md`, Sunday section). No new prices file.
- **New filings since 2026-12-18 (covered names):** only STC's 8-K 0001104659-26-139152 (director resignation), already read on 2026-12-19. No model change.
- **FICO valued (first time): FAIRLY VALUED, 36%.** $633.16 vs median $498.46, 80% range $196.24-$1,069.75 (growth model). Correlation 0 / 1: 28% / 40%, the verdict holds.
  - The price is -66% from $1,874 (2025-10-07). The biggest fall, -27% on 2026-09-29, followed the FHFA's statement that Fannie and Freddie will price FICO Classic and VantageScore 4.0 on one grid (no effective date yet).
  - FY2026: revenue $2,534.9M (+27%), FCF after stock pay with after-tax interest added back $1,018.4M (40.2%). Net debt $4,989.8M after $3.0bn of debt-funded buybacks. EV/FCF 18.3x.
  - No FY2027 guidance: calendar-2027 "bespoke" mortgage pricing is still being negotiated. Mortgage originations were ~58% of Scores revenue in Q4 (secondary source); the FY2026 mortgage revenue of ~$826M is an ESTIMATE.
  - Adjustments: the $65M antitrust settlement accrual, and **$579.65M of present-value after-tax interest**. The engine keeps unlevered FCF as cash, so interest paid has to come out (new lesson; STC has the same gap).
  - Levers: year-3 multiples -20% gives 23% (OVERVALUED); +20% gives 49%; Bad 15% gives 44%. None comes near UNDERVALUED. The top driver is the year-3 multiple (+0.89).
  - Eligibility: SEC, CFPB, FTC, state AGs and DOJ were each searched on their own. No deceptive-practice finding. Open matters are antitrust only: a Florida AG CID (2026-07-01), the 2020 DOJ civil investigation, Hawley letters, and a private $65M class settlement with no admission. No hold.
- **Board at the 2026-12-18 closes: 0 UNDERVALUED, 27 FAIRLY VALUED, 6 OVERVALUED.** Top: YELP 74%\*, GNTX 60%, KURA 57%, NMIH 57%, AII 51%, ZION 51%; FICO 18th (36%).
- `terminal.py check`: PASS (22 + 38 tests).

## Next work, in order
1. **Daily:** next run after 16:15 New York on Monday 2026-12-21. Save `watchlist/prices/2026-12-21.csv`, run `list_recent_filings` for covered names since 2026-12-18 first, then `python3 terminal.py board`.
2. **WVE:** look for the WVE-006 600 mg multidose data (due 4Q 2026) and the registrational trial start. Both bear on the one input that moves the verdict. Option strikes are MISSING. Re-value at FY2026 results (~2027-02-26, est.).
3. **Filing audit (from the 2026-12-17 lesson, not yet done):** for every covered name, list filings since the 10-Q its model rests on and confirm each is in `sources.md`. Start with YELP (74%), GNTX, NMIH, KURA, AII, ZION, and SPG/VEEV near 25%.
4. **JANX follow-ups:** one ethics search per regulator; read the 2026-04-28 5.02 8-K; option strikes (MISSING); re-value after the JANX007 data (1H 2027).
5. **YELP:** measure a beta (model uses default 1.00); Q4 results ~2027-02-12 (est.).
6. **Weekly risk-free rate, due since 2026-12-07.** 5.06% was user-set on 2026-12-02. Confirm with the user before overwriting. Not changed today.
7. **ZION follow-ups:** AOCI accretion schedule; exact loan total; affiliate ethics searches by name; re-value at Q4 results (~2027-01-19, est.).
8. **KURA after ASH (2026-12-14):** record the data; re-value only if it changes the frontline chance or the peak-sales evidence.
9. **Value candidates** with `valuation-3y`: next `CANDIDATE` in `master.csv` (ADSK, then KLIC, ...).
9a. **FICO:** watch for the FHFA single-grid effective date and the calendar-2027 mortgage pricing (Preferred Program deals). Read the Q4 FY2026 call for the mortgage revenue share (only a secondary source so far). Explain the 2026-03-10..12 and 2026-10-26 falls, which are not yet explained. Measure a beta. Re-value at Q1 FY2027 results (~2027-01-28, est.).
9b. **STC interest gap:** at STC's next refresh, subtract the present value of after-tax interest (2026-12-20 lesson).
10. **QNST, SPG, NVDA follow-ups:** as in the 2026-12-17 handoff (HomeBuddy revenue, NOL expiry, Hudson docket; SPG debt ladder; NVDA leases note and beta).
11. **Rebuild ACGL and AX** from the latest 10-Q (first-pass models).
12. **HALO:** record the end of the UK trial on EP 347 (~2026-12-18, est.).
13. **O:** UPREIT reorganization effective ~2027-01-01; check the closing 8-K.
14. **Re-value at results:** ZION (~2027-01-19, est.), SEIC and MSFT (~2027-01-27), GNTX (2027-01-29, est.), SPG (~2027-02-01, est.), JKHY (~2027-02-02, est.), STC and QNST (~2027-02-04, est.), YELP (~2027-02-12, est.), HST (~2027-02-17, est.), NVDA (~2027-02-25, est.), JANX and WVE (~2027-02-26, est.), VEEV (~2027-03-03, est.), GAP (~2027-03-05, est.), KRT (~2027-03-11, est.), LULU (~2027-03-18, est.), TIPT (~2027-03-05, est.).
15. **KRT:** the auditor-change 8-K (Item 4.01, 2026-03-17), not yet read.
16. **Leads not yet judged:** DOX, ENOV (Form 4). UPBD and RM need the predatory-lending check first.

## Open decisions for the user
1. **QNST: do-not-call consent order** (since 2026-12-15): exclude, or clear as telemarketing compliance. FAIRLY VALUED, 38%.
2. **O: gambling exposure** (since 2026-12-13): gaming 3.1% of ABR. FAIRLY VALUED\*, 30%.
3. **NVDA: open government investigations** (since 2026-12-11). FAIRLY VALUED\*, 28%.
4. **KRT: CBP EAPA 7796 evasion finding** (since 2026-12-07). OVERVALUED, 19%.
5. **STC: TDI order 2025-9573** (since 2026-12-06). FAIRLY VALUED\*, 29%.
6. **SBC's patient-loan book** (since 2026-12-01). OVERVALUED, 16%.
7. **Risk-free rate:** keep 5.06% fixed, or refresh weekly from the 10-year.
8. **v3 judgment parameters** (input correlation 0.6; thresholds 75% / 25%).
9. **Scheduled prompt:** drop `claude/gifted-mayer-dma6a6` from the fetch list (ref gone; the combined fetch fails).
