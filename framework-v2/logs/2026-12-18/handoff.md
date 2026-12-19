# Handoff: market date 2026-12-18 (Saturday pre-market run 2026-12-19), start here next run

*Standalone. Written 2026-12-19 ~09:00 New York by the scheduled daily run on `claude/cool-brown-mganav` (merged `origin/main`: already up to date; `origin/claude/gifted-mayer-dma6a6` still missing on the remote, nineteenth run in a row; the combined fetch failed, each ref fetched on its own). Research only, not advice.*

## Today
- **Closes:** `watchlist/prices/2026-12-18.csv` (Massive grouped bar, 52 of 54 tickers, LF). Connectors passed (`connectors.md`). Biggest moves: WVE -11.1%, EIKN -5.1%, KURA -3.4%, JANX -3.1%; OSPN +8.4%, SLDE +4.5%, RELY +4.3%, AII +4.2%.
- **MKTX delisted:** the ICE merger closed on 2026-12-18 (8-K 0001193125-26-502190, Items 2.01/3.01; the shares stopped trading before the open). MKTX was already EXCLUDED; `master.csv` next_step says so. Its row will be missing from every prices file from now on.
- **New filings since 2026-12-17:** STC 8-K (0001104659-26-139152): director Manolo Sanchez resigned 2026-12-16, board cut to ten. No model change. AX and SBC 8-Ks were read before.
- **WVE valued (first time): FAIRLY VALUED, 29%.** $2.755 vs median $1.43, 80% range $0.99-$6.73 (biotech model, six discrete outcomes).
  - Cash $431.0M at 2026-09-30 (runway into 3Q 2028, company). The model burns ~$250M a year (estimate), so it raises $400M at $2.40 (estimate) before year 3.
  - 29% is WVE-007's Phase 2 pass chance: every WVE-007 fail branch ($0.99-1.77) is below the price, every success branch ($4.16-8.66) above it.
  - **The decisive lever:** WVE-006 (AATD, full rights back from GSK in Feb 2026; FDA agreed a biomarker-based accelerated path) at the Phase 3 chance gives UNDERVALUED (82%). At the Phase 2 default it stays FAIRLY VALUED. The registrational trial hasn't started, so no override: not enough evidence. A WVE-007 peak of $1.5bn gives OVERVALUED (21%).
  - Moves: +16.1% on 12-17 (no company news; secondary sources point to a market rally), -11.1% on 12-18. No 8-K since 2026-11-18.
  - Eligibility: SEC, FDA warning letters, OPDP, FTC, state AGs each searched on their own. Nothing found. A private law firm investigation (2026-05) is not a finding.
- **Board at the 2026-12-18 closes: 0 UNDERVALUED, 26 FAIRLY VALUED, 6 OVERVALUED** (SPG\* 24%, KRT, SBC, JANX 13%, HST, MSFT). JANX moved 0% to 13% on the one-cent knife edge noted yesterday (price $10.16 now below its best outcome). Top: YELP 74%\*, GNTX 60%, KURA 57%, NMIH 57%, AII 51%, ZION 51%.
- `terminal.py check`: PASS (22 + 38 tests).

## Next work, in order
1. **Daily:** next run after 16:15 New York on Monday 2026-12-21 (a weekend run uses 2026-12-18 and changes nothing). Save `watchlist/prices/2026-12-21.csv`, run `list_recent_filings` for covered names since 2026-12-18 first, then `python3 terminal.py board`.
2. **WVE:** look for the WVE-006 600 mg multidose data (due 4Q 2026) and the registrational trial start. Both bear on the one input that moves the verdict. Option strikes are MISSING. Re-value at FY2026 results (~2027-02-26, est.).
3. **Filing audit (from the 2026-12-17 lesson, not yet done):** for every covered name, list filings since the 10-Q its model rests on and confirm each is in `sources.md`. Start with YELP (74%), GNTX, NMIH, KURA, AII, ZION, and SPG/VEEV near 25%.
4. **JANX follow-ups:** one ethics search per regulator; read the 2026-04-28 5.02 8-K; option strikes (MISSING); re-value after the JANX007 data (1H 2027).
5. **YELP:** measure a beta (model uses default 1.00); Q4 results ~2027-02-12 (est.).
6. **Weekly risk-free rate, due since 2026-12-07.** 5.06% was user-set on 2026-12-02. Confirm with the user before overwriting. Not changed today.
7. **ZION follow-ups:** AOCI accretion schedule; exact loan total; affiliate ethics searches by name; re-value at Q4 results (~2027-01-19, est.).
8. **KURA after ASH (2026-12-14):** record the data; re-value only if it changes the frontline chance or the peak-sales evidence.
9. **Value candidates** with `valuation-3y`: next `CANDIDATE` in `master.csv` (FICO, then ADSK, ...).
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
