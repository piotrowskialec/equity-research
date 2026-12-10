# VEEV sources (Veeva Systems Inc.), collected 2026-12-10

Market date 2026-12-09 (Wednesday; run on Thursday 2026-12-10 before the open). Every number carries its source. Estimates are labelled. Research only, not advice.

## What the company is
Cloud software, data and services for the life sciences industry: Commercial (Vault CRM, Crossix, Data Cloud, OpenData) and R&D and Quality (Vault clinical, regulatory, safety, quality). Fiscal year ends January 31. FY2026 geography (10-K via MetricDuck overview): North America $1.90B, Europe $939.63M, Asia Pacific $280.16M, other $72.18M.

## Price and recent move (rule 10)
| Date | Close | Source |
|---|---|---|
| 2026-12-07 | $280.90 | MetricDuck get_stock_price (IEX) |
| 2026-12-08 | $279.60 | same |
| 2026-12-09 | **$276.22** (Massive grouped bar, `watchlist/prices/2026-12-09.csv`, used in the model) | Massive |

1 month -7.97%, 1 year +16.96%, 52-week range $151.39-$322.95 (MetricDuck overview at the 2026-12-08 close). No move over 15% in the last 20 days.

## Inputs (filed figures, $M)
| Item | Value | Source |
|---|---|---|
| Revenue Q4 FY2026 / Q1 / Q2 / Q3 FY2027 | 835.951 / 882.948 / 927.963 / 953.436 | 10-K FY2026 [0001393052-26-000014](https://www.sec.gov/Archives/edgar/data/1393052/000139305226000014/veev-20260131.htm); 10-Qs [Q1](https://www.sec.gov/Archives/edgar/data/1393052/000139305226000026/veev-20260430.htm), [Q2](https://www.sec.gov/Archives/edgar/data/1393052/000139305226000036/veev-20260731.htm), [Q3 0001393052-26-000050](https://www.sec.gov/Archives/edgar/data/1393052/000139305226000050/veev-20261031.htm) |
| **revenue0_mn (TTM to 2026-10-31)** | **3,600.298** = sum of the four quarters | computed |
| Revenue FY2024 / FY2025 / FY2026 | 2,363.673 / 2,746.619 / 3,195.311 (+16.2%, +16.3%) | 10-Ks via MetricDuck get_financials |
| Q3 FY2027 revenue growth | +17.5% (953.4 vs 811.236) | Q3 release 8-K [0001393052-26-000046](https://www.sec.gov/Archives/edgar/data/1393052/000139305226000046/veev-20261203.htm) |
| Operating income TTM | 1,096.130 (245.876 + 273.112 + 275.018 + 302.124) | 10-K, 10-Qs |
| Net income TTM | 1,083.078 (244.204 + 260.936 + 273.429 + 304.509) | same |
| Other income, net TTM (mostly interest) | 294.920 = 278.139 - 206.478 + 223.259 | XBRL OtherNonoperatingIncomeExpense, 10-K FY2026 and 10-Qs |
| Tax rate TTM | 22.14% = 1 - 1,083.078 / (1,096.130 + 294.920) | computed |
| Cash and equivalents / short-term investments (2026-10-31) | 1,869.028 / 5,858.175 | Q3 release balance sheet |
| Debt | none (operating leases only: 16.036 current + 131.934 long-term, not added; they are operating, not finance, leases) | same |
| **net_debt_mn** | **-7,727.203** | computed |
| **shares_mn** | **163.717201** (balance sheet 2026-10-31) | 10-Q Q3 FY2027; diluted weighted Q3 167.65M. Option dilution is inside `share_change` |
| Stock pay TTM | 503.172 = 472.703 - 354.444 + 384.913 | MetricDuck get_metric_history stock_comp (10-K, 10-Qs) |
| Buybacks | FY2026 169.949; 9M FY2027 546.435; option-exercise proceeds 9M FY2027 403.526; share count -0.38% a year | Q3 release cash flow; MetricDuck overview |
| Dividends | none | cash flow statements |
| Goodwill | 439.877 → 492.991 (Ostro acquisition 2026, $100M gross; 9M acquisitions net of cash 81.833) | Q3 release balance sheet and cash flow; 10-K subsequent-event fact |

## Free cash flow, owner basis (rule 12)
| Step | $M | Source |
|---|---|---|
| GAAP operating cash flow TTM | 1,709.412 = 1,415.225 (FY2026) - 1,308.378 (9M FY2026) + 1,602.565 (9M FY2027) | 10-K FY2026; Q3 release cash flow (9M columns) |
| less excess tax benefit from stock plans (the company's own non-GAAP OCF step) | -24.44 **ESTIMATE** = 18.330 (9M FY2027) x 4/3 | Q3 release, reconciliation table. Q4 FY2026 alone is not filed in this pull |
| less purchases of long-term assets (capex) | -18.69 **ESTIMATE** = 14.015 (9M FY2027) x 4/3 | Q3 release cash flow (9M FY2026 was 22.102) |
| less stock pay | -503.172 | above |
| less after-tax interest on cash (cash counted in net_debt_mn) | -229.62 = 294.920 x (1 - 22.14%) | above |
| **fcf0** | **933.49 (25.93% of revenue)** | |

- Operating cash flow is seasonal (Q1 collects the annual billings: Q1 FY2027 OCF 1,127.116). TTM covers one full cycle, so no seasonal doubling.
- Pre-strip history, (OCF - stock pay) / revenue: FY2024 21.9%, FY2025 23.8%, FY2026 29.5%, TTM 33.5% (computed from the 10-K figures above; before capex and the interest strip, which take about 7 points off TTM).
- EV / fcf0 at $276.22: (276.22 x 163.717 - 7,727.2) / 933.49 = **40.2x**.
- Same-basis cross-check: MetricDuck TTM P/E 42.3x (includes interest income); 5-year P/E median 55.3x, p25 50.1x, p75 61.4x; EV/EBITDA now 33.4x vs 5-year median 47.0x (MetricDuck overview, full depth). Headline P/E includes interest on $7.7B, so it is not on our basis (rule 22); it is the nearest history.

## Guidance and management claims (not filed figures)
- FY2027 guide (2026-12-03 release): revenue $3,714-3,717M (+16.2-16.3% on FY2026), non-GAAP operating income about $1,662M (about 44.7% of revenue). Q4 guide $950-953M, +13.6-14.0% on Q4 FY2026 ($835.951M).
- Call (Machine-transcribed, 2026-12-03): R&D and quality subscription growth implied about 16% in Q4; mature "leader" products slowing while newer products are not yet at scale; IQVIA clinical partnership live with new studies in May 2027 (est., management); Vault CRM win-backs from Salesforce expected 2H 2027-1H 2028 (management claim); AI products (Vault AI, Falcon) "less of a financial contributor" this year. Long-term 2030 targets referred to but not restated in this pull: not used.
- Risks named in the call and filings: Salesforce competing in life-sciences CRM after the partnership ended; maturing R&D products; pharma budget and AI-driven seat pressure. Not quantified here: not enough evidence.

## Build sheet (judgment, written before the first run; inputs frozen after it)
Year-3 value = owner FCF margin x revenue x EV/owner-FCF multiple, plus kept cash (net cash 7,727 today), no dividends. Base revenue $3,600.3M, base margin 25.93%, starting multiple 40.2x. Cost of equity 10.06% = 5.06% + 1.0 x 5% (house defaults; beta not measured). No adjustments, no contingent costs.

| Scenario | Chance | Growth y1 / y3 | Year-3 revenue (approx.) | Margin y3 | Year-3 FCF | Multiple | Shares a year | Why |
|---|---|---|---|---|---|---|---|---|
| Bad | 20% | +9% / +6% | ~4,470 | 23.0% | ~1,030 | 20x | +0.5% | CRM share lost to Salesforce, R&D leaders mature faster than new products scale, AI cuts seats: growth falls to below half of the +16% run-rate. Margin back near FY2025 (23.8% pre-strip). 20x = a software de-rating to about half of today's 40x; buybacks stop and options dilute. |
| Weak | 30% | +12% / +9% | ~4,720 | 25.0% | ~1,180 | 26x | 0.0% | Growth slides from the Q4 guide (+14%) to high single digits; margin flat to slightly down; multiple well below today's. |
| Expected | 35% | +14% / +12% | ~5,170 | 27.5% | ~1,420 | 32x | -0.5% | Q4-guide growth next year, easing as leader products mature; margin up 1.6 points as operating leverage continues (non-GAAP operating margin guide 44.7%); multiple de-rates from 40x to 32x as growth slows to 12%. Buybacks offset dilution, a little net shrink. |
| Strong | 15% | +16% / +15% | ~5,480 | 29.0% | ~1,590 | 40x | -1.0% | Today's +16-17% growth holds (IQVIA, Crossix, CRM win-backs, Falcon); margin keeps rising; multiple holds at today's 40x, still below the 5-year P/E p25 (50x). |

Chances: Bad and Weak together 50% because Q4 is already guided to the slowest growth in the series (+14%) and management says the R&D mix shift "is still going to play out".

## Eligibility and ethics (2026-12-10)
Industry: life-sciences software and data; not in any excluded category. Not in `never_tickers`.

| Search (one regulator per search, rule 41) | Result |
|---|---|
| FTC (web, "Veeva Systems FTC enforcement action consent order") | None. Results were Veeva's own filings on private suits |
| SEC (web, "Veeva Systems SEC enforcement settlement") | None. Only the IQVIA litigation settlement (8-K [0001393052-25-000058](https://www.sec.gov/Archives/edgar/data/1393052/000139305225000058/veev-20250813.htm), 2025-08-13: all claims dismissed, no damages either way, about $31M to law firms) |
| State attorneys general (web, "Veeva Systems attorney general settlement") | None. Private settlements only: Sparta Systems (2023), Medidata (2024), IQVIA (2025) |
| Data protection authorities (web, "Veeva data protection authority fine GDPR OpenData"; Veeva is a data controller for OpenData and Link) | None found for Veeva. A CNIL fine (EUR 5M, 2026) was against IQVIA, not Veeva. Under the user precedent of 2026-11-26 (rule 42) a data-protection finding would not be deceptive practice anyway |
| 10-Q Q3 FY2027 legal proceedings | Not party to any proceeding expected to be material |

Classification: no regulator finding of deceptive practice in the last 3 years. Eligible. Limit: web searches, not a full pull of each regulator's enforcement database.

## Levers tested after the first run (rule 69; model unchanged)
First run 2026-12-10 (2026-12-09 close): **OVERVALUED, 23% chance worth more than $276.22, median fair value $222.98**, 80% range $156.12-$317.84. At correlation 0 it is 14%, at 1 it is 28% (FAIRLY VALUED): the verdict rests on the correlation judgment. Each lever alone, same seed (`engine.value.simulate` on a copy of the model):

| Lever | Chance | Verdict |
|---|---|---|
| Every year-3 multiple +6x (Expected 38x, Strong 46x) | 40.4% | FAIRLY VALUED |
| Every year-3 margin +1.5 points | 28.0% | FAIRLY VALUED |
| Upside weight (Bad 10%, Weak 30%, Expected 35%, Strong 25%) | 32.4% | FAIRLY VALUED |
| Beta 0.8 instead of 1.0 (cost of equity 9.06%) | 25.8% | FAIRLY VALUED |
| No interest strip (fcf0 1,163.11, counts interest twice) | 23.4% | OVERVALUED |

Read: the verdict sits 2 points under the 25% line and every single lever except the interest strip lifts it into FAIRLY VALUED. So the honest reading is "priced above the Expected case (fair value $262.35), on the edge of OVERVALUED". The price asks for roughly today's 40x multiple to hold 3 years out with growth slowing to 12%. Top driver: the year-3 multiple (+0.95). Weakest input: the multiple (judgment; owner-basis history exists only as P/E and EV/EBITDA, both including interest).

## Changes after the first run
| Date | Input | Old -> new | Why | Effect |
|---|---|---|---|---|
| | | | | |
