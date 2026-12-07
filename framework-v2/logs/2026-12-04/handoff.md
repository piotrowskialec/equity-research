# Handoff: market date 2026-12-04 (Monday pre-market run 2026-12-07), start here next run

*Standalone. Written 2026-12-07 ~08:15 New York by the scheduled daily run on `claude/cool-brown-mganav` (merged `origin/main`: already up to date; `origin/claude/gifted-mayer-dma6a6` still missing on the remote, seventh run in a row; fetched each ref on its own). Replaces the 2026-12-06 handoff (in git history). Research only, not advice.*

## Today
- **Market date still 2026-12-04:** Monday's session hadn't closed yet (`market_date.py` at 08:12 New York). No new prices file. Connectors passed (`connectors.md`, third-run section).
- **New filings since 2026-12-04 for covered names and the next candidates:** none except VEEV's 10-Q (2026-12-04, already known).
- **Valued: KRT** (Karat Packaging, foodservice-packaging distributor) on the `growth` model. **OVERVALUED: $36.65 vs median fair value $23.74, 18% chance worth more, 80% range $13.21-$41.99.** It is 8% at correlation 0 and 23% at 1, so the verdict holds. The screen's 9.6% owner FCF yield included a one-off $25.192M IEEPA tariff refund. fcf0 is $32.86M (6.5% of sales; ESTIMATE: TTM OCF less the refund, capex with deposits, stock pay, the NCI share and after-tax interest). The 35% one-day fall on 2026-11-06 came from the Q3 miss: operating margin 3.6%, on freight, resin and online shipping costs. Top driver: year-3 FCF margin (+0.93). Weakest input: the normalized margin (owner FCF margin was 0.7%-12.3% over FY2021-2025). Levers tried one at a time (multiples +3x, margins +1.5 points, upside weight): at most 30%.
- **⚑ KRT ethics hold (new user question):** CBP EAPA Consolidated Case 7796, final determination H338101 (2024-06-11, read in full). Lollicup USA entered Chinese thermal paper converted in Taiwan "by evasion": "material and false documents ... or material omissions" (entry type 01 instead of 03; AD/CVD case numbers omitted). The decision finds no intent, and the false statements were made to a government, not to consumers. About $3.0M paid plus a $0.927M reserve. Exclude or clear? Detail in `coverage/KRT/sources.md`.
- **Board at the 2026-12-04 closes: 0 UNDERVALUED, 18 FAIRLY VALUED, 4 OVERVALUED** (KRT added at 20th). Best: LULU 70%, YELP 68%, KURA and GNTX 57%.
- `terminal.py check`: PASS (22 + 38 tests).

## Next work, in order
1. **Daily:** the next run after 16:15 New York on 2026-12-07. Save `watchlist/prices/2026-12-07.csv` and run `python3 terminal.py board`.
2. **Weekly risk-free rate, due 2026-12-07.** The 5.06% was user-set on 2026-12-02. Confirm with the user whether it is a fixed hurdle before overwriting it. Not changed today.
3. **LULU Q3 FY2026 results (early December, est.):** not filed as of 2026-12-04. Re-value on them.
4. **KURA after ASH (2026-12-14 poster):** record the data. Re-value only if it changes the frontline chance or the peak sales evidence.
5. **Value candidates** with `valuation-3y`: JKHY, then VEEV (fresh Q3 10-Q), the REITs (SPG, O after its casino check, HST) and the rest of `master.csv`. For any importer, search the 10-Q for "IEEPA" and take the refund out (lessons 2026-12-07). Check financials' P/B for negative tangible book (2026-12-06).
6. **Rebuild ACGL and AX** from the latest 10-Q (first-pass models).
7. **HALO:** record the end of the UK trial on EP 347 (~2026-12-18, est.).
8. **TIPT:** at the USIG closing or the FY2026 results (~2027-03-05, est.).
9. **Re-value at results:** SEIC and MSFT (~2027-01-27), GNTX (2027-01-29, est.), STC (~2027-02-04, est.), GAP (~2027-03-05, est.), KRT (~2027-03-11, est.).
10. **KRT, not yet read:** the auditor-change 8-K (Item 4.01, 2026-03-17; MetricDuck has no text: read it on EDGAR).
11. **Leads not yet judged:** DOX, ENOV (Form 4). UPBD and RM need the predatory-lending check first.

## Open decisions for the user
1. **KRT: CBP EAPA 7796 evasion finding** (new, above): exclude, or clear with re-open triggers. Changes no verdict today (OVERVALUED, 18%).
2. **STC: TDI order 2025-9573** (open since 2026-12-06): exclude, or clear. Changes no verdict today (FAIRLY VALUED, 29%).
3. **SBC's patient-loan book** (open since 2026-12-01): clear it with re-open triggers, or exclude it. Changes nothing today (OVERVALUED).
4. **v3 judgment parameters** (input correlation 0.6; thresholds 75% / 25%; risk-free 5.06% user-set): change them in `config/framework.yaml` if wanted.
5. **Scheduled prompt:** drop `claude/gifted-mayer-dma6a6` from the fetch list. The ref is gone, and listing it makes the combined fetch fail.
