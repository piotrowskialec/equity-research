# Handoff: market date 2026-12-25 (Saturday run 2026-12-26), start here next run

*Standalone. Written 2026-12-26 ~08:40 New York by the scheduled daily run on `claude/cool-brown-mganav` (merged `origin/main`: already up to date; `origin/claude/gifted-mayer-dma6a6` still missing on the remote, twenty-sixth run in a row; the combined fetch failed, refs fetched on their own). Research only, not advice.*

## Today
- **Market closed** 2026-12-25 (Christmas): grouped bar OK with 0 records, no prices file. Board still at the 2026-12-24 closes. Connectors passed (`connectors.md`).
- **New filings since 2026-12-24 (covered names):** none (`list_recent_filings`; the feed's newest filing is dated 2026-12-23).
- **DECK valued (first time): FAIRLY VALUED, 44%** (38% at correlation 0, 48% at 1: verdict holds). $76.37 vs median $72.46, 80% range $45.30-$113.21 (growth model, measured beta 1.15, cost of equity 10.81%).
  - fcf0 $931.553M (16.70% of TTM revenue $5,577.0M) = FCF 1,052.593 − stock pay 46.051 − after-tax IEEPA tariff refund + interest in Q2 FY2027 37.730 − after-tax interest on cash 37.259. Net cash $1,209.7M (September seasonal low), no debt. 133.48M shares. EV/fcf0 9.64x.
  - Stock −67% from $222.84 (2025-01-30) to $73.00 (2026-12-15); growth slowed to +3.5% (Q2), DTC comps −6.4%; FY2027 guide +4.2-4.6% revenue.
  - Levers: multiples −20% 28%, +20% 58%; margins ∓2 pts 32% / 56%; Bad 35% 35%; all generous 71%. None reaches either threshold. Top drivers: multiple (+0.87), margin (+0.86).
  - Eligibility: SEC, FTC, state-AG, CFPB searches: no finding. Cleared, no hold.
- **Board at the 2026-12-24 closes: 0 UNDERVALUED, 29 FAIRLY VALUED, 10 OVERVALUED.** Top: YELP 71%\*, GNTX 58%, KURA 57%, AII 52%, NMIH 52%, ZION 48%. DECK 12th.
- `terminal.py check`: PASS (22 + 38 tests).

## Next work, in order
1. **Daily:** Monday 2026-12-28 morning `market_date.py` returns 2026-12-25 (holiday) or the 2026-12-24 session: no new closes; run the filing check and value a candidate. Next closes: 2026-12-28 after 16:15 New York.
2. **Value candidates** with `valuation-3y`: next `CANDIDATE` in `master.csv` (DHR, GRBK, EIKN, OSPN, MLI, SSD, XZO, CRUS, DFIN).
3. **DECK follow-ups:** source UGG's past fashion cycles (the Bad case rests on them, unsourced); read the DEF 14A; the remaining IEEPA refunds (~10% of submitted amounts not received) and what tariffs replace IEEPA; Q3 FY2027 results ~2027-01-28 (est.): re-value.
4. **PCTY, NFLX, DUOL, KLIC follow-ups:** as in the 2026-12-24 and 2026-12-23 handoffs.
5. **Beta:** KLIC, DUOL and DECK use measured betas; NFLX, PCTY, YELP, ADSK, FICO, NVDA still use 1.0.
6. Items 2-16 of the 2026-12-18 handoff stand unchanged.

## Open decisions for the user (unchanged from 2026-12-24)
1. **QNST: do-not-call consent order** (since 2026-12-15). FAIRLY VALUED, 39%.
2. **O: gambling exposure** (since 2026-12-13): gaming 3.1% of ABR. OVERVALUED\*.
3. **NVDA: open government investigations** (since 2026-12-11). FAIRLY VALUED\*.
4. **KRT: CBP EAPA 7796 evasion finding** (since 2026-12-07). OVERVALUED.
5. **STC: TDI order 2025-9573** (since 2026-12-06). FAIRLY VALUED\*.
6. **SBC's patient-loan book** (since 2026-12-01). OVERVALUED.
7. **Risk-free rate:** keep 5.06% fixed, or refresh weekly (due since 2026-12-07; not changed).
8. **v3 judgment parameters** (input correlation 0.6; thresholds 75% / 25%).
9. **Scheduled prompt:** drop `claude/gifted-mayer-dma6a6` from the fetch list (ref gone; the combined fetch fails).
10. **Beta method:** measured for KLIC, DUOL, DECK; default 1.0 elsewhere. Adopt for all names?
11. **PCTY's Texas unlicensed-money-transmission order** classified as not deceptive (for information).
