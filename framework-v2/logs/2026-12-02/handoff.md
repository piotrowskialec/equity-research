# Handoff: 2026-12-02, start here next run

*Standalone: this note replaces `logs/2026-12-01/handoff.md`. Written on 2026-12-02 (New York market date 2026-12-01; the 2026-12-02 session was still open) after the **v3 simplification** (user brief: "Make this system simpler and more effective. One goal: find undervalued companies and measure their fair value relative to the current market price, nothing else. Every Monte Carlo shall assist in that."). Work on branch `claude/cool-pascal-jsq98z`. Research only, not advice.*

## Where things stand
- **One measurement.** `engine/value.py`: fair value today = the model's 3-year value per share (price plus dividends) ÷ (1 + cost of equity)³ + adjustments. One Monte Carlo for every company (10,000 paths, seed 42) draws every scenario input along the Bad → Strong ladder and gives the fair value distribution, the chance the stock is worth more than its price and one verdict: **UNDERVALUED** ≥ 75%, **OVERVALUED** ≤ 25%, **FAIRLY VALUED** between. `terminal.py` has three commands: `board`, `value <T>`, `check`.
- **Removed** (restorable from git; the last pre-v3 commit is `906f43a`): the eight gates, buy-below and trim-above, buy windows, loss budget and position sizes, events and implied moves, the scorecard, macro regime, base rates, discrepancy and dislocation screens, compounder scores, the discovery log, portfolio stress, the catalyst radar, the calibration audit, daily reports and alerts, drawdown anchors, the report template, three agents (fundamentals, risk, report writer), 20 tools and 6 test files. Old narrative reports are in `archive/reports/<T>/`.
- **Judgment parameters** (`config/framework.yaml`; each is a choice, not a fact): risk-free rate 4.93% (10-year, 2026-11-30), equity risk premium 5.0% (Kroll), default beta 1.0, input correlation 0.6, verdict thresholds 75% and 25%.
- **`watchlist/master.csv`** (48 names, CRLF): 14 VALUED, 28 CANDIDATE (the 10 legacy re-values and XZO joined the candidates: the $5M trading floor was retired), 1 NOT_ENOUGH_EVIDENCE (HALO), 4 EXCLUDED, 1 OUT_OF_UNIVERSE. The drawdown columns were dropped. `terminal.py check` now fails a covered company that is not VALUED, and a VALUED row without a model.
- **Board at the 2026-12-01 closes** (`watchlist/board.md`): **0 UNDERVALUED, 11 FAIRLY VALUED, 3 OVERVALUED.**

  | Rank | Company | Price | Median fair value | 80% range | Chance worth more | Verdict |
  |---|---|---|---|---|---|---|
  | 1 | GNTX | $19.89 | $22.42 | $11.86–$35.95 | 60% | FAIRLY VALUED |
  | 2 | NMIH | $37.59 | $38.82 | $19.92–$51.88 | 55% | FAIRLY VALUED |
  | 3 | AII | $28.89 | $30.20 | $15.08–$48.78 | 54% | FAIRLY VALUED |
  | 12 | TROW | $104.77 | $84.30 | $38.85–$118.80 | 25% | OVERVALUED |
  | 13 | SBC ⚑ | $5.95 | $3.47 | $1.35–$7.27 | 20% | OVERVALUED |
  | 14 | MSFT | $475.46 | $238.23 | $156.19–$421.46 | 3% | OVERVALUED |

  GNTX was a BUY under the v2.1 gates; on the one measurement its edge is thin (60%, +12.7% to the median), as its old cross-checks said. Two models are first passes (ACGL, AX): rebuild them before leaning on their cards.
- **Determinism:** every card is byte-identical under Python 3.11 / numpy 2.4.6 and Python 3.13 / numpy 2.5.3, so `check` (and CI) can compare the committed cards with a fresh run.
- **Carried facts (still true):** SEC filing watermark **0001104659-26-133368** (STC 8-K, filed 2026-12-01): read filings after it to find companies whose fundamentals changed. SBC's patient-loan APR, fee size and charge-offs are not disclosed (10-Q Note 2(f), 10-K). The macro tool was retired, so funding stress is no longer tracked; its last readings were SOFR − IORB +13bp (2026-11-30) and +12bp (2026-12-01), and it never changed a valuation.
- **Connectors:** Massive and MetricDuck worked on 2026-12-02 (earlier session); none were needed for the v3 code change.

## Next work, in order
1. **Daily:** after the 2026-12-02 close, save `watchlist/prices/2026-12-02.csv` and run `python3 terminal.py board` (`watchlist/DAILY_ROUTINE.md`).
2. **KURA: value with the biotech model before the ASH readout on 2026-12-12 (est.)**, or note why not (Q3 10-Q, cash runway, the KOMET-008 slot, ethics searches).
3. **Weekly: refresh the risk-free rate** (`valuation.risk_free_rate`, Massive `/fed/v1/treasury-yields`, 10-year) by 2026-12-07, then re-run the board.
4. **Value candidates** with the `valuation-3y` skill, most promising first: TIPT (net cash 910.0M vs market value 640.4M), STC, KRT, JKHY, then the REITs (SPG, O after its casino check, HST) and the rest of `master.csv`.
5. **Rebuild ACGL and AX** from the latest 10-Q (first-pass models, 2026-11-26).
6. **HALO:** record the end of the UK trial on EP 347 (about 2026-12-18, est.) and any judgment date (`screens/2026-11-25-candidates/HALO-2026-11-27.md`).
7. **Re-value at results:** the dates are in `master.csv` (`next_step`), first SEIC and MSFT (~2027-01-27) and GNTX (2027-01-29 est.).
8. **Leads not yet judged:** DOX, ENOV (Form 4); UPBD and RM need the predatory-lending check before any work.

## Open decisions for the user
1. **SBC's patient-loan book** (open since 2026-12-01): unsecured, interest-bearing installment loans to patients of the related-party clinics, February 2023 to November 2025; run-off $6.29M at 2026-09-30. Predatory lending under the exclusion, or not? Until you answer, the board flags it ⚑ and it is valued but not eligible.
2. **The v3 judgment parameters** above (input correlation 0.6; verdict thresholds 75% / 25%) are mine, set on 2026-12-02. Change them in `config/framework.yaml` if you want a stricter or looser verdict; `terminal.py value <T>` and `board` then rewrite the cards.
