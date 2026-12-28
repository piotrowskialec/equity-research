# Handoff: market date 2026-12-25 (Monday run 2026-12-28), start here next run

*Standalone. Written 2026-12-28 ~08:45 New York by the scheduled daily run on `claude/cool-brown-mganav` (merged `origin/main`: already up to date; `origin/claude/gifted-mayer-dma6a6` still missing on the remote, twenty-eighth run in a row; the combined fetch failed, refs fetched on their own). Replaces the Sunday 2026-12-27 handoff for this market date (that run valued DHR; its text is in git history, commit 51914e2). Research only, not advice.*

## Today
- **No new session:** market date still 2026-12-25 (Christmas holiday, confirmed 2026-12-26). Board still at the 2026-12-24 closes. Connectors passed (`connectors.md`).
- **New filings since 2026-12-24 (covered names):** none (`list_recent_filings`, 40 tickers, to 2026-12-28 07:46 ET).
- **GRBK valued (first time): OVERVALUED, 14%** (3% at correlation 0, 20% at 1: the verdict holds). $49.00 vs median $27.16, 80% range $15.67-$54.31 (growth model on 5-year normalized owner FCF, beta 1.0 default, cost of equity 10.06%).
  - fcf0 $74.72M = 3.880% (FY2021-25 owner FCF after NCI share, stock pay and preferred dividends ÷ revenue) × TTM revenue $1,925.76M. Net debt $264.38M incl. $50M preferred. EV/fcf0 31.9x; P/E 7.8x; P/B 1.06x.
  - Expected (35%): -3%/+6% growth, 6.5% FCF margin, 15x → $35.03 today. Bad (25%): $14.10.
  - Levers: margins +3 pts 36%; **cash conversion 100%** (FCF = net margin) **53%**; all generous together 64% (all FAIRLY VALUED); multiples -20% 6%. None reaches UNDERVALUED. Top driver: multiple (+0.87).
  - **Method caveat:** the FCF basis values GRBK at 0.59x its $46.10 book because about 10 years of owned lots turn into cash only after year 3 (question 14).
  - Eligibility: SEC, FTC, CFPB, Texas, Georgia and Florida AG searches: no regulator finding. FY2023-25 restatement (closing-cost incentives netted from revenue; net income and cash unchanged) and an adverse ICFR opinion (material weakness, 10-K/A 2026-05-11): governance flag, not a hold.
  - Fell 19% in ~20 sessions (60.45 → 49.00) and 39% from the $80.59 high: no company-specific cause found; sector (NAHB sentiment at a 15-year low, mortgage rates above 7%).
- **Board at the 2026-12-24 closes: 0 UNDERVALUED, 29 FAIRLY VALUED, 12 OVERVALUED** (41 names). Top: YELP 71%\*, GNTX 58%, KURA 57%, AII 52%, NMIH 52%, ZION 48%. GRBK 38th.
- `terminal.py check`: PASS (22 + 38 tests).

## Next work, in order
1. **Daily:** after 16:15 New York on Monday 2026-12-28 `market_date.py` returns 2026-12-28: save the grouped-bar closes and re-run the board (first new closes since 2026-12-24).
2. **Value candidates** with `valuation-3y`: next `CANDIDATE` in `master.csv` (EIKN, OSPN, MLI, SSD, XZO, CRUS, DFIN).
3. **GRBK follow-ups:** read the four 2026 officer-change 8-Ks (06-11, 07-30, 08-27, 10-26); search HUD and the Texas mortgage regulator (rule 40, mortgage arm); pull 5-year prices (MetricDuck windows); FY2026 results ~2027-02-24 (est.): re-value.
4. **DHR follow-ups:** Masimo's own FCF; DEF 14A and CEO-transition 8-Ks; all-time high; Q4 ~2027-01-27 (est.).
5. **DECK, PCTY, NFLX, DUOL, KLIC follow-ups:** as in the 2026-12-27, 2026-12-24 and 2026-12-23 handoffs.
6. **Beta:** KLIC, DUOL, DECK and DHR use measured betas; GRBK keeps 1.0 (measured 0.61, correlation 0.29); NFLX, PCTY, YELP, ADSK, FICO, NVDA still use 1.0.
7. Items 2-16 of the 2026-12-18 handoff stand unchanged.

## Open decisions for the user (1-13 unchanged from 2026-12-27)
1. **QNST: do-not-call consent order** (since 2026-12-15). FAIRLY VALUED, 39%.
2. **O: gambling exposure** (since 2026-12-13): gaming 3.1% of ABR. OVERVALUED\*.
3. **NVDA: open government investigations** (since 2026-12-11). FAIRLY VALUED\*.
4. **KRT: CBP EAPA 7796 evasion finding** (since 2026-12-07). OVERVALUED.
5. **STC: TDI order 2025-9573** (since 2026-12-06). FAIRLY VALUED\*.
6. **SBC's patient-loan book** (since 2026-12-01). OVERVALUED.
7. **Risk-free rate:** keep 5.06% fixed, or refresh weekly (due since 2026-12-07; not changed).
8. **v3 judgment parameters** (input correlation 0.6; thresholds 75% / 25%).
9. **Scheduled prompt:** drop `claude/gifted-mayer-dma6a6` from the fetch list (ref gone; the combined fetch fails).
10. **Beta method:** measured for KLIC, DUOL, DECK, DHR; default 1.0 elsewhere (GRBK kept 1.0 over a loose 0.61). Adopt for all names?
11. **PCTY's Texas unlicensed-money-transmission order** classified as not deceptive (for information).
12. **DHR: open DOJ investigation of acquired Masimo.** Agree with no hold, or set one?
13. **Rule 46 tool missing:** `tools/session_guard.py` is not in the repo; branch check done by hand (`git ls-remote`: `claude/cool-pascal-jsq98z` and `muse/integration-2026-12-19`, both older than 48 hours). Restore the tool or retire the rule?
14. **New: homebuilders on normalized FCF.** Rule 57 values GRBK at 0.59x book (median $27.16 vs $46.10 book) because land bought ahead turns into cash after year 3; with full cash conversion by 2029 the median is $51.53 (53%). Keep the FCF basis for builders, or allow a book-based cross-model (P/TBV) for land-heavy cyclicals?
