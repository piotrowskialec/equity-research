# Handoff: market date 2026-12-15 (Wednesday pre-market run 2026-12-16), start here next run

*Standalone. Written 2026-12-16 ~09:00 New York by the scheduled daily run on `claude/cool-brown-mganav` (merged `origin/main`: already up to date; `origin/claude/gifted-mayer-dma6a6` still missing on the remote, sixteenth run in a row; the combined fetch failed, each ref fetched on its own). Research only, not advice.*

## Today
- **Closes:** `watchlist/prices/2026-12-15.csv` (Massive grouped bar, 53 of 54 tickers, LF). Connectors passed (`connectors.md`). Biggest moves: EIKN -10.3%, RELY -6.4%, YELP -6.3%, JKHY -5.4%; KURA +3.1%.
- **New filings since 2026-12-14 (all covered names and candidates):** three 8-Ks, none changes fundamentals, no re-value:
  - O (0000726728-26-000070, Item 7.01): reorganization into an UPREIT holding-company structure, effective ~2027-01-01; the company expects no material impact on financials, debt or dividends (Issuer-published).
  - CTSH (0001058290-26-000043, Item 5.03): bylaw amendments (advance notice, universal proxy, exclusive federal forum).
  - XZO (0001193125-26-497513, Item 5.02): officer pay arrangement.
- **First UNDERVALUED on the v3 board: YELP UNDERVALUED\* at 76%** ($17.46 vs median fair value $24.49, 80% range $13.76-$43.00). **The verdict rests on the correlation judgment:** 88% at correlation 0, 71% (FAIRLY VALUED) at correlation 1. It crossed on a -6.3% day: no filing and no news found for the move (web search). Model unchanged since 2026-12-01; the card (`coverage/YELP/fair_value.md`) is at its model price $19.61 (67%). User notified.
- **New valuation: ZION (Zions Bancorporation, financial model). FAIRLY VALUED: $53.42 vs median fair value $55.89, 57% chance worth more, 80% range $40.21-$74.17.** Correlation 0 / 1: 57% / 58% (holds).
  - Tangible book $43.50 (10-Q Q3 2026), P/TBV 1.23x; ROTCE 16.2% in Q3 on near-zero credit losses (net charge-offs 0.02%, an $8M provision benefit). Q2's $191M after-tax Visa/SBIC gains removed. Payout 27%; shares -1.8% a year; beta 1.01 measured (104 weeks).
  - Scenarios: Bad 20% (charge-offs ~1%, ROTCE 6% -> 10%, 0.90x), Weak 25%, Expected 40% (14.5% -> 14%, 1.35x), Strong 15%. Top driver: year-3 P/TBV (+0.98).
  - Weakest input: AOCI of -$1,989M (-$13.72 a share) sits inside tangible book and its accretion is not modelled (MISSING: schedule). Leaving it out is conservative.
  - **ZION -19% in 20 days, but KRE (regional banks) -17.2% over the same window:** a sector move; the cause of the sector fall is not known (not enough evidence). Worth watching AX and NMIH for the same pressure.
  - Ethics: no regulator finding in 3 years (parent and five affiliates searched by name); overdraft fees rising (Q3 10-Q) recorded, not an exclusion.
- **Board at the 2026-12-15 closes: 1 UNDERVALUED (YELP\*), 24 FAIRLY VALUED, 5 OVERVALUED** (SPG\*, KRT, SBC, MSFT, HST). Next closest: GNTX 62%, NMIH 59%, KURA 57%, AII 57%, ZION 57%.
- `terminal.py check`: PASS (22 + 38 tests).

