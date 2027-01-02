# Handoff: market date 2027-01-01 (holiday), start here next run

*Standalone. Written 2027-01-02 ~08:40 New York by the scheduled daily run on `claude/cool-brown-mganav` (merged `origin/main`: already up to date; `origin/claude/gifted-mayer-dma6a6` still missing on the remote, thirty-third run in a row; the combined fetch failed, refs fetched on their own). Replaces the 2026-12-31 handoff (in git history). Research only, not advice.*

## Today
- **Market holiday** (2027-01-01, New Year's Day): the grouped bar returned 0 records. No prices file. Connectors passed (`connectors.md`).
- **New filings since 2026-12-31 (covered names):** none beyond the MIAX 8-K 5.02 already noted. No re-value.
- **Board (still the 2026-12-31 closes): 0 UNDERVALUED, 31 FAIRLY VALUED, 15 OVERVALUED** (46 names, XZO added). No verdict moved. Top: YELP 74%\*, GNTX 60%, KURA 57%, NMIH 56%, AII 53%, ZION 52%.
- **XZO valued (first time): OVERVALUED\*, 22%.** $13.20 vs median $10.49, 80% range $7.55-$15.13 (growth model, cost of equity 12.56% incl. a 2.5% governance premium on the SBC precedent, beta 1.0 default).
  - fcf0 $75.69M: midpoint of the operating basis (80.19) and the cash basis (71.19) on TTM to 2026-09-30, the only period under the January 2025 affiliate contracts. EV/fcf0 **11.0x**; net cash and Treasuries $350.2M (30% of market value).
  - **95.4% of revenue comes from HCI-controlled carriers and reciprocals** (Note 8); HCI owns 83.6% and sets the fees. Revenue +3.0% in 9M 2026 while managed premium +13.7%: the fee per premium dollar is falling. Florida 91.6% of premium.
  - Correlation 0 / 1: 9% / 26%: **the verdict rests on the correlation judgment**. Four single levers reach FAIRLY VALUED (multiples +20% 35%, no governance premium 29%, Bad 15% 27%, margins +2 pts 26%); a 40% cash haircut gives 12%; all generous together 58%. Nothing reaches UNDERVALUED. fcf0 basis doesn't matter (22% either way).
  - Eligibility: SEC, FTC, state AG, Florida OIR, Florida DFS searches: nothing against Exzeo. TypTap's 2025 OIR claims-handling order (Exzeo is its MGA) falls under the user's 2026-11-26 precedent (not deceptive). No hold.
- `terminal.py check`: PASS (22 + 38 tests).

## Next work, in order
1. **Daily:** next closes 2027-01-04 (Monday), after 16:15 New York.
2. **Value candidates** with `valuation-3y`: next `CANDIDATE` in `master.csv` (CRUS, DFIN).
3. **YELP at 74%\*:** one point from UNDERVALUED on the price alone. Re-read its card's correlation-0/1 results and levers before writing any conclusion if it crosses 75% (rule 69).
4. **XZO follow-ups:** FY2026 results ~2027-02-25 (est.): fee rate per managed premium, non-affiliate revenue, 2027 affiliate contract terms; measured beta once 2 years of bars exist. HCI's card uses XZO's price for its stake: a large XZO move changes HCI's sum of parts.
5. **SSD, MLI, OSPN, EIKN, GRBK, DHR, DECK, PCTY, NFLX, DUOL, KLIC follow-ups:** as in the 2026-12-31, 2026-12-30, 2026-12-29, 2026-12-28 and 2026-12-25 handoffs (git history).
6. **Beta:** KLIC, DUOL, DECK and DHR use measured betas; GRBK keeps 1.0; XZO, SSD, MLI, OSPN, EIKN, NFLX, PCTY, YELP, ADSK, FICO, NVDA still use 1.0.
7. **Risk-free refresh** is weekly per `DAILY_ROUTINE.md` but held at 5.06% pending the user (open decision 7).
8. Items 2-16 of the 2026-12-18 handoff stand unchanged.

## Open decisions for the user (unchanged from 2026-12-31, one added)
1. **QNST: do-not-call consent order** (since 2026-12-15). FAIRLY VALUED, 42%.
2. **O: gambling exposure** (since 2026-12-13): gaming 3.1% of ABR. FAIRLY VALUED (32%).
3. **NVDA: open government investigations** (since 2026-12-11). FAIRLY VALUED\*.
4. **KRT: CBP EAPA 7796 evasion finding** (since 2026-12-07). OVERVALUED\*.
5. **STC: TDI order 2025-9573** (since 2026-12-06). FAIRLY VALUED\*.
6. **SBC's patient-loan book** (since 2026-12-01). OVERVALUED\*.
7. **Risk-free rate:** keep 5.06% fixed, or refresh weekly (due since 2026-12-07; not changed).
8. **v3 judgment parameters** (input correlation 0.6; thresholds 75% / 25%).
9. **Scheduled prompt:** drop `claude/gifted-mayer-dma6a6` from the fetch list (ref gone; the combined fetch fails).
10. **Beta method:** measured for KLIC, DUOL, DECK, DHR; default 1.0 elsewhere. Adopt for all names?
11. **PCTY's Texas unlicensed-money-transmission order** classified as not deceptive (for information).
12. **DHR: open DOJ investigation of acquired Masimo.** Agree with no hold, or set one?
13. **Rule 46 tool missing:** `tools/session_guard.py` is not in the repo; branch check done by hand.
14. **Homebuilders on normalized FCF** (GRBK at 0.59x book): keep the FCF basis, or allow a book-based cross-model?
15. **Biotech raise price per catalyst outcome** (EIKN).
16. **New: governance premium for controlled subsidiaries.** XZO carries SBC's 2.5% (control plus related-party pricing) without SBC's cash haircut. Confirm, or set a standing rule for listed subsidiaries of a parent that is also its main customer (HCI/XZO)?
