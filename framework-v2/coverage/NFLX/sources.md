# NFLX (Netflix, Inc.): sources and build sheet

*Written 2026-12-24 (market date 2026-12-23) by the scheduled daily run. Research only, not advice. Model type `growth` on **FY2026 owner FCF** (9 months filed + Q4 guidance; the first run used the trailing twelve months, see "Changes after the first run") (company FCF - stock pay), with the one-off WBD termination fee taken out, unlevered (after-tax net interest added back; interest the company will pay comes out once as an adjustment, the ADSK method). This file was written to disk before any engine run.*

Latest 10-K: FY2025, [0001065280-26-000034](https://www.sec.gov/Archives/edgar/data/1065280/000106528026000034/nflx-20251231.htm) (filed 2026-01-23). Latest 10-Q: Q3 2026, [0001065280-26-000291](https://www.sec.gov/Archives/edgar/data/1065280/000106528026000291/nflx-20260930.htm) (filed 2026-10-21). Q3 2026 letter: 8-K [0001065280-26-000290](https://www.sec.gov/Archives/edgar/data/1065280/000106528026000290/nflx-20261020.htm) (2026-10-20). Statement figures from MetricDuck `get_financials` / `get_metric_history` / `get_xbrl_facts` `raw_data` and the filings' text (`get_filing_section`).

## Filings since the 10-K (2026-12-17 lesson)
| Filed | Form | Accession | What | In the model? |
|---|---|---|---|---|
| 2026-02-27 | 8-K 1.02 | 0001193125-26-082247 | WBD merger agreement terminated (WBD took Paramount Skydance's superior proposal); **$2.8B termination fee paid to Netflix**; bridge, RCF and DDTL commitments terminated | Yes: fee removed from fcf0 |
| 2026-04-16 / 04-17 | 8-K 2.02 / 10-Q | 0001065280-26-000137 / -000138 | Q1 2026 | Yes (TTM) |
| 2026-04-16 | DEF 14A | 0001193125-26-159286 | Proxy | Not read; no financial input |
| 2026-04-23 | 8-K 8.01 | 0001065280-26-000139 | Other events (not read) | No |
| 2026-06-05 | 8-K 5.07 / 8.01 | 0001065280-26-000189 | Annual meeting votes | No |
| 2026-07-16 / 07-17 | 8-K 2.02 / 10-Q | -000211 / -000212 | Q2 2026 | Yes (TTM) |
| 2026-07-22 | 8-K 8.01 | 0001193125-26-312575 | Other events (not read; Q3 debt issuance of $992.6M is in the 10-Q balance sheet) | Balance sheet only |
| 2026-07-30 | 8-K 5.02 | 0001065280-26-000214 | Officer/director change (not read) | No |
| 2026-10-20 / 10-21 | 8-K 2.02 / 10-Q | -000290 / -000291 | Q3 2026 and Q4 guidance | Yes |
`list_filings` (1 year) checked 2026-12-24; `list_recent_filings` since 2026-12-22: nothing new.

## What the company is (Q3 2026 letter, company claims)
Global subscription streaming (series, films, live events), monetized by subscriptions and advertising; audience "approaching one billion people". Q3 2026: revenue **$12,874.2M (+12%; +11% F/X neutral)**, operating margin 34.6% (28.2% a year earlier; timing of expenses). Churn improved year over year and was better than forecast (company).
- **Guidance (claim):** FY2026 revenue **$51.1B (+13%)**, operating margin **31.5%** (29.5% in 2025); Q4 revenue $13.4B (+12%), Q4 margin 26.0% incl. ~120 bp of headcount-reduction cost. FY2026 FCF **~$12.0B** (cut from $12.5B for a Q4 real estate purchase); includes the $2.8B fee. Cash content spend / amortization ~1.1x.
- **Soft spots (company's own words):** 2026 ad revenue ~$2.7B vs ~$3B planned ("slightly slower than expected rollout of some ad product capabilities"); "We know there's some investor concern about our view hours growth." Ad tier to 15 more countries in 2027.
- **Buybacks:** 130.3M shares for $10.7B in 9M 2026; Q3 alone 63.9M shares for $4.8B (largest ever); $22.3B authorization left. Diluted weighted shares Q1 4,298.4M → Q3 4,195.1M (-2.4% in two quarters).

## Price history (rule 10)
MetricDuck daily closes 2025-06-23..2026-12-23 (split-adjusted; 10-for-1 split between 2025-11-14 and 2025-11-17): high **$133.92** (2025-06-30, adj.), low **$56.76** (2026-11-20): **-58%** in 17 months, while revenue grew ~12-16% a year and operating income ~20%+. Now **$64.75** (2026-12-23, Massive grouped bar). Last 20 trading days: $61.53 (2026-11-30) → $64.74, +5%: no move over 15% to explain.
| Window | Move (adj.) | Reported cause (filings) |
|---|---|---|
| 2025-10-21 → 10-22 | $124.15 → $111.66 (-10%) | Q3 2025 results (not read this run) |
| 2025-12 → 2026-02 | $109 → $76 | WBD bid period (merger agreement 2025-12 / amended 2026-01-19; bridge financing) |
| 2026-02-26 → 02-27 | $84.62 → $96.30 (+14%) | WBD terminated the deal; $2.8B fee to Netflix (8-K 2026-02-27) |
| 2026-04 → 2026-11 | $107.72 → $56.76 | Q1 / Q2 / Q3 releases each followed by a fall (2026-04-17 -10%, 2026-07-17 -8%, 2026-10-21 -5%); view-hours concern and ad-revenue shortfall named in the Q3 letter. Cause of the de-rating beyond that: not enough evidence |

## Inputs (filed figures, $M)
| Input | Value | Source |
|---|---|---|
| Price | **$64.75** (2026-12-23 close) | Massive grouped daily bar, `watchlist/prices/2026-12-23.csv` |
| Shares | **4,195.127M** diluted weighted, Q3 2026 (4,106.326M outstanding at 2026-09-30; buybacks continued). ESTIMATE: diluted weighted used for option dilution; conservative by up to ~2% | 10-Q Q3 2026 |
| Debt | **15,132.394** (short-term 2,474.796 + long-term 12,657.598); notes' principal and interest due in 12 months $3,194M | 10-Q balance sheet, MD&A liquidity |
| Cash, restricted cash, short-term investments | **8,226.455** | 10-Q MD&A liquidity table |
| **net_debt_mn** | **6,905.94** = 15,132.394 − 8,226.455 | computed |
| Operating leases | obligations $2,618.6M: operating, left out of net debt (as for other covered names) | MD&A |
| Content obligations | $25,222.8M ($3.9B current + $1.7B non-current liabilities, $19.6B off balance sheet). Not in net debt: paid through FCF (content spend is in operating cash flow) | 10-Q Note 9 |
| Dividends | none | cash flow statement |

### TTM owner FCF (Q4 2025 + Q1-Q3 2026, $M)
| Line | Value | Source / arithmetic |
|---|---|---|
| Revenue | **49,734.633** | 12,050.762 + 12,249.757 + 12,559.938 + 12,874.176 (`get_metric_history revenues`) |
| Company FCF (OCF − purchases of PP&E) | 11,375.063 | 9M 2026 9,502.756 (release) + Q4 2025 (FY2025 9,461.053 − 9M 2025 7,588.746 = 1,872.307) |
| WBD termination fee, after tax | −2,212.0 | $2,800M received Q1 2026 in operating cash flow (10-Q MD&A) × (1 − 21%). **ESTIMATE**: US statutory rate; when the tax on it is paid was not checked |
| Brazil non-income tax assessments for prior periods | +729.0 | "$729 million of non-routine payments made in connection with non-income tax assessments in Brazil for prior tax periods" (10-Q Q3 MD&A liquidity). Added back as one-off (judgment; tested as a lever) |
| Stock pay | −540.064 | 9M 2026 405.440 + Q4 2025 (368.449 − 233.825 = 134.624) |
| After-tax net interest added back | +379.09 | (interest expense 856.858 = 234.395 + 262.077 + 175.685 + 184.701, less ~85 one-off amortization of WBD financing costs in Q1 2026 (10-Q Q1), less interest income 292 = 9M 2026 222 + Q4 2025 **70 ESTIMATE** (Q3 2025 67, Q1-Q3 2026 70/82/70)) × 0.79. Net debt is subtracted separately |
| **fcf0 (unlevered owner FCF)** | **9,731.09** | margin **19.57%** |
EV today: 64.75 × 4,195.127 + 6,905.94 = **$278,540.4M**; EV / fcf0 **28.6x**.
Cross-checks: FY2025 company FCF 9,461.053 − stock pay 368.449 = 9,092.6 (20.1% of revenue, before the interest add-back). FY2026 guide FCF ~12.0B − fee 2.8B + real estate deal (size not disclosed) is consistent with ~9-10B recurring.

## Adjustment
Interest the company will pay comes out once (2026-12-20 lesson: the engine keeps unlevered FCF as cash): run-rate interest expense 184.701 × 4 = 738.8 − interest income 70 × 4 = 280 → 458.8 pre-tax, **362.46 after tax** (21%, ESTIMATE); × 2.48423 (3-year annuity at 10.06%, computed) = **−$900.42M**. Held at today's debt (ESTIMATE: maturities refinanced at similar rates).

## Build sheet (judgment; inputs fixed in `model.json` before the first run)
Year 1 = the 12 months to about 2027-12, year 3 to 2029-12. No dividend. Starting margin 19.57%, starting multiple 28.6x.
| Scenario | Chance | Revenue growth y1 / y3 | FCF margin y3 | EV/FCF y3 | Share change a year | Arithmetic and reason |
|---|---|---|---|---|---|---|
| Bad | 20% | +8% / +3% | 16% | 15x | -1% | The view-hours worry is real: engagement flat to down as short video and AI-made video take time; price rises meet churn; ads stay below plan. Revenue 49,735 → 53,713 → ~56,400 → ~58,100. Content spend keeps rising faster than revenue (cash content / amortization above 1.1x), margin falls to 16% (FY2024 company FCF less stock pay was 6,921.8 − 272.6 = 6,649 on 39,001 = 17.0%). 15x: a mature, ex-growth media company. Buybacks slow to offset grants plus ~1% |
| Weak | 25% | +10% / +7% | 19% | 19x | -1.5% | Revenue growth drifts from ~12% to high single digits; operating margin gains are spent on content and live sports; FCF margin about flat. Multiple below today's 28.6x |
| Expected | 40% | +12% / +10% | 22% | 23x | -2.5% | FY2026 +13% and Q4 guide +12%; ads (+15 countries in 2027) and pricing keep ~12% in year 1, ~10% by year 3. Operating margin up ~2 points a year (29.5% 2025 → 31.5% 2026 guide) lifts FCF margin from 19.6% toward 22% (FY2025 was ~21% unlevered). Buybacks at ~half the 2026 pace (9M 2026: -2.4% diluted shares in two quarters) |
| Strong | 15% | +14% / +12% | 25% | 27x | -3% | Ads scale to a large second engine, live events and licensing lift engagement, margin expands faster; multiple near today's |
- **Multiples (judgment):** EV / unlevered owner FCF after stock pay (the fcf0 basis, rule 22). All year-3 multiples sit at or below today's 28.6x.
- **Cost of equity:** beta 1.0 (default; not measured this run; tested as a lever after the first run), 10.06%.
- **Hand check (Expected, year 1):** revenue 49,734.6 × 1.12 = 55,702.8; margin 19.57% + (22% − 19.57%) / 3 = 20.38% → FCF ≈ 11,352.

## Eligibility and ethics (2026-12-24)
Not in `universe.never`: streaming entertainment; no gambling, lending, tobacco or weapons. Searches (web, one regulator each, rule 41):
| Search | Result |
|---|---|
| FTC: "FTC Netflix order OR complaint deceptive" | No FTC complaint or order against Netflix. Only a 2006 FTC amicus brief in a private suit (Chavez v. Netflix, [FTC](https://www.ftc.gov/legal-library/browse/amicus-briefs/chavez-v-netflix-inc)), outside 3 years and not a finding |
| SEC: "SEC enforcement action Netflix" | The 2021-2022 SEC insider-trading case charged **former employees**, not the company ([SEC lr-25438](https://www.sec.gov/litigation/litreleases/lr-25438)); the 2013 Reg FD Report of Investigation declined enforcement. No finding against Netflix |
| State AGs: "attorney general settlement Netflix subscription deceptive"; "Texas attorney general Paxton Netflix lawsuit 2026 status" | **Texas AG suit** (Collin County, filed 2026-05-11, Texas DTPA: data collection, kids' autoplay; [Texas AG](https://texasattorneygeneral.gov/news/releases/attorney-general-ken-paxton-sues-netflix-spying-texas-kids-and-consumers-illegally-collecting-users)) and **Florida AG suit** (2026, FDUTPA and Florida Digital Bill of Rights; [Top Class Actions, 2026-09-17](https://topclassactions.com/lawsuit-settlements/lawsuit-news/florida-sues-netflix-claims-company-misled-consumers-about-data-collection/), secondary). Both are **allegations**: no ruling or settlement found. Not a finding; re-open if either ends in a judgment or consent order that says Netflix misled consumers |
| Dutch DPA: "Dutch Data Protection Authority fine Netflix 4.75 million" | €4.75M GDPR fine (announced 2024-12-18; enforcement date 2024-11-26 per Enforcement Tracker) for not clearly informing customers about data use 2018-2020 and inadequate access-request answers ([Bloomberg](https://www.bloomberg.com/news/articles/2024-12-18/netflix-fined-by-dutch-watchdog-over-personal-data-violations), [noyb](https://noyb.eu/node/1509)). Inside 3 years. **Classified by the 2026-11-26 user precedent (rule 42):** a data-protection transparency finding is not deceptive practice unless the decision says the company misled people; the summaries describe inadequate information, not misleading statements. Decision text not read (Dutch) |
| Italy AGCM: "Italy AGCM antitrust authority Netflix fine unfair commercial practice" | None found in English results; Italian-language search not run |
CFPB not relevant (no lending). 10-Q legal proceedings: no matter listed as material. **Conclusion:** no regulator finding of deceptive practice in the last 3 years found; no `hold_reason`. Open: the Texas and Florida AG suits (watch for a judgment or consent order).

## Changes after the first run
| Change | Old → new | Why | Effect |
|---|---|---|---|
| fcf0 base: TTM → FY2026 (9M filed + Q4 guided) | revenue0 49,734.63 → **51,083.87**; fcf0 9,731.09 → **10,317.67** (margin 19.57% → 20.20%); EV/fcf0 28.6x → 27.0x | The 2026-12-21 rule (ADSK): when the fiscal year ends within ~3 months and 9 months are filed, take fcf0 from the year and show the TTM as a lever. NFLX's year ends 2026-12-31, a week after the price date. Missed on the first run, caught before the commit | Chance 34% → **37%**, median $55.80 → $57.46; at correlation 0, 25% (OVERVALUED, board \*) → 29% (verdict holds). The TTM result is the second lever row |

### FY2026 fcf0 (ESTIMATE: Q4 is company guidance, a claim)
| Line | Value | Source / arithmetic |
|---|---|---|
| Revenue | **51,083.871** | 9M 2026 37,683.871 + Q4 guide 13,400 (FY guide $51.1B) |
| Company FCF | 12,000 | FY2026 FCF guide "approximately $12.0B" (Q3 letter), lowered by a Q4 real estate purchase of undisclosed size (not added back: conservative) |
| WBD fee after tax | −2,212.0 | as above (ESTIMATE 21%) |
| Brazil prior-period non-income taxes | +729.0 | as above |
| Stock pay | −539.163 | 9M 405.440 + Q4 **133.723 ESTIMATE** (Q3 run rate) |
| After-tax net interest | +339.83 | (9M 622.463 + Q4 **184.701 ESTIMATE** − 85 one-off − interest income 9M 222 + Q4 **70 ESTIMATE**) × 0.79 |
| **fcf0** | **10,317.67** | margin **20.20%**; EV 278,540.4 / 10,317.67 = **27.0x** |
Year 1 of the scenarios is now calendar 2027 (build-sheet growth rates unchanged; the Expected year-1 +12% matches the Q4 2026 guide of +12%). Hand check (Expected, year 1): 51,083.87 × 1.12 = 57,213.9; margin 20.20% + (22% − 20.20%) / 3 = 20.80% → FCF ≈ 11,900.

## Levers tested after the first run (rule 69; model unchanged after the base change below)
Card (FY2026 base): **FAIRLY VALUED, 37%** at correlation 0.6; 29% at 0 and 41% at 1: the verdict holds at both. (The first run, on the TTM base, was 34%, with 25% at 0 = OVERVALUED.) Each lever alone, `python3 -m engine` on a scratch copy of `model.json` (interest adjustment left at 10.06% when beta moves):
| Lever | Median fair value | Chance worth more than $64.75 |
|---|---|---|
| Model as filed (FY2026 base) | $57.46 | 37% |
| TTM base (revenue0 49,734.63, fcf0 9,731.09: the first run) | $55.80 | 34% |
| Beta 0.8 | $59.06 | 41% |
| Beta 1.2 | $55.91 | 35% |
| Every year-3 multiple +20% | $68.08 | 55% |
| Every year-3 multiple -20% | $46.85 | 17% |
| Every year-3 margin +3 points | $65.95 | 52% |
| Bad 10%, Expected 50% | $62.43 | 45% |
| No Brazil add-back (fcf0 9,588.67) | $57.30 | 37% |
| Period-end shares 4,106.3M | $58.73 | 40% |
| Beta 0.8 + multiples +20% + Bad 10%/Expected 50% together | $76.12 | 67% |
Single levers move the chance between 17% and 55%; the three generous ones together reach 67%, still below 75%. Top drivers: year-3 multiple (+0.89) and year-3 margin (+0.86). **Weakest input: the year-3 multiple** (23x Expected vs 27.0x today): judgment, no filing can measure it. The price ($64.75) needs about the Expected case at today's ~27x multiple, or Expected with margins near 25%.