## Next work, in order
1. **Daily:** next run after 16:15 New York on Wednesday 2026-12-16. Save `watchlist/prices/2026-12-16.csv`, run `list_recent_filings` for covered names since 2026-12-15 first, then `python3 terminal.py board`.
2. **YELP (rule 69):** the verdict rests on the correlation judgment. Test the other big levers (scenario chances, year-3 multiple, the share-change input) and write the result into `coverage/YELP/sources.md`. Check the YELP model against its latest 10-Q once more before the user acts on it.
3. **Weekly risk-free rate, due since 2026-12-07.** 5.06% was user-set on 2026-12-02. Confirm with the user before overwriting. Not changed today.
4. **ZION follow-ups:** the AOCI accretion schedule (10-K securities maturity table); the exact loan total; Zions Bank and TCBNW ethics searches by name; re-value at Q4 results (~2027-01-19, est.).
5. **KURA after ASH (2026-12-14):** record the data from the release. Re-value only if it changes the frontline chance or the peak-sales evidence.
6. **Value candidates** with `valuation-3y`: next `CANDIDATE` in `master.csv` (JANX, WVE, ...).
7. **QNST follow-ups:** HomeBuddy revenue (organic growth, MISSING); the 10-K's full tax note (NOL expiry years); verify Hudson v. QuinStreet on the docket; re-value at FQ2 results (~2027-02-04, est.).
8. **SPG follow-ups:** the debt maturity ladder, Other Platform Investments, leasing commissions (MISSING); FY2026 capex at results (~2027-02-01, est.).
9. **NVDA follow-ups:** the Q3 10-Q leases note (MISSING); measure a beta; watch for any regulator finding.
10. **Rebuild ACGL and AX** from the latest 10-Q (first-pass models).
11. **HALO:** record the end of the UK trial on EP 347 (~2026-12-18, est.).
12. **O:** UPREIT reorganization effective ~2027-01-01; check the closing 8-K for any change to the debt issuer or covenants.
13. **TIPT:** at the USIG closing or FY2026 results (~2027-03-05, est.).
14. **Re-value at results:** ZION (~2027-01-19, est.), SEIC and MSFT (~2027-01-27), GNTX (2027-01-29, est.), SPG (~2027-02-01, est.), JKHY (~2027-02-02, est.), STC (~2027-02-04, est.), QNST (~2027-02-04, est.), HST (~2027-02-17, est.), NVDA (~2027-02-25, est.), VEEV (~2027-03-03, est.), GAP (~2027-03-05, est.), KRT (~2027-03-11, est.), LULU (~2027-03-18, est.).
15. **KRT, not yet read:** the auditor-change 8-K (Item 4.01, 2026-03-17).
16. **Leads not yet judged:** DOX, ENOV (Form 4). UPBD and RM need the predatory-lending check first.

## Open decisions for the user
0. **YELP UNDERVALUED\*** (new 2026-12-16): the only UNDERVALUED name, and only at the house correlation 0.6 (71% at 1). No eligibility question.
1. **QNST: do-not-call consent order** (since 2026-12-15): NY DOS 2025-C-052902, $110,000; exclude, or clear as telemarketing compliance. FAIRLY VALUED, 41%.
2. **O: gambling exposure** (since 2026-12-13): gaming 3.1% of ABR. FAIRLY VALUED, 29%.
3. **NVDA: open government investigations** (since 2026-12-11). FAIRLY VALUED, 38%.
4. **KRT: CBP EAPA 7796 evasion finding** (since 2026-12-07). OVERVALUED, 20%.
5. **STC: TDI order 2025-9573** (since 2026-12-06). FAIRLY VALUED, 30%.
6. **SBC's patient-loan book** (since 2026-12-01). OVERVALUED.
7. **Risk-free rate:** keep 5.06% fixed, or refresh weekly from the 10-year.
8. **v3 judgment parameters** (input correlation 0.6; thresholds 75% / 25%). YELP's verdict now turns on the 0.6.
9. **Scheduled prompt:** drop `claude/gifted-mayer-dma6a6` from the fetch list (ref gone; the combined fetch fails).
- *Note (not a hold), ZION:* overdraft fee income rising (Q3 2026 10-Q). Not an exclusion under the rules.
