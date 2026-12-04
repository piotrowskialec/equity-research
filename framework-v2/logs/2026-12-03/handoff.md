# Handoff: market date 2026-12-03, start here next run

*Standalone. Written 2026-12-04 by the scheduled daily run on `claude/cool-brown-mganav` (merged `origin/main`: already up to date; `origin/claude/gifted-mayer-dma6a6` does not exist on the remote, fourth run in a row: the scheduled prompt still names it, and a combined `git fetch` of all three refs fails outright, so fetch each ref on its own). Research only, not advice.*

## Today
- **Connectors:** MetricDuck and Massive passed (`connectors.md`).
- **Closes:** `watchlist/prices/2026-12-03.csv`, 53 tickers, Massive grouped daily bar.
- **New filings since 2026-12-02:** none for the 18 covered names, TIPT, the leading candidates, DOX or ENOV (MetricDuck `list_recent_filings`).
- **Valued: TIPT** (financial model, book per diluted share). **FAIRLY VALUED: $17.19 vs median fair value $14.74, 30% chance worth more, 80% range $11.13-$20.31** (holds at correlation 0 / 1: 26% / 32%). Tiptree is now cash ($910.0M) after selling Fortegra; book $23.99 per diluted share, price / book 0.72. At a 10.06% cost of equity, book earning ~2% on idle cash is worth less than book: the price already assumes the Expected case (USIG plus more deployment, 7% ROE by year 3, 0.85x). Top driver: year-3 price / book (+0.97). Weakest inputs: USIG's book and earnings (`MISSING`, not in the filings read) and the ROE on capital not yet deployed. Risks: Rule 3a-2 Investment Company Act clock (forces deployment), the CEO-controlled Tiptree Advisors related party. Ethics: no regulator finding; re-check USIG's domiciliary regulator at the closing.
- **Board at the 2026-12-03 closes: 0 UNDERVALUED, 16 FAIRLY VALUED, 3 OVERVALUED.** Best: LULU $103.14 vs $134.31 (70%), YELP $19.10 vs $24.39 (69%), GNTX (58%). **TROW back to OVERVALUED** (25%, at the threshold, price $104.01 → $104.54): noise at the boundary again. MSFT fell to $467.11 (4%).
- `terminal.py check`: PASS (22 + 38 tests).

## Next work, in order
1. **Daily:** after the 2026-12-04 close, save `watchlist/prices/2026-12-04.csv` and `python3 terminal.py board`.
2. **Weekly risk-free rate by 2026-12-07.** The 5.06% was user-set on 2026-12-02; confirm with the user whether it is a fixed hurdle before overwriting it.
3. **LULU Q3 FY2026 results (early December, est.):** re-value on them.
4. **KURA after ASH (2026-12-14 poster):** record the data; re-value only if it changes the frontline chance or peak sales evidence.
5. **Value candidates** with `valuation-3y`: GAP, STC, KRT, JKHY, then the REITs (SPG, O after its casino check, HST) and the rest of `master.csv`.
6. **Rebuild ACGL and AX** from the latest 10-Q (first-pass models).
7. **HALO:** record the end of the UK trial on EP 347 (~2026-12-18, est.).
8. **TIPT:** at the USIG closing (Q1 2027 per company) or FY2026 results (~2027-03-05 est.): USIG book and goodwill, its regulator, who manages the cash.
9. **Re-value at results:** SEIC and MSFT (~2027-01-27), GNTX (2027-01-29 est.).
10. **Leads not yet judged:** DOX, ENOV (Form 4); UPBD and RM need the predatory-lending check first.

## Open decisions for the user
1. **SBC's patient-loan book** (open since 2026-12-01; evidence in `coverage/SBC/sources.md`): clear with re-open triggers, or exclude. Changes nothing today (OVERVALUED).
2. **v3 judgment parameters** (input correlation 0.6; thresholds 75% / 25%; risk-free 5.06% user-set): change in `config/framework.yaml` if wanted.
3. **Scheduled prompt:** drop `claude/gifted-mayer-dma6a6` from the fetch list (the ref is gone, and listing it makes the combined fetch fail).
