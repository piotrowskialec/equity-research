# Handoff: market date 2026-12-23 (Thursday pre-market run 2026-12-24), start here next run

*Standalone. Written 2026-12-24 ~08:45 New York by the scheduled daily run on `claude/cool-brown-mganav` (merged `origin/main`: already up to date; `origin/claude/gifted-mayer-dma6a6` still missing on the remote, twenty-fourth run in a row; the combined fetch failed, refs fetched on their own). Research only, not advice.*

## Today
- **Closes saved:** `watchlist/prices/2026-12-23.csv` (Massive grouped bar, 52 tickers). Connectors passed (`connectors.md`). Moves over 4%: NVDA +4.4%, WVE +4.3%, LULU +4.1%.
- **New filings since 2026-12-22 (covered names):** only HCI 8-K 5.02 0001193125-26-506816 (already noted yesterday; no financial input).
- **NFLX valued (first time): FAIRLY VALUED, 37%.** $64.75 vs median $57.46, 80% range $34.28-$87.21 (growth model; correlation 0 / 1: 29% / 41%, verdict holds).
  - fcf0 $10,317.67M (20.20% of FY2026 revenue $51,083.9M) = FY2026 FCF guide ~12,000 (Q4 a claim) − WBD termination fee after tax 2,212 (ESTIMATE 21%) + Brazil prior-period non-income taxes 729 (non-routine per the 10-Q) − stock pay 539.2 + after-tax net interest 339.8. Interest to be paid: −$900.42M adjustment. Net debt $6,905.9M; 4,195.1M diluted shares; EV/fcf0 27.0x.
  - First run used the TTM (34%, OVERVALUED at correlation 0); switched to the FY2026 base under the 2026-12-21 rule before the commit (lessons entry).
  - Levers: multiples +20% 55%; margins +3 points 52%; Bad 10%/Expected 50% 45%; all three generous levers with beta 0.8 67%. Top drivers: year-3 multiple (+0.89), margin (+0.86).
  - Stock -58% from $133.92 (2025-06-30, split-adjusted) to $56.76 (2026-11-20) while revenue grew 12-16%; the Q3 letter names view-hours concern and an ad-revenue shortfall ($2.7B vs ~$3B). Cause beyond that: not enough evidence.
  - Eligibility: no regulator finding of deceptive practice found. Texas AG (2026-05-11) and Florida AG (2026) suits under deceptive-trade-practices acts are allegations (watch for a judgment or consent order). Dutch DPA €4.75M GDPR transparency fine (2024-12) classified by the 2026-11-26 user precedent (rule 42). No hold.
- **Board at the 2026-12-23 closes: 0 UNDERVALUED, 28 FAIRLY VALUED, 9 OVERVALUED.** Top: YELP 73%\*, GNTX 59%, KURA 57%, NMIH 54%, AII 53%, ZION 50%. NFLX 19th.
- `terminal.py check`: PASS (22 + 38 tests).

## Next work, in order
1. **Daily:** Thursday 2026-12-24 is a half day (13:00 close; `market_date.py` returns it only after 16:15 New York); Friday 2026-12-25 is a holiday (expect 0 rows: no prices file). Next run: save `watchlist/prices/2026-12-24.csv`, run `list_recent_filings` for covered names since 2026-12-23 first, then `python3 terminal.py board`.
2. **Value candidates** with `valuation-3y`: next `CANDIDATE` in `master.csv` (PCTY, DECK, DHR, GRBK, EIKN, OSPN, MLI, SSD, XZO, CRUS, DFIN).
3. **NFLX follow-ups:** re-value at Q4 2026 results (~2027-01-20, est.: last year's 8-K 2026-01-20) on FY2026 actuals and the 2027 guide; size of the Q4 real estate purchase; when the tax on the $2.8B fee is paid; measure a beta (Massive weekly bars vs SPY, the KLIC/DUOL method); Italian-language AGCM search; status of the Texas and Florida AG suits.
4. **DUOL / KLIC follow-ups:** as in the 2026-12-22 handoff (DUOL settlement and DTA split; KLIC FTC/state-AG searches; re-values at Q4 results).
5. **Beta:** KLIC and DUOL use measured betas; NFLX, YELP, ADSK, FICO, NVDA still use 1.0.
6. Items 2-16 of the 2026-12-18 handoff stand unchanged (WVE data, filing audit, JANX, YELP, risk-free rate, ZION, KURA, ADSK, FICO, STC interest gap, QNST/SPG/NVDA, ACGL/AX rebuild, HALO, O, results calendar, KRT, leads).

## Open decisions for the user
1. **QNST: do-not-call consent order** (since 2026-12-15): exclude, or clear as telemarketing compliance. FAIRLY VALUED, 40%.
2. **O: gambling exposure** (since 2026-12-13): gaming 3.1% of ABR. FAIRLY VALUED\*.
3. **NVDA: open government investigations** (since 2026-12-11). FAIRLY VALUED\*.
4. **KRT: CBP EAPA 7796 evasion finding** (since 2026-12-07). OVERVALUED.
5. **STC: TDI order 2025-9573** (since 2026-12-06). FAIRLY VALUED\*.
6. **SBC's patient-loan book** (since 2026-12-01). OVERVALUED.
7. **Risk-free rate:** keep 5.06% fixed, or refresh weekly from the 10-year (weekly refresh due since 2026-12-07; not changed).
8. **v3 judgment parameters** (input correlation 0.6; thresholds 75% / 25%).
9. **Scheduled prompt:** drop `claude/gifted-mayer-dma6a6` from the fetch list (ref gone; the combined fetch fails).
10. **Beta method:** measured (Blume-adjusted, 2-year weekly vs SPY) for KLIC and DUOL; default 1.0 elsewhere. Adopt for all names, or keep 1.0 as the default?
