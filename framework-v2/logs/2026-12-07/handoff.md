# Handoff: market date 2026-12-07 (Tuesday pre-market run 2026-12-08), start here next run

*Standalone. Written 2026-12-08 ~08:45 New York by the scheduled daily run on `claude/cool-brown-mganav` (merged `origin/main`: already up to date; `origin/claude/gifted-mayer-dma6a6` still missing on the remote, eighth run in a row; fetched each ref on its own). Replaces the 2026-12-04 handoff (in git history). Research only, not advice.*

## Today
- **Closes:** `watchlist/prices/2026-12-07.csv`, 53 tickers from one Massive grouped bar. Connectors passed (`connectors.md`).
- **New filings since 2026-12-04 (covered names and next candidates):** SEIC 8-K Item 5.02 (2026-12-07): Michael F. Lane, EVP and Head of Global Asset Management, terminated without cause; company says amicable and unrelated to performance. No model change. VEEV 10-Q (2026-12-04, already known).
- **Valued: JKHY** (Jack Henry, bank-technology compounder) on the `growth` model. **FAIRLY VALUED: $173.63 vs median fair value $148.63, 28% chance worth more, 80% range $102.64-$203.91.** At correlation 0 it is 19% (OVERVALUED), at 1 it is 31%, so the verdict rests on the correlation judgment (board \*). fcf0 $484.71M (18.6% of sales; ESTIMATE): the company's own FCF after capitalized software, less asset-sale proceeds and stock pay, with deconversion fees cut to the FY2027 guide. EV/fcf0 25.0x. Top driver: year-3 multiple (+0.91). Weakest input: the multiple (judgment; history exists only as P/E, 5-year median 31.6x). Levers one at a time: multiples +4x 49%, margins +1.5 points 39%, upside weight 39%, beta 0.8 32%. None reaches 75%. Ethics: clear (SEC 2016 and OCC/FDIC/Fed 2013 matters are outside 3 years; detail in `coverage/JKHY/sources.md`).
- **Board at the 2026-12-07 closes: 0 UNDERVALUED, 20 FAIRLY VALUED, 3 OVERVALUED** (JKHY 19th). Closest: **LULU 74%** (one point below the 75% line, marked \*), YELP 67%, GNTX 59%, KURA 57%.
- `terminal.py check`: PASS (22 + 38 tests).

## Next work, in order
1. **Daily:** the next run after 16:15 New York on 2026-12-08. Save `watchlist/prices/2026-12-08.csv` and run `python3 terminal.py board`. Watch LULU at the 75% line.
2. **Weekly risk-free rate, due since 2026-12-07.** The 5.06% was user-set on 2026-12-02. Confirm with the user whether it is a fixed hurdle before overwriting it. Not changed today.
3. **LULU Q3 FY2026 results (early December, est.):** not filed as of 2026-12-08 morning. Re-value on them; it sits one point from UNDERVALUED.
4. **KURA after ASH (2026-12-14 poster):** record the data. Re-value only if it changes the frontline chance or the peak sales evidence.
5. **Value candidates** with `valuation-3y`: VEEV (fresh Q3 10-Q), then the REITs (SPG, O after its casino check, HST) and the rest of `master.csv`. For software names, take capitalized software out of FCF (lessons 2026-12-08). For any importer, search the 10-Q for "IEEPA" (2026-12-07). Check financials' P/B for negative tangible book (2026-12-06).
6. **Rebuild ACGL and AX** from the latest 10-Q (first-pass models).
7. **HALO:** record the end of the UK trial on EP 347 (~2026-12-18, est.).
8. **TIPT:** at the USIG closing or the FY2026 results (~2027-03-05, est.).
9. **Re-value at results:** SEIC and MSFT (~2027-01-27), GNTX (2027-01-29, est.), JKHY (~2027-02-02, est.), STC (~2027-02-04, est.), GAP (~2027-03-05, est.), KRT (~2027-03-11, est.).
10. **KRT, not yet read:** the auditor-change 8-K (Item 4.01, 2026-03-17; read it on EDGAR).
11. **Leads not yet judged:** DOX, ENOV (Form 4). UPBD and RM need the predatory-lending check first.

## Open decisions for the user
1. **KRT: CBP EAPA 7796 evasion finding** (open since 2026-12-07): exclude, or clear with re-open triggers. Changes no verdict today (OVERVALUED, 18%).
2. **STC: TDI order 2025-9573** (open since 2026-12-06): exclude, or clear. Changes no verdict today (FAIRLY VALUED, 29%).
3. **SBC's patient-loan book** (open since 2026-12-01): clear it with re-open triggers, or exclude it. Changes nothing today (OVERVALUED).
4. **Risk-free rate:** keep 5.06% as a fixed hurdle, or refresh it weekly from the 10-year.
5. **v3 judgment parameters** (input correlation 0.6; thresholds 75% / 25%): change them in `config/framework.yaml` if wanted.
6. **Scheduled prompt:** drop `claude/gifted-mayer-dma6a6` from the fetch list. The ref is gone, and listing it makes the combined fetch fail.
