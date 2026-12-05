# Handoff: market date 2026-12-04, start here next run

*Standalone. Written 2026-12-05 by the scheduled daily run on `claude/cool-brown-mganav` (merged `origin/main`: already up to date; `origin/claude/gifted-mayer-dma6a6` still does not exist on the remote, fifth run in a row, and the combined fetch fails on it, so fetch each ref on its own). Research only, not advice.*

## Today
- **Connectors:** MetricDuck and Massive passed (`connectors.md`).
- **Closes:** `watchlist/prices/2026-12-04.csv`, 53 tickers, Massive grouped daily bar.
- **New filings since 2026-12-03:** none for the covered names or the leading candidates. VEEV (a candidate) filed Q3 results (8-K 2026-12-03, 10-Q 0001393052-26-000050 on 2026-12-04).
- **Valued: GAP** (growth model). **FAIRLY VALUED: $21.49 vs median fair value $15.84, 26% chance worth more, 80% range $9.67-$27.05.** At correlation 0 it is 16%, which would be OVERVALUED; at 1 it is 29%. Trailing figures are inflated by about $683M of pre-tax one-offs in 9M FY2026 (net IEEPA tariff recovery $420M, interchange-fee gain $313M, less a $50M gift). The 5.9x P/E on the screen came from them. Normalized owner FCF is $628M (ESTIMATE), which puts GAP at 9.7x EV/FCF; the net cash of $1,479M already holds the one-off cash. Cost of equity 11.21% (measured beta 1.23). Top driver: year-3 FCF margin (+0.94). Weakest input: the normalized margin, because apparel FCF has run from -0.5% to 7.5% in 3 years. Levers tested (beta 1.0, multiples +1.5x, more upside weight): at most 36%, never near UNDERVALUED. Ethics: no regulator finding; only private pricing class actions (Cho v. The Gap, 2024, pending).
- **Board at the 2026-12-04 closes: 0 UNDERVALUED, 17 FAIRLY VALUED, 3 OVERVALUED.** Best: LULU $102.56 vs $134.33 (70%), YELP $19.34 vs $24.38 (68%), KURA and GNTX (57%). TROW 25% (at the threshold, OVERVALUED*). MSFT fell to $450.00 (6%).
- `terminal.py check`: PASS (22 + 38 tests).

## Next work, in order
1. **Daily:** the next session is Monday 2026-12-07. Save `watchlist/prices/2026-12-07.csv` and run `python3 terminal.py board`.
2. **Weekly risk-free rate, due 2026-12-07.** The 5.06% was user-set on 2026-12-02. Confirm with the user whether it is a fixed hurdle before overwriting it.
3. **LULU Q3 FY2026 results (early December, est.):** not filed as of 2026-12-04. Re-value on them.
4. **KURA after ASH (2026-12-14 poster):** record the data. Re-value only if it changes the frontline chance or the peak sales evidence.
5. **Value candidates** with `valuation-3y`: STC, KRT, JKHY, then VEEV (fresh Q3 10-Q), the REITs (SPG, O after its casino check, HST) and the rest of `master.csv`. Check every screen P/E for tariff-refund one-offs (lessons 2026-12-05).
6. **Rebuild ACGL and AX** from the latest 10-Q (first-pass models).
7. **HALO:** record the end of the UK trial on EP 347 (~2026-12-18, est.).
8. **TIPT:** at the USIG closing or the FY2026 results (~2027-03-05, est.).
9. **Re-value at results:** SEIC and MSFT (~2027-01-27), GNTX (2027-01-29, est.), GAP (~2027-03-05, est.).
10. **Leads not yet judged:** DOX, ENOV (Form 4). UPBD and RM need the predatory-lending check first.

## Open decisions for the user
1. **SBC's patient-loan book** (open since 2026-12-01; evidence in `coverage/SBC/sources.md`): clear it with re-open triggers, or exclude it. Changes nothing today (OVERVALUED).
2. **v3 judgment parameters** (input correlation 0.6; thresholds 75% / 25%; risk-free 5.06% user-set): change them in `config/framework.yaml` if wanted.
3. **Scheduled prompt:** drop `claude/gifted-mayer-dma6a6` from the fetch list. The ref is gone, and listing it makes the combined fetch fail.
