# Handoff: market date 2026-12-04 (weekend run 2026-12-06), start here next run

*Standalone. Written 2026-12-06 by the scheduled daily run on `claude/cool-brown-mganav` (merged `origin/main`: already up to date; `origin/claude/gifted-mayer-dma6a6` still missing on the remote, sixth run in a row; fetched each ref on its own). Replaces the 2026-12-05 handoff (in git history). Research only, not advice.*

## Today
- **Market date unchanged (Sunday):** no new session, no new prices file. Connectors passed (`connectors.md`, second-run section).
- **New filings since 2026-12-04 for covered names and candidates:** none for valued names; VEEV 10-Q (2026-12-04, already known) and a PCTY event 8-K (2026-12-04, not read).
- **Valued: STC** (Stewart Information Services, title insurer) on the `growth` model, because tangible equity is negative (-$35.8M at 2026-09-30 after $1,709M of goodwill and intangibles): the screen's "P/TBV 0.89" was a P/B proxy. **FAIRLY VALUED: $45.52 vs median fair value $29.64, 29% chance worth more, 80% range $8.82-$68.08.** At correlation 0 it is 19% (OVERVALUED), at 1 it is 31%. fcf0 $93.3M (2.77% of TTM revenue, near a cyclical low; ESTIMATE: TTM OCF - capex - stock pay - NCI distributions + after-tax interest). Net debt $613.1M counts only $41.8M of parent cash. Top driver: year-3 FCF margin (+0.92). Weakest input: the normalized margin (owner FCF margin 1.5%-10.2% across 2021-2025). Levers (multiples +2x, upside weight, counting $204.6M underwriter cash, measured beta 0.46): at most 36%.
- **⚑ STC ethics hold (new user question):** Texas TDI consent order 2025-9573 (2025-10-24, $75,000) against Stewart Title Company, read in full: consumer waivers whose disclosure said escrow funds were non-interest-bearing while at least $528,039.79 of interest went to Stewart's operating account (2023); unauthorized electronic-delivery fees on settlement statements; commingled escrow funds. Conclusions of law cite escrow, licensing and disclosure rules, not a deceptive-practice statute. Exclude or clear? Detail in `coverage/STC/sources.md`.
- **Board at the 2026-12-04 closes: 0 UNDERVALUED, 18 FAIRLY VALUED, 3 OVERVALUED** (STC added at 17th). Best: LULU 70%, YELP 68%, KURA and GNTX 57%.
- `terminal.py check`: PASS (22 + 38 tests).

## Next work, in order
1. **Daily:** Monday 2026-12-07. Save `watchlist/prices/2026-12-07.csv` and run `python3 terminal.py board`.
2. **Weekly risk-free rate, due 2026-12-07.** The 5.06% was user-set on 2026-12-02. Confirm with the user whether it is a fixed hurdle before overwriting it.
3. **LULU Q3 FY2026 results (early December, est.):** not filed as of 2026-12-04. Re-value on them.
4. **KURA after ASH (2026-12-14 poster):** record the data. Re-value only if it changes the frontline chance or the peak sales evidence.
5. **Value candidates** with `valuation-3y`: KRT, JKHY, then VEEV (fresh Q3 10-Q), the REITs (SPG, O after its casino check, HST) and the rest of `master.csv`. Check screen P/Es for tariff-refund one-offs, and financials' P/B for negative tangible book (lessons 2026-12-06).
6. **Rebuild ACGL and AX** from the latest 10-Q (first-pass models).
7. **HALO:** record the end of the UK trial on EP 347 (~2026-12-18, est.).
8. **TIPT:** at the USIG closing or the FY2026 results (~2027-03-05, est.).
9. **Re-value at results:** SEIC and MSFT (~2027-01-27), GNTX (2027-01-29, est.), STC (~2027-02-04, est.), GAP (~2027-03-05, est.).
10. **Leads not yet judged:** DOX, ENOV (Form 4). UPBD and RM need the predatory-lending check first.

## Open decisions for the user
1. **STC: TDI order 2025-9573** (new, above): exclude, or clear with re-open triggers. Changes no verdict today (FAIRLY VALUED, 29%).
2. **SBC's patient-loan book** (open since 2026-12-01): clear it with re-open triggers, or exclude it. Changes nothing today (OVERVALUED).
3. **v3 judgment parameters** (input correlation 0.6; thresholds 75% / 25%; risk-free 5.06% user-set): change them in `config/framework.yaml` if wanted.
4. **Scheduled prompt:** drop `claude/gifted-mayer-dma6a6` from the fetch list. The ref is gone, and listing it makes the combined fetch fail.
