# Handoff: market date 2026-12-11 (Monday pre-market run 2026-12-14), start here next run

*Standalone. Written 2026-12-14 ~08:40 New York by the scheduled daily run on `claude/cool-brown-mganav` (merged `origin/main`: already up to date; `origin/claude/gifted-mayer-dma6a6` still missing on the remote, fourteenth run in a row; each ref fetched on its own). Replaces the Sunday 2026-12-13 handoff for the same market date (in git history). Research only, not advice.*

## Today (no new session: Monday before the open)
- **Closes:** none new. `watchlist/prices/2026-12-11.csv` still the latest. Connectors passed (`connectors.md`).
- **New filings since 2026-12-11 (covered names plus HST, HALO):** none (`list_recent_filings`). No re-value.
- **New valuation: HST (Host Hotels & Resorts, real_asset model).** **OVERVALUED: $25.06 vs median fair value $18.02, 1% chance worth more, 80% range $11.69-$23.53.** Correlation 0 / 1: 1% / 0% (holds).
  - AFFO built from Adjusted FFO (FY2026 guide $2.21; 9M actual $1.69) less stock pay $0.04, condo sales $0.03, insurance gain $0.01 and R&R capex $0.43 = **$1.70** (ESTIMATE; Host publishes no AFFO). P/AFFO 14.7x, near the top of its 2-year range (8.5x-15.2x on this basis) after +38% in a year. Payout 47% (regular $0.80). Net debt / EBITDAre 2.2x.
  - Cost of equity 10.06% (beta 1.0 JUDGMENT; measured 2-year weekly beta 0.57, correlation 0.37, no recession in the window).
  - Scenarios: Bad 20% (recession, AFFO -20% in year 1, 9x), Weak 25% (11.5x), Expected 40% (+3.0% per share a year, 13x, fair value $20.01), Strong 15% (15.5x, $24.83, still below the price).
  - Levers: beta 0.6 9%; P/AFFO +1.5x 14%; both 21%; AFFO after all capex 0%. Nothing leaves OVERVALUED.
  - Allowed: no regulator finding against Host; see the note under open decisions.
- **Board at the 2026-12-11 closes: 0 UNDERVALUED, 23 FAIRLY VALUED, 5 OVERVALUED** (SPG, KRT, SBC, MSFT, HST). Closest to UNDERVALUED: YELP 69%\*, GNTX 59%, NMIH 58%, KURA 57%.
- `terminal.py check`: PASS (22 + 38 tests).

## Next work, in order
1. **Daily:** the next run after 16:15 New York on Monday 2026-12-14 (this run was at 08:12, before the open). Save `watchlist/prices/2026-12-14.csv` (LF line endings), run `list_recent_filings` for covered names since 2026-12-11 first, then `python3 terminal.py board`.
2. **Weekly risk-free rate, due since 2026-12-07.** 5.06% was user-set on 2026-12-02. Confirm with the user before overwriting. Not changed today.
3. **KURA after ASH (2026-12-14 poster):** record the data. Re-value only if it changes the frontline chance or the peak sales evidence.
4. **Value candidates** with `valuation-3y`: the next `CANDIDATE` in `master.csv` (QNST, ZION, JANX, ...). Use the SPG AFFO build (Real Estate FFO less recurring capex, consolidated straight-line from XBRL, JV share from the release) as the REIT template.
5. **SPG follow-ups:** the debt maturity ladder, the Other Platform Investments carrying value, leasing commissions (MISSING); the FY2026 capex table at results (~2027-02-01, est.).
6. **NVDA follow-ups:** the Q3 10-Q leases note (rule 16a, MISSING); measure a beta; watch for any regulator finding or export self-report.
7. **Rebuild ACGL and AX** from the latest 10-Q (first-pass models).
8. **HALO:** record the end of the UK trial on EP 347 (~2026-12-18, est.).
9. **TIPT:** at the USIG closing or the FY2026 results (~2027-03-05, est.).
10. **Re-value at results:** HST (~2027-02-17, est.), SEIC and MSFT (~2027-01-27), GNTX (2027-01-29, est.), SPG (~2027-02-01, est.), JKHY (~2027-02-02, est.), STC (~2027-02-04, est.), NVDA (~2027-02-25, est.), VEEV (~2027-03-03, est.), GAP (~2027-03-05, est.), KRT (~2027-03-11, est.), LULU (~2027-03-18, est.).
11. **KRT, not yet read:** the auditor-change 8-K (Item 4.01, 2026-03-17).
12. **Leads not yet judged:** DOX, ENOV (Form 4). UPBD and RM need the predatory-lending check first.

## Open decisions for the user (no new hold; one note)
- *Note (not a hold), HST:* Hyatt (Texas AG, $1.25M, 2026-01) and Marriott (Pennsylvania and Texas AGs) settled resort-fee ("junk fee") cases; both manage Host hotels. Judged not excluding (finding against the manager, not the owner). Say if you read it differently.
0. **O: gambling exposure** (new 2026-12-13): gaming 3.1% of ABR (two casino resorts leased to Wynn and MGM). Exclude, or clear as a minority passive rent share (and set a threshold for future REITs). FAIRLY VALUED, 27%.
1. **NVDA: open government investigations** (since 2026-12-11): keep as eligible until a finding, or exclude now. FAIRLY VALUED, 34%.
2. **KRT: CBP EAPA 7796 evasion finding** (since 2026-12-07): exclude, or clear. OVERVALUED, 16%.
3. **STC: TDI order 2025-9573** (since 2026-12-06): exclude, or clear. FAIRLY VALUED, 29%.
4. **SBC's patient-loan book** (since 2026-12-01): clear with re-open triggers, or exclude. OVERVALUED.
5. **Risk-free rate:** keep 5.06% as a fixed hurdle, or refresh it weekly from the 10-year.
6. **v3 judgment parameters** (input correlation 0.6; thresholds 75% / 25%).
7. **Scheduled prompt:** drop `claude/gifted-mayer-dma6a6` from the fetch list. The ref is gone, and listing it makes the combined fetch fail.
