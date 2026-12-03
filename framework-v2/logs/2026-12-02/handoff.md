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
- **Correlation check (added later on 2026-12-02, after a Monte Carlo audit the user asked for):** every card now gives the chance worth more than the price at input correlation 0 and 1 and says whether the verdict holds; the board marks the ones that do not with \*. At the 2026-12-01 closes: **SBC and TROW** (both FAIRLY VALUED at correlation 1). SBC's full audit is in `coverage/SBC/sources.md` (Monte Carlo audit): sound numerically; its levers are the correlation, the 40% cash haircut, the scenario chances and the multiples, and no single change lifts the chance above 29%.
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
1. **SBC's patient-loan book** (open since 2026-12-01; evidence added 2026-12-02 in `coverage/SBC/sources.md`, Ethics review): lender Medical Payment Co., Ltd. (75% owned); $15.4M / $20.5M / $14.2M of treatment financed in 2023 / 2024 / 2025; implied yield about 6-9% a year (APR not disclosed; Japan's legal ceilings are 15-20%); credit-loss provisions about 1-3%; interest income at most 0.7% of revenue; stopped November 2025 (reason not given); licence status not found; no regulator finding. Options: (a) clear it, re-opening if lending restarts, a regulator or court finds against the clinics' sales or credit practices, or an APR above the legal ceiling appears; (b) exclude as a precaution. It changes nothing today: SBC is OVERVALUED (UNDERVALUED only at or below about $2.08).
2. **The v3 judgment parameters** above (input correlation 0.6; verdict thresholds 75% / 25%) are mine, set on 2026-12-02. Change them in `config/framework.yaml` if you want a stricter or looser verdict; `terminal.py value <T>` and `board` then rewrite the cards.

## Later on 2026-12-02: value screen, three new names, MoS board
- Merged `claude/cool-pascal-jsq98z` and `claude/cool-brown-mganav` into `main` (29c4308).
- Hurdle set by the user: risk-free 5.06% + 5.0% ERP (measured 10-year was 4.93% on 2026-11-30). All 17 cards re-run.
- Screen: `screens/2026-12-02-value-screen/README.md`. Valued LULU, YELP, CTSH; GAP, CRUS, DFIN added as candidates.
- Board columns now: Ticker | Price | FMV_0 (P50) | MoS % | P(Undervalued) | Downside (P10) | Mean | Verdict.
- Board: 0 UNDERVALUED. Best: LULU (MoS +22.6%, 69%; 80% at correlation 0), then YELP (+19.5%, 67%). CTSH 34%.
- Next: LULU Q3 FY2026 results (early December, est.: date not confirmed) — re-value on them; value GAP next.

## 2026-12-03: Monte Carlo v3.1, all 17 re-valued
- Per-path input correlation (0.3-0.9) and extended Bad/Strong tails (`config/framework.yaml` `monte_carlo`); sampling error on every card.
- No verdict changed; P10 downsides lower everywhere; medians within 1%. Board still on 2026-12-01 closes (2026-12-02 close not yet available from Massive or MetricDuck).

## 2026-12-03 (later): SBC ethics cleared; v3.2 cash at face
- SBC ethics cleared by the user (re-open triggers in `model.json`). Deeper look: still OVERVALUED (median $3.90, 24%); lever table in `coverage/SBC/sources.md`.
- Engine v3.2: today's net cash at face value for growth models. All 17 re-run on the 2026-12-01 closes.
- Open for the user: SBC's 40% cash haircut and 2.5% governance premium both price founder control (user-confirmed 2026-12-02). Keeping both is a choice; dropping the haircut alone gives median $4.69, 33%.
