# Handoff: market date 2026-12-14 (Tuesday pre-market run 2026-12-15), start here next run

*Standalone. Written 2026-12-15 ~08:40 New York by the scheduled daily run on `claude/cool-brown-mganav` (merged `origin/main`: already up to date; `origin/claude/gifted-mayer-dma6a6` still missing on the remote, fifteenth run in a row; the combined fetch failed, each ref fetched on its own). Research only, not advice.*

## Today
- **Closes:** `watchlist/prices/2026-12-14.csv` (Massive grouped bar, 53 of 54 tickers, LF). Connectors passed (`connectors.md`). Biggest move: KURA -11.6% ($7.26 -> $6.42) after its ASH data; still FAIRLY VALUED (57%) on the unchanged model.
- **New filings since 2026-12-11 (all covered names and candidates):** none (`list_recent_filings`). No re-value.
- **New valuation: QNST (QuinStreet, growth model). FAIRLY VALUED: $20.71 vs median fair value $17.10, 40% chance worth more, 80% range $5.45-$35.55.** Correlation 0 / 1: 35% / 41% (holds).
  - Owner FCF $74.56M (5.2% of revenue): TTM OCF $134.95M less capex and internal software $11.41M, less stock pay $39.21M, less a full-tax fix $9.77M (ESTIMATE: the NOL and credit shield, ~$40M of deferred tax assets, runs out inside 3 years).
  - Net debt $17.69M includes $81.2M of acquisition liabilities (HomeBuddy anniversary payments, AquaVida contingent) and $8M for GetTheReferral. EV / owner FCF 16.2x.
  - Scenarios: Bad 25% (2022-24 repeat, margin 1.5%), Weak 25%, Expected 35% (+17% then +8%, margin 5.5%, 15x), Strong 15%. Top driver: year-3 margin. Levers (beta 0.93 measured; no tax fix) 40-41%.
  - **New ethics hold ⚑:** NY Department of State do-not-call consent order (2026, $110,000) against QuinStreet d/b/a Modernize. See open decisions.
- **Board at the 2026-12-14 closes: 0 UNDERVALUED, 24 FAIRLY VALUED, 5 OVERVALUED** (SPG, KRT, SBC, MSFT, HST). Closest to UNDERVALUED: YELP 71%\*, GNTX 60%, NMIH 60%, KURA 57%.
- `terminal.py check`: PASS (22 + 38 tests).

## Next work, in order
1. **Daily:** next run after 16:15 New York on Tuesday 2026-12-15. Save `watchlist/prices/2026-12-15.csv`, run `list_recent_filings` for covered names since 2026-12-14 first, then `python3 terminal.py board`.
2. **Weekly risk-free rate, due since 2026-12-07.** 5.06% was user-set on 2026-12-02. Confirm with the user before overwriting. Not changed today.
3. **KURA after ASH (2026-12-14, stock -11.6%):** record the data from the release. Re-value only if it changes the frontline chance or the peak-sales evidence.
4. **Value candidates** with `valuation-3y`: next `CANDIDATE` in `master.csv` (ZION, JANX, WVE, ...).
5. **QNST follow-ups:** HomeBuddy revenue (organic growth, MISSING); the 10-K's full tax note (NOL expiry years); verify Hudson v. QuinStreet on the docket; re-value at FQ2 results (~2027-02-04, est.).
6. **SPG follow-ups:** the debt maturity ladder, Other Platform Investments, leasing commissions (MISSING); FY2026 capex at results (~2027-02-01, est.).
7. **NVDA follow-ups:** the Q3 10-Q leases note (MISSING); measure a beta; watch for any regulator finding.
8. **Rebuild ACGL and AX** from the latest 10-Q (first-pass models).
9. **HALO:** record the end of the UK trial on EP 347 (~2026-12-18, est.).
10. **TIPT:** at the USIG closing or FY2026 results (~2027-03-05, est.).
11. **Re-value at results:** SEIC and MSFT (~2027-01-27), GNTX (2027-01-29, est.), SPG (~2027-02-01, est.), JKHY (~2027-02-02, est.), STC (~2027-02-04, est.), QNST (~2027-02-04, est.), HST (~2027-02-17, est.), NVDA (~2027-02-25, est.), VEEV (~2027-03-03, est.), GAP (~2027-03-05, est.), KRT (~2027-03-11, est.), LULU (~2027-03-18, est.).
12. **KRT, not yet read:** the auditor-change 8-K (Item 4.01, 2026-03-17).
13. **Leads not yet judged:** DOX, ENOV (Form 4). UPBD and RM need the predatory-lending check first.

## Open decisions for the user
0. **QNST: do-not-call consent order** (new 2026-12-15): NY DOS 2025-C-052902, $110,000, alleged unsolicited telemarketing to do-not-call numbers, no admission, the order does not call it deceptive. Exclude, or clear as telemarketing compliance (and set a precedent for TCPA/do-not-call findings). FAIRLY VALUED, 40%.
1. **O: gambling exposure** (since 2026-12-13): gaming 3.1% of ABR. FAIRLY VALUED, 26%.
2. **NVDA: open government investigations** (since 2026-12-11). FAIRLY VALUED, 36%.
3. **KRT: CBP EAPA 7796 evasion finding** (since 2026-12-07). OVERVALUED, 18%.
4. **STC: TDI order 2025-9573** (since 2026-12-06). FAIRLY VALUED, 29%.
5. **SBC's patient-loan book** (since 2026-12-01). OVERVALUED.
6. **Risk-free rate:** keep 5.06% fixed, or refresh weekly from the 10-year.
7. **v3 judgment parameters** (input correlation 0.6; thresholds 75% / 25%).
8. **Scheduled prompt:** drop `claude/gifted-mayer-dma6a6` from the fetch list (ref gone; the combined fetch fails).
- *Note (not a hold), HST:* resort-fee settlements by Hyatt and Marriott (managers, not the owner); judged not excluding.
