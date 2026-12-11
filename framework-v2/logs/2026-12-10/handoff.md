# Handoff: market date 2026-12-10 (Friday pre-market run 2026-12-11), start here next run

*Standalone. Written 2026-12-11 ~09:00 New York by the scheduled daily run on `claude/cool-brown-mganav` (merged `origin/main`: already up to date; `origin/claude/gifted-mayer-dma6a6` still missing on the remote, eleventh run in a row; fetched each ref on its own). `origin/claude/cool-pascal-jsq98z` (last commit 2026-12-03) is older than 48 hours and was not merged. Replaces the 2026-12-09 handoff (in git history). Research only, not advice.*

## Today
- **Closes:** `watchlist/prices/2026-12-10.csv`, 53 tickers from one Massive grouped bar (LONN not in the bar, as before). Connectors passed (`connectors.md`).
- **A broad down day:** 26 of 53 names fell 3% or more. EIKN -8.3%, KLIC -6.9%, SII -6.0%, DUOL -5.9%, SBC -5.9%, LULU -5.5%, NVDA -5.5%, MSFT -3.6%.
- **New filings since 2026-12-09 (covered names):** SEIC 8-K 2026-12-10 (Item 5.02: retention options on 667,270 shares and 76,720 RSUs for the four named officers, plus two other officers not itemized; options vest only if adjusted EPS rises 25%). About 0.6% dilution at most: no re-value. MSFT 8-K and NVDA 10-Q/8-K of 2026-12-09 were already noted; NVDA is valued below.
- **New valuation: NVDA ⚑.** **FAIRLY VALUED\*: $125.57 vs median fair value $97.41, 35% chance worth more, 80% range $43.85-$206.95.** At correlation 0 / 1: 23% / 39% (OVERVALUED at 0).
  - Model: growth type. fcf0 $139,219.4M owner FCF (TTM OCF $158,863M less capex $10,140M, stock pay $7,675M, after-tax interest income $1,828.6M with one quarter ESTIMATED). 38.5% of $361,807M TTM revenue; EV / fcf0 21.6x.
  - Cost of equity 13.56%: beta 1.5 (JUDGMENT, not measured) + 1.0% governance premium. Marketable equities at 75% (+$36,666M) added; non-marketable (~$65B est.) left out. Modelled export-fine and litigation range: median $2B, P95 $15B.
  - Scenarios: Bad 25% (+10%/-30%, 25% margin, 14x), Weak 30%, Expected 30% (+35%/+5%, 37%, 20x, fair value $149.63), Strong 15%.
  - Levers: beta 1.0 with no premium 41%; multiples +4x 45%; Bad 15% / Expected 40% 43%; non-marketable investments at 50% 35%. None gets near 75%.
  - **Ethics hold (new user question):** late 10-Q, material weaknesses, the board's independent investigation of the CEO (Megaspeed), possible export fines "could be material", and SEC, DOJ, Commerce and state investigations that include NVIDIA's public disclosures. No regulator finding inside 3 years (the SEC 17(a) order of 2022-05-06 is outside the window).
- **Board at the 2026-12-10 closes: 0 UNDERVALUED, 22 FAIRLY VALUED, 3 OVERVALUED** (SBC, KRT, MSFT). VEEV moved from OVERVALUED\* (23%) to FAIRLY VALUED\* at about 25% after -2.1%. Closest to UNDERVALUED: YELP 71%\*, GNTX 60%, KURA 57%, NMIH 57%.
- `terminal.py check`: PASS (22 + 38 tests).

## Next work, in order
1. **Daily:** the next run after 16:15 New York on 2026-12-11. Save `watchlist/prices/2026-12-11.csv`, run `list_recent_filings` for covered names since 2026-12-10 first, then `python3 terminal.py board`.
2. **Weekly risk-free rate, due since 2026-12-07.** 5.06% was user-set on 2026-12-02. Confirm with the user before overwriting. Not changed today.
3. **KURA after ASH (2026-12-14 poster):** record the data. Re-value only if it changes the frontline chance or the peak sales evidence.
4. **NVDA follow-ups:** read the Q3 10-Q leases note (rule 16a, MISSING); measure a beta (no `bars_2y` file); watch for any regulator finding, an export self-report or a loss estimate (re-value and re-ask the user).
5. **Value candidates** with `valuation-3y`: the REITs (SPG, O after its casino check, HST), then the rest of `master.csv`. Software names: take capitalized software out of FCF. Importers: search the 10-Q for "IEEPA". Financials: check for negative tangible book. Every candidate: read the latest 10-Q's Item 4 and commitments note first.
6. **Rebuild ACGL and AX** from the latest 10-Q (first-pass models).
7. **HALO:** record the end of the UK trial on EP 347 (~2026-12-18, est.).
8. **TIPT:** at the USIG closing or the FY2026 results (~2027-03-05, est.).
9. **Re-value at results:** SEIC and MSFT (~2027-01-27), GNTX (2027-01-29, est.), JKHY (~2027-02-02, est.), STC (~2027-02-04, est.), NVDA (~2027-02-25, est.), VEEV (~2027-03-03, est.), GAP (~2027-03-05, est.), KRT (~2027-03-11, est.), LULU (~2027-03-18, est.).
10. **KRT, not yet read:** the auditor-change 8-K (Item 4.01, 2026-03-17; read it on EDGAR).
11. **Leads not yet judged:** DOX, ENOV (Form 4). UPBD and RM need the predatory-lending check first.

## Open decisions for the user
1. **NVDA: open government investigations** (new 2026-12-11): keep as eligible until a finding, or exclude now. Changes no verdict today (FAIRLY VALUED, 35%).
2. **KRT: CBP EAPA 7796 evasion finding** (open since 2026-12-07): exclude, or clear with re-open triggers. Changes no verdict today (OVERVALUED, 18%).
3. **STC: TDI order 2025-9573** (open since 2026-12-06): exclude, or clear. Changes no verdict today (FAIRLY VALUED, 28%).
4. **SBC's patient-loan book** (open since 2026-12-01): clear it with re-open triggers, or exclude it. Changes nothing today (OVERVALUED).
5. **Risk-free rate:** keep 5.06% as a fixed hurdle, or refresh it weekly from the 10-year.
6. **v3 judgment parameters** (input correlation 0.6; thresholds 75% / 25%): change them in `config/framework.yaml` if wanted.
7. **Scheduled prompt:** drop `claude/gifted-mayer-dma6a6` from the fetch list. The ref is gone, and listing it makes the combined fetch fail.
