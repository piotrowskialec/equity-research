# Handoff: market date 2026-12-09 (Thursday pre-market run 2026-12-10), start here next run

*Standalone. Written 2026-12-10 ~08:45 New York by the scheduled daily run on `claude/cool-brown-mganav` (merged `origin/main`: already up to date; `origin/claude/gifted-mayer-dma6a6` still missing on the remote, tenth run in a row; fetched each ref on its own). `origin/claude/cool-pascal-jsq98z` (last commit 2026-12-03) is older than 48 hours and was not merged. Replaces the 2026-12-08 handoff (in git history). Research only, not advice.*

## Today
- **Closes:** `watchlist/prices/2026-12-09.csv`, 53 tickers from one Massive grouped bar (LONN not in the bar, as before). Connectors passed (`connectors.md`).
- **New filings since 2026-12-08 (covered names):** MSFT 8-K (Item 5.07, shareholder vote results); SEIC 8-K (semi-annual dividend raised from $0.52 to $0.56); NVDA 10-Q and 8-K (a candidate, not valued yet); LULU 8-K and 10-Q (already in the 2026-12-08 re-value). No valued name needed re-valuing.
- **New valuation: VEEV.** **OVERVALUED\*: $276.22 vs median fair value $222.98, 23% chance worth more, 80% range $156.12-$317.84.** At correlation 0 / 1 the chance is 14% / 28%, so the verdict rests on the correlation judgment.
  - Model: growth type. fcf0 $933.49M is owner FCF: TTM GAAP OCF $1,709.4M, less excess tax benefit, capex (both ESTIMATE, 9M x 4/3), stock pay $503.2M, and after-tax interest on $7.73B of net cash ($229.6M). That is 25.9% of $3,600.3M TTM revenue, and EV / fcf0 is 40.2x.
  - Scenarios: Bad 20% (+9%/+6%, 20x), Weak 30%, Expected 35% (+14%/+12%, 27.5% margin, 32x, fair value $262.35), Strong 15% (40x).
  - Levers (rule 69): each one alone moves the verdict to FAIRLY VALUED except the interest strip: multiple +6x 40%, margin +1.5 points 28%, upside weights 32%, beta 0.8 26%. Read it as on the edge of OVERVALUED; the price asks for today's 40x multiple to hold.
  - Ethics: FTC, SEC, state AG and data-protection searches found nothing; only private suits (IQVIA, Medidata, Sparta), all settled. Eligible.
- **Board at the 2026-12-09 closes: 0 UNDERVALUED, 20 FAIRLY VALUED, 4 OVERVALUED** (SBC, KRT, VEEV, MSFT). Closest: YELP 67%, GNTX 59%, KURA 57%, NMIH 55%. LULU 42% after +3.7% on its results day.
- Big moves on the day: WVE +5.3%, OSPN -4.6%, MSFT -4.0%, EIKN +4.1%, LULU +3.7%.
- `terminal.py check`: PASS (22 + 38 tests).

## Next work, in order
1. **Daily:** the next run after 16:15 New York on 2026-12-10. Save `watchlist/prices/2026-12-10.csv`, run `list_recent_filings` for covered names since 2026-12-09 first, then `python3 terminal.py board`.
2. **Weekly risk-free rate, due since 2026-12-07.** 5.06% was user-set on 2026-12-02. Confirm with the user before overwriting. Not changed today.
3. **KURA after ASH (2026-12-14 poster):** record the data. Re-value only if it changes the frontline chance or the peak sales evidence.
4. **Value candidates** with `valuation-3y`: NVDA (fresh 10-Q 2026-12-09), then the REITs (SPG, O after its casino check, HST) and the rest of `master.csv`. Software names: take capitalized software out of FCF. Importers: search the 10-Q for "IEEPA". Financials: check for negative tangible book.
5. **Rebuild ACGL and AX** from the latest 10-Q (first-pass models).
6. **HALO:** record the end of the UK trial on EP 347 (~2026-12-18, est.).
7. **TIPT:** at the USIG closing or the FY2026 results (~2027-03-05, est.).
8. **Re-value at results:** SEIC and MSFT (~2027-01-27), GNTX (2027-01-29, est.), JKHY (~2027-02-02, est.), STC (~2027-02-04, est.), VEEV (~2027-03-03, est.; also replace the two Q4 ESTIMATEs from the 10-K), GAP (~2027-03-05, est.), KRT (~2027-03-11, est.), LULU (~2027-03-18, est.).
9. **KRT, not yet read:** the auditor-change 8-K (Item 4.01, 2026-03-17; read it on EDGAR).
10. **Leads not yet judged:** DOX, ENOV (Form 4). UPBD and RM need the predatory-lending check first.

## Open decisions for the user
1. **KRT: CBP EAPA 7796 evasion finding** (open since 2026-12-07): exclude, or clear with re-open triggers. Changes no verdict today (OVERVALUED, 15%).
2. **STC: TDI order 2025-9573** (open since 2026-12-06): exclude, or clear. Changes no verdict today (FAIRLY VALUED, 28%).
3. **SBC's patient-loan book** (open since 2026-12-01): clear it with re-open triggers, or exclude it. Changes nothing today (OVERVALUED).
4. **Risk-free rate:** keep 5.06% as a fixed hurdle, or refresh it weekly from the 10-year.
5. **v3 judgment parameters** (input correlation 0.6; thresholds 75% / 25%): change them in `config/framework.yaml` if wanted.
6. **Scheduled prompt:** drop `claude/gifted-mayer-dma6a6` from the fetch list. The ref is gone, and listing it makes the combined fetch fail.
