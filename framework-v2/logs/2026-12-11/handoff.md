# Handoff: market date 2026-12-11 (Sunday run 2026-12-13), start here next run

*Standalone. Written 2026-12-13 ~08:45 New York by the scheduled daily run on `claude/cool-brown-mganav` (merged `origin/main`: already up to date; `origin/claude/gifted-mayer-dma6a6` still missing on the remote, thirteenth run in a row; the combined fetch failed on it, so each ref was fetched on its own). Replaces the Saturday 2026-12-12 handoff for the same market date (in git history). Research only, not advice.*

## Today (no new session: Sunday)
- **Closes:** none new. `watchlist/prices/2026-12-11.csv` (saved Saturday) still the latest. Connectors passed (`connectors.md`).
- **New filings since 2026-12-10 (covered names and O, HST, HALO):** only the SEIC 8-K of 2026-12-10, already noted. No re-value.
- **New valuation: O (Realty Income, real_asset model).** **FAIRLY VALUED\*: $58.79 vs median fair value $53.86, 27% chance worth more, 80% range $44.29-$64.76.** Correlation 0 / 1: 21% / 30% (OVERVALUED at 0).
  - AFFO: company TTM $4.42 less its $0.04 stock-pay add-back = $4.38. P/AFFO 13.4x (2-year range 12.3x-15.7x). Payout 74.4%. Net debt / EBITDAre 5.4x. Shares +3.4% a year (serial issuer: modelled as total AFFO growth with share_change +2% to +3.5%).
  - Cost of equity 10.06% (beta 1.0 JUDGMENT; measured 2-year weekly beta 0.17, correlation 0.16, not usable).
  - Scenarios: Bad 20% (11x), Weak 25% (12.5x), Expected 40% (+3.6% per share a year, 13.5x, fair value $57.27), Strong 15% (15.5x).
  - Levers: beta 0.6 41%; P/AFFO +1.5x 52%; both 66%. No lever reaches 75%.
  - **⚑ New open decision: gambling exposure.** Gaming is 3.1% of ABR (Wynn's Encore Boston Harbor 2.0%, MGM's Bellagio 1.1%). `hold_reason` set; kept eligible until the user decides.
  - No regulator finding of deceptive practice found for 2024-2026.
- **Board at the 2026-12-11 closes: 0 UNDERVALUED, 23 FAIRLY VALUED, 4 OVERVALUED** (SPG, KRT, SBC, MSFT). Closest to UNDERVALUED: YELP 69%\*, GNTX 59%, NMIH 58%, KURA 57%.
- `terminal.py check`: PASS (22 + 38 tests).

## Next work, in order
1. **Daily:** the next run after 16:15 New York on Monday 2026-12-14. Save `watchlist/prices/2026-12-14.csv` (LF line endings), run `list_recent_filings` for covered names since 2026-12-11 first, then `python3 terminal.py board`.
2. **Weekly risk-free rate, due since 2026-12-07.** 5.06% was user-set on 2026-12-02. Confirm with the user before overwriting. Not changed today.
3. **KURA after ASH (2026-12-14 poster):** record the data. Re-value only if it changes the frontline chance or the peak sales evidence.
4. **Value candidates** with `valuation-3y`: HST, then the rest of `master.csv`. Use the SPG AFFO build (Real Estate FFO less recurring capex, consolidated straight-line from XBRL, JV share from the release) as the REIT template.
5. **SPG follow-ups:** the debt maturity ladder, the Other Platform Investments carrying value, leasing commissions (MISSING); the FY2026 capex table at results (~2027-02-01, est.).
6. **NVDA follow-ups:** the Q3 10-Q leases note (rule 16a, MISSING); measure a beta; watch for any regulator finding or export self-report.
7. **Rebuild ACGL and AX** from the latest 10-Q (first-pass models).
8. **HALO:** record the end of the UK trial on EP 347 (~2026-12-18, est.).
9. **TIPT:** at the USIG closing or the FY2026 results (~2027-03-05, est.).
10. **Re-value at results:** SEIC and MSFT (~2027-01-27), GNTX (2027-01-29, est.), SPG (~2027-02-01, est.), JKHY (~2027-02-02, est.), STC (~2027-02-04, est.), NVDA (~2027-02-25, est.), VEEV (~2027-03-03, est.), GAP (~2027-03-05, est.), KRT (~2027-03-11, est.), LULU (~2027-03-18, est.).
11. **KRT, not yet read:** the auditor-change 8-K (Item 4.01, 2026-03-17).
12. **Leads not yet judged:** DOX, ENOV (Form 4). UPBD and RM need the predatory-lending check first.

## Open decisions for the user (one new today)
0. **O: gambling exposure** (new 2026-12-13): gaming 3.1% of ABR (two casino resorts leased to Wynn and MGM). Exclude, or clear as a minority passive rent share (and set a threshold for future REITs). FAIRLY VALUED, 27%.
1. **NVDA: open government investigations** (since 2026-12-11): keep as eligible until a finding, or exclude now. FAIRLY VALUED, 34%.
2. **KRT: CBP EAPA 7796 evasion finding** (since 2026-12-07): exclude, or clear. OVERVALUED, 16%.
3. **STC: TDI order 2025-9573** (since 2026-12-06): exclude, or clear. FAIRLY VALUED, 29%.
4. **SBC's patient-loan book** (since 2026-12-01): clear with re-open triggers, or exclude. OVERVALUED.
5. **Risk-free rate:** keep 5.06% as a fixed hurdle, or refresh it weekly from the 10-year.
6. **v3 judgment parameters** (input correlation 0.6; thresholds 75% / 25%).
7. **Scheduled prompt:** drop `claude/gifted-mayer-dma6a6` from the fetch list. The ref is gone, and listing it makes the combined fetch fail.
