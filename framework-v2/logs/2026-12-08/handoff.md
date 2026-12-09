# Handoff: market date 2026-12-08 (Wednesday pre-market run 2026-12-09), start here next run

*Standalone. Written 2026-12-09 ~08:45 New York by the scheduled daily run on `claude/cool-brown-mganav` (merged `origin/main`: already up to date; `origin/claude/gifted-mayer-dma6a6` still missing on the remote, ninth run in a row; fetched each ref on its own). `origin/claude/cool-pascal-jsq98z` (SBC v3.2 work, last commit 2026-12-03) is older than 48 hours and was not merged; it may already be in main. Replaces the 2026-12-07 handoff (in git history). Research only, not advice.*

## Today
- **Closes:** `watchlist/prices/2026-12-08.csv`, 53 tickers from one Massive grouped bar. Connectors passed (`connectors.md`).
- **New filings since 2026-12-05 (covered names):** LULU 8-K earnings + 10-Q (2026-12-08, after the close); SEIC 8-K (2026-12-07, already noted).
- **Re-valued: LULU** on the Q3 FY2026 filings. **FAIRLY VALUED: $96.12 vs median fair value $90.96, 45% chance worth more, 80% range $56.46-$169.93.** Correlation 0 / 1: 46% / 45%, the verdict holds. Was 74-75% on the 2026-12-02 model.
  - Why it fell: Q3 revenue -8.7% (Americas comps -19%); operating margin 11.4% included 360 bp of tariff refunds (~7.8% without); Q4 guide -14% to -17%; FY2026 revenue $10.26-10.36B (-7% to -8%); footwear exit ($30-35M Q4 charges). $1.0B buyback increase.
  - Model changes: fcf0 $1,170M → $950M (ESTIMATE, average of TTM ex-refunds and the guided FY2026 base); year-1 growth negative in every case; Bad/Weak 30%/30% (was 25/25); margins and multiples lower. Build sheet in `coverage/LULU/sources.md`.
  - The $96.12 close is from before the release. Expect a large move on 2026-12-09; the board will show it tomorrow.
- **Board at the 2026-12-08 closes: 0 UNDERVALUED, 20 FAIRLY VALUED, 3 OVERVALUED.** Closest: YELP 67%, GNTX 60%, KURA 57%, NMIH 55%. A first board run on the stale LULU model showed LULU UNDERVALUED* at 75%; that was superseded the same run (lessons 2026-12-09).
- Big moves on the day: QNST +9.1% (candidate), JKHY -6.5%, KURA -6.9%, WVE -7.6%, KRT +4.8%.
- `terminal.py check`: PASS (22 + 38 tests).
- No new candidate valued today (the step went to LULU's results).

## Next work, in order
1. **Daily:** the next run after 16:15 New York on 2026-12-09. Save `watchlist/prices/2026-12-09.csv`, check `list_recent_filings` for covered names first, then `python3 terminal.py board`.
2. **Weekly risk-free rate, due since 2026-12-07.** 5.06% was user-set on 2026-12-02. Confirm with the user before overwriting. Not changed today.
3. **KURA after ASH (2026-12-14 poster):** record the data. Re-value only if it changes the frontline chance or the peak sales evidence.
4. **Value candidates** with `valuation-3y`: VEEV (fresh Q3 10-Q), then the REITs (SPG, O after its casino check, HST) and the rest of `master.csv`. Software names: take capitalized software out of FCF. Importers: search the 10-Q for "IEEPA". Financials: check for negative tangible book.
5. **Rebuild ACGL and AX** from the latest 10-Q (first-pass models).
6. **HALO:** record the end of the UK trial on EP 347 (~2026-12-18, est.).
7. **TIPT:** at the USIG closing or the FY2026 results (~2027-03-05, est.).
8. **Re-value at results:** SEIC and MSFT (~2027-01-27), GNTX (2027-01-29, est.), JKHY (~2027-02-02, est.), STC (~2027-02-04, est.), GAP (~2027-03-05, est.), KRT (~2027-03-11, est.), LULU (~2027-03-18, est.).
9. **KRT, not yet read:** the auditor-change 8-K (Item 4.01, 2026-03-17; read it on EDGAR).
10. **Leads not yet judged:** DOX, ENOV (Form 4). UPBD and RM need the predatory-lending check first.

## Open decisions for the user
1. **KRT: CBP EAPA 7796 evasion finding** (open since 2026-12-07): exclude, or clear with re-open triggers. Changes no verdict today (OVERVALUED, 16%).
2. **STC: TDI order 2025-9573** (open since 2026-12-06): exclude, or clear. Changes no verdict today (FAIRLY VALUED, 29%).
3. **SBC's patient-loan book** (open since 2026-12-01): clear it with re-open triggers, or exclude it. Changes nothing today (OVERVALUED).
4. **Risk-free rate:** keep 5.06% as a fixed hurdle, or refresh it weekly from the 10-year.
5. **v3 judgment parameters** (input correlation 0.6; thresholds 75% / 25%): change them in `config/framework.yaml` if wanted.
6. **Scheduled prompt:** drop `claude/gifted-mayer-dma6a6` from the fetch list. The ref is gone, and listing it makes the combined fetch fail.
