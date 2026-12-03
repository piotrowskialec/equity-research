# Handoff: market date 2026-12-02, start here next run

*Standalone: replaces the earlier note in this folder (written on 2026-12-02 for the 2026-12-01 closes; its content is carried below). Written 2026-12-03 08:30 New York by the scheduled daily run on `claude/cool-brown-mganav` (merged `origin/main` c30ea11; `origin/claude/gifted-mayer-dma6a6` does not exist on the remote, third run in a row: the scheduled prompt still names it, user action). Research only, not advice.*

## Today
- **Connectors:** MetricDuck and Massive passed (`connectors.md`).
- **Closes:** `watchlist/prices/2026-12-02.csv`, 53 tickers, Massive grouped daily bar (GAP, CRUS, DFIN now included).
- **New filings since the watermark (0001104659-26-133368):** none for the 18 covered names or the leading candidates (MetricDuck `list_recent_filings` since 2026-12-01). Watermark unchanged.
- **Valued: KURA** (biotech model, before ASH). **FAIRLY VALUED: $8.61 vs median fair value $8.49, 43% chance worth more, 80% range $2.18-$17.16.** The answer is binary on KOMET-017 (topline 2028): fail branches $2.18-$3.50, success branches $8.49-$17.16. Top driver: the KOMET-017 outcome (57.8% industry Phase 3 default, not overridden). Weakest inputs: frontline peak sales $2,300M and Kura's 38% share (estimates); 3-year burn $810M funded by an assumed $400M raise at $7.30. The ASH poster (KOMET-007 long-term) is on 2026-12-14 per the 10-Q, not 2026-12-12; the oral dates were not confirmed.
- **Board at the 2026-12-02 closes: 0 UNDERVALUED, 16 FAIRLY VALUED, 2 OVERVALUED.** Best: LULU $103.91 vs $134.28 (69%), YELP $19.68 vs $24.36 (66%), GNTX (60%). **TROW moved OVERVALUED → FAIRLY VALUED** (25%, at the threshold; price $104.77 → $104.01): noise at the boundary, not news.
- **Environment:** the fresh container had no numpy or pytest; `requirements.txt` now lists pytest (rule 65: no surprise dependency). `pip install -r requirements.txt` before `terminal.py`.
- `terminal.py check`: PASS (22 + 38 tests).

## Next work, in order
1. **Daily:** after the 2026-12-03 close, save `watchlist/prices/2026-12-03.csv` and `python3 terminal.py board`.
2. **Weekly risk-free rate by 2026-12-07.** Note: the 5.06% in `config/framework.yaml` was set by the user on 2026-12-02 (measured 10-year was 4.93% on 2026-11-30). The routine says refresh weekly; confirm with the user whether the 5.06% is a fixed hurdle before overwriting it.
3. **KURA after ASH (2026-12-14 poster; orals date unconfirmed):** record the data; re-value only if it changes the frontline chance or peak sales evidence.
4. **LULU Q3 FY2026 results (early December, est.):** re-value on them.
5. **Value candidates** with `valuation-3y`: TIPT (net cash 910.0M vs market value 640.4M), GAP, STC, KRT, JKHY, then the REITs (SPG, O after its casino check, HST) and the rest of `master.csv`.
6. **Rebuild ACGL and AX** from the latest 10-Q (first-pass models).
7. **HALO:** record the end of the UK trial on EP 347 (~2026-12-18, est.).
8. **Re-value at results:** SEIC and MSFT (~2027-01-27), GNTX (2027-01-29 est.).
9. **Leads not yet judged:** DOX, ENOV (Form 4); UPBD and RM need the predatory-lending check first.

## Open decisions for the user
1. **SBC's patient-loan book** (open since 2026-12-01; evidence in `coverage/SBC/sources.md`): clear with re-open triggers, or exclude. Changes nothing today (OVERVALUED).
2. **v3 judgment parameters** (input correlation 0.6; thresholds 75% / 25%; risk-free 5.06% user-set): change in `config/framework.yaml` if wanted.
3. **Scheduled prompt:** drop `claude/gifted-mayer-dma6a6` from the fetch list (the ref is gone).
