# Handoff: market date 2026-12-11 (Saturday run 2026-12-12), start here next run

*Standalone. Written 2026-12-12 ~08:45 New York by the scheduled daily run on `claude/cool-brown-mganav` (merged `origin/main`: already up to date; `origin/claude/gifted-mayer-dma6a6` still missing on the remote, twelfth run in a row; fetched each ref on its own). Replaces the 2026-12-10 handoff (in git history). Research only, not advice.*

## Today
- **Closes:** `watchlist/prices/2026-12-11.csv`, 53 tickers from one Massive grouped bar (LONN not in the bar, as before). Connectors passed (`connectors.md`).
- **A quiet day:** 2 names fell 3% or more (JKHY -5.2%, WVE -3.9%), 7 rose 3% or more (EIKN +6.5%, DUOL +5.6%, SBC +5.1%, KLIC +4.8%, RELY +4.3%, CRUS +3.5%).
- **New filings since 2026-12-10 (covered names):** only the SEIC 8-K of 2026-12-10 (retention awards), already noted. No re-value.
- **New valuation: SPG (real_asset model, first REIT in coverage).** **OVERVALUED: $227.78 vs median fair value $186.25, 20% chance worth more, 80% range $134.21-$244.69.** Correlation 0 / 1: 11% / 24% (holds).
  - AFFO is an ESTIMATE (Simon publishes none): Real Estate FFO TTM $5,061M less recurring capex $688.0M (FY2025 table) and non-cash rent $108.7M = $4,264M, $11.21 per share and unit. P/AFFO 20.3x, near the 2-year high (21.0x). Payout 82%. Net debt / EBITDA 5.43x.
  - Cost of equity 10.06% (beta 1.0 JUDGMENT; measured 2-year weekly beta 0.64).
  - Scenarios: Bad 25% (-6%/0%, 14x), Weak 25% (17x), Expected 35% (+4%/+4%, 20x, fair value $214.65), Strong 15% (23x).
  - Levers: beta 0.64 27% (FAIRLY VALUED); P/AFFO +3x 39%; both 47%. The OVERVALUED verdict rests on the beta and multiple judgments; no lever gets near 75%.
  - Allowed: no regulator finding of deceptive practice found for 2024-2026.
- **Board at the 2026-12-11 closes: 0 UNDERVALUED, 22 FAIRLY VALUED, 4 OVERVALUED** (SPG, KRT, SBC, MSFT). Closest to UNDERVALUED: YELP 69%\*, GNTX 59%, NMIH 58%, KURA 57%.
- `terminal.py check`: PASS (22 + 38 tests).

## Next work, in order
1. **Daily:** the next run after 16:15 New York on Monday 2026-12-14. Save `watchlist/prices/2026-12-14.csv` (LF line endings), run `list_recent_filings` for covered names since 2026-12-11 first, then `python3 terminal.py board`.
2. **Weekly risk-free rate, due since 2026-12-07.** 5.06% was user-set on 2026-12-02. Confirm with the user before overwriting. Not changed today.
3. **KURA after ASH (2026-12-14 poster):** record the data. Re-value only if it changes the frontline chance or the peak sales evidence.
4. **Value candidates** with `valuation-3y`: O (casino-property check first), HST, then the rest of `master.csv`. Use the SPG AFFO build (Real Estate FFO less recurring capex, consolidated straight-line from XBRL, JV share from the release) as the REIT template.
5. **SPG follow-ups:** the debt maturity ladder, the Other Platform Investments carrying value, leasing commissions (MISSING); the FY2026 capex table at results (~2027-02-01, est.).
6. **NVDA follow-ups:** the Q3 10-Q leases note (rule 16a, MISSING); measure a beta; watch for any regulator finding or export self-report.
7. **Rebuild ACGL and AX** from the latest 10-Q (first-pass models).
8. **HALO:** record the end of the UK trial on EP 347 (~2026-12-18, est.).
9. **TIPT:** at the USIG closing or the FY2026 results (~2027-03-05, est.).
10. **Re-value at results:** SEIC and MSFT (~2027-01-27), GNTX (2027-01-29, est.), SPG (~2027-02-01, est.), JKHY (~2027-02-02, est.), STC (~2027-02-04, est.), NVDA (~2027-02-25, est.), VEEV (~2027-03-03, est.), GAP (~2027-03-05, est.), KRT (~2027-03-11, est.), LULU (~2027-03-18, est.).
11. **KRT, not yet read:** the auditor-change 8-K (Item 4.01, 2026-03-17).
12. **Leads not yet judged:** DOX, ENOV (Form 4). UPBD and RM need the predatory-lending check first.

## Open decisions for the user (unchanged, none new today)
1. **NVDA: open government investigations** (since 2026-12-11): keep as eligible until a finding, or exclude now. FAIRLY VALUED, 34%.
2. **KRT: CBP EAPA 7796 evasion finding** (since 2026-12-07): exclude, or clear. OVERVALUED, 16%.
3. **STC: TDI order 2025-9573** (since 2026-12-06): exclude, or clear. FAIRLY VALUED, 29%.
4. **SBC's patient-loan book** (since 2026-12-01): clear with re-open triggers, or exclude. OVERVALUED.
5. **Risk-free rate:** keep 5.06% as a fixed hurdle, or refresh it weekly from the 10-year.
6. **v3 judgment parameters** (input correlation 0.6; thresholds 75% / 25%).
7. **Scheduled prompt:** drop `claude/gifted-mayer-dma6a6` from the fetch list. The ref is gone, and listing it makes the combined fetch fail.
