# Handoff: market date 2026-12-17 (Friday pre-market run 2026-12-18), start here next run

*Standalone. Written 2026-12-18 ~08:30 New York by the scheduled daily run on `claude/cool-brown-mganav` (merged `origin/main`: already up to date; `origin/claude/gifted-mayer-dma6a6` still missing on the remote, eighteenth run in a row; the combined fetch failed, each ref fetched on its own). Research only, not advice.*

## Today
- **Closes:** `watchlist/prices/2026-12-17.csv` (Massive grouped bar, 53 of 54 tickers, LF). Connectors passed (`connectors.md`). Biggest moves: EIKN +17.8%, WVE +16.1%, NVDA +11.8%, KURA +8.0%, SBC +5.6%; FICO -3.8%, SLDE -1.8%.
- **New filings since 2026-12-16:** AX 8-K (0001299709-26-000094, 2026-12-17): $100M added to the buyback authorization (~$46M was left). No model change; logged in `coverage/AX/sources.md`. SBC and HCI 8-Ks were read yesterday.
- **JANX valued (first time): OVERVALUED, 0%.** $10.48 vs median $8.30, 80% range $6.34-$10.48 (biotech model, six discrete outcomes).
  - Trades below today's cash ($945.7M, ~$14.6 a share), but not below year-3 cash after ~$130M a year of burn (estimate), discounted at 10.06%. The fail branches are worth ~$6.35; only success / Good market ($10.48) reaches the price.
  - **Knife edge:** the best outcome equals the price, so 0% would be ~13% one cent lower. Still OVERVALUED either way.
  - Rule-69 levers (`coverage/JANX/sources.md`): JANX007 at Phase 2 chance, burn $100M, half the post-year-3 costs, or JANX007 peak $3bn each give FAIRLY VALUED (29-52%). None gives UNDERVALUED. Not enough evidence that it is undervalued.
  - Eligibility: no regulator finding found, but only one combined search (rule 41 breach, lesson logged). Re-run per regulator at the next refresh.
- **Board at the 2026-12-17 closes: 0 UNDERVALUED, 25 FAIRLY VALUED, 6 OVERVALUED** (SPG\* 24%, KRT, SBC, MSFT, HST, JANX). **SPG moved FAIRLY VALUED\* -> OVERVALUED\*** (26% -> 24%) on price; the verdict rests on the correlation judgment. Top: YELP 72%\*, GNTX 62%, NMIH 58%, KURA 57%, AII 55%, ZION 52%.
- `terminal.py check`: PASS (22 + 38 tests).

## Next work, in order
1. **Daily:** next run after 16:15 New York on Friday 2026-12-18 (a Saturday or Sunday run uses 2026-12-18). Save `watchlist/prices/2026-12-18.csv`, run `list_recent_filings` for covered names since 2026-12-17 first, then `python3 terminal.py board`.
2. **Filing audit (from the 2026-12-17 lesson, not yet done):** for every covered name, list filings since the 10-Q its model rests on and confirm each is in `sources.md`. Start with the names near a threshold: YELP (72%), GNTX, NMIH, KURA, AII, ZION, and SPG/VEEV near 25%.
3. **JANX follow-ups:** one ethics search per regulator (SEC, FDA warning letters, OPDP, FTC, AGs); read the 2026-04-28 5.02 8-K; option strikes (MISSING); measure the burn at FY2026 results (~2027-02-26, est.); re-value after the JANX007 data (1H 2027).
4. **YELP:** measure a beta (model uses default 1.00); Q4 results ~2027-02-12 (est.).
5. **Weekly risk-free rate, due since 2026-12-07.** 5.06% was user-set on 2026-12-02. Confirm with the user before overwriting. Not changed today.
6. **ZION follow-ups:** the AOCI accretion schedule; the exact loan total; Zions Bank and TCBNW ethics searches by name; re-value at Q4 results (~2027-01-19, est.).
7. **KURA after ASH (2026-12-14):** record the data from the release. Re-value only if it changes the frontline chance or the peak-sales evidence.
8. **Value candidates** with `valuation-3y`: next `CANDIDATE` in `master.csv` (WVE, then FICO, ...). WVE rose 16.1% on 2026-12-17: explain the move first (rule 10).
9. **QNST follow-ups:** HomeBuddy revenue (MISSING); the 10-K tax note (NOL expiry); verify Hudson v. QuinStreet on the docket; re-value at FQ2 results (~2027-02-04, est.).
10. **SPG follow-ups:** debt maturity ladder, Other Platform Investments, leasing commissions (MISSING); FY2026 capex at results (~2027-02-01, est.).
11. **NVDA follow-ups:** Q3 10-Q leases note (MISSING); measure a beta; watch for any regulator finding. +11.8% on 2026-12-17: check for news.
12. **Rebuild ACGL and AX** from the latest 10-Q (first-pass models).
13. **HALO:** record the end of the UK trial on EP 347 (~2026-12-18, est.).
14. **O:** UPREIT reorganization effective ~2027-01-01; check the closing 8-K for any change to the debt issuer or covenants.
15. **TIPT:** at the USIG closing or FY2026 results (~2027-03-05, est.).
16. **Re-value at results:** ZION (~2027-01-19, est.), SEIC and MSFT (~2027-01-27), GNTX (2027-01-29, est.), SPG (~2027-02-01, est.), JKHY (~2027-02-02, est.), STC and QNST (~2027-02-04, est.), YELP (~2027-02-12, est.), HST (~2027-02-17, est.), NVDA (~2027-02-25, est.), JANX (~2027-02-26, est.), VEEV (~2027-03-03, est.), GAP (~2027-03-05, est.), KRT (~2027-03-11, est.), LULU (~2027-03-18, est.).
17. **KRT, not yet read:** the auditor-change 8-K (Item 4.01, 2026-03-17).
18. **Leads not yet judged:** DOX, ENOV (Form 4). UPBD and RM need the predatory-lending check first.

## Open decisions for the user
1. **QNST: do-not-call consent order** (since 2026-12-15): exclude, or clear as telemarketing compliance. FAIRLY VALUED, 39%.
2. **O: gambling exposure** (since 2026-12-13): gaming 3.1% of ABR. FAIRLY VALUED\*, 28%.
3. **NVDA: open government investigations** (since 2026-12-11). FAIRLY VALUED\*, 30%.
4. **KRT: CBP EAPA 7796 evasion finding** (since 2026-12-07). OVERVALUED, 19%.
5. **STC: TDI order 2025-9573** (since 2026-12-06). FAIRLY VALUED\*, 29%.
6. **SBC's patient-loan book** (since 2026-12-01). OVERVALUED, 16%.
7. **Risk-free rate:** keep 5.06% fixed, or refresh weekly from the 10-year.
8. **v3 judgment parameters** (input correlation 0.6; thresholds 75% / 25%).
9. **Scheduled prompt:** drop `claude/gifted-mayer-dma6a6` from the fetch list (ref gone; the combined fetch fails).
- *Note (not a hold), ZION:* overdraft fee income rising (Q3 2026 10-Q). Not an exclusion under the rules.
