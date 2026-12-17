# Handoff: market date 2026-12-16 (Thursday pre-market run 2026-12-17), start here next run

*Standalone. Written 2026-12-17 ~08:30 New York by the scheduled daily run on `claude/cool-brown-mganav` (merged `origin/main`: already up to date; `origin/claude/gifted-mayer-dma6a6` still missing on the remote, seventeenth run in a row; the combined fetch failed, each ref fetched on its own). Research only, not advice.*

## Today
- **Closes:** `watchlist/prices/2026-12-16.csv` (Massive grouped bar, 53 of 54 tickers, LF). Connectors passed (`connectors.md`). Biggest moves: FICO +7.9%, KLIC +6.9%, RELY +5.1%, DHR +4.2%; SBC -4.1%, XZO -4.1%.
- **New filings since 2026-12-15:** two 8-Ks, neither changes fundamentals:
  - SBC (0001493152-26-057103, 2026-12-17, Items 1.01/5.02/7.01): two independent directors from 2027-01-01 (board 6, 4 independent); revised director/officer indemnification agreements.
  - HCI (0001193125-26-499537, Item 5.02): officer pay arrangement.
- **YELP re-valued: UNDERVALUED\* -> FAIRLY VALUED (74%)**, $17.49 vs median $24.21, 80% range $13.48-$42.72.
  - Cause: the 2026-11-18 8-K (0001345016-26-000077: ~5% workforce cut, $14-16M cash severance, FY2026 guidance unchanged) was never in the model. Added as a one-off -$15.0M ($0.28 a share). Without it, at the same close, the chance was 75.5% (UNDERVALUED by half a point).
  - Rule-69 lever table in `coverage/YELP/sources.md`: every single downward lever (5 chance points to Bad, -1 multiple turn, -1 margin point, -2 pts growth) gives 65-72%; only +1 multiple turn gives UNDERVALUED (81%). Conclusion: FAIRLY VALUED with a positive tilt; not enough evidence for UNDERVALUED. Lesson logged.
  - **The user was told YELP was UNDERVALUED yesterday; notified of the reversal today.**
- **Board at the 2026-12-16 closes: 0 UNDERVALUED, 26 FAIRLY VALUED, 4 OVERVALUED** (KRT, SBC\*, MSFT, HST; SPG moved to FAIRLY VALUED\* at 26%). Top: YELP 74%, GNTX 62%, NMIH 58%, KURA 57%, AII 57%, ZION 55%.
- `terminal.py check`: PASS (22 + 38 tests).

## Next work, in order
1. **Daily:** next run after 16:15 New York on Thursday 2026-12-17. Save `watchlist/prices/2026-12-17.csv`, run `list_recent_filings` for covered names since 2026-12-16 first, then `python3 terminal.py board`.
2. **New rule from today's lesson:** for every covered name, list filings since the 10-Q its model rests on and confirm each is in `sources.md` (YELP missed one). Do it first for the names nearest a threshold: GNTX, NMIH, KURA, AII, ZION, and SPG/VEEV near 25%.
3. **YELP:** measure a beta (model uses default 1.00); Q4 results ~2027-02-12 (est.).
4. **Weekly risk-free rate, due since 2026-12-07.** 5.06% was user-set on 2026-12-02. Confirm with the user before overwriting. Not changed today.
5. **ZION follow-ups:** the AOCI accretion schedule; the exact loan total; Zions Bank and TCBNW ethics searches by name; re-value at Q4 results (~2027-01-19, est.).
6. **KURA after ASH (2026-12-14):** record the data from the release. Re-value only if it changes the frontline chance or the peak-sales evidence.
7. **Value candidates** with `valuation-3y`: next `CANDIDATE` in `master.csv` (JANX, WVE, ...).
8. **QNST follow-ups:** HomeBuddy revenue (MISSING); the 10-K tax note (NOL expiry); verify Hudson v. QuinStreet on the docket; re-value at FQ2 results (~2027-02-04, est.).
9. **SPG follow-ups:** debt maturity ladder, Other Platform Investments, leasing commissions (MISSING); FY2026 capex at results (~2027-02-01, est.).
10. **NVDA follow-ups:** Q3 10-Q leases note (MISSING); measure a beta; watch for any regulator finding.
11. **Rebuild ACGL and AX** from the latest 10-Q (first-pass models).
12. **HALO:** record the end of the UK trial on EP 347 (~2026-12-18, est.).
13. **O:** UPREIT reorganization effective ~2027-01-01; check the closing 8-K for any change to the debt issuer or covenants.
14. **TIPT:** at the USIG closing or FY2026 results (~2027-03-05, est.).
15. **Re-value at results:** ZION (~2027-01-19, est.), SEIC and MSFT (~2027-01-27), GNTX (2027-01-29, est.), SPG (~2027-02-01, est.), JKHY (~2027-02-02, est.), STC and QNST (~2027-02-04, est.), YELP (~2027-02-12, est.), HST (~2027-02-17, est.), NVDA (~2027-02-25, est.), VEEV (~2027-03-03, est.), GAP (~2027-03-05, est.), KRT (~2027-03-11, est.), LULU (~2027-03-18, est.).
16. **KRT, not yet read:** the auditor-change 8-K (Item 4.01, 2026-03-17).
17. **Leads not yet judged:** DOX, ENOV (Form 4). UPBD and RM need the predatory-lending check first.

## Open decisions for the user
1. **QNST: do-not-call consent order** (since 2026-12-15): exclude, or clear as telemarketing compliance. FAIRLY VALUED, 40%.
2. **O: gambling exposure** (since 2026-12-13): gaming 3.1% of ABR. FAIRLY VALUED, 31%.
3. **NVDA: open government investigations** (since 2026-12-11). FAIRLY VALUED\*, 36%.
4. **KRT: CBP EAPA 7796 evasion finding** (since 2026-12-07). OVERVALUED, 19%.
5. **STC: TDI order 2025-9573** (since 2026-12-06). FAIRLY VALUED\*, 30%.
6. **SBC's patient-loan book** (since 2026-12-01). OVERVALUED\*.
7. **Risk-free rate:** keep 5.06% fixed, or refresh weekly from the 10-year.
8. **v3 judgment parameters** (input correlation 0.6; thresholds 75% / 25%).
9. **Scheduled prompt:** drop `claude/gifted-mayer-dma6a6` from the fetch list (ref gone; the combined fetch fails).
- *Note (not a hold), ZION:* overdraft fee income rising (Q3 2026 10-Q). Not an exclusion under the rules.
