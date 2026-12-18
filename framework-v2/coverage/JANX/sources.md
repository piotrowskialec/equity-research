# JANX sources (Janux Therapeutics, Inc.), collected 2026-12-18 (market date 2026-12-17)

Research only, not advice. Filing: 10-Q Q3 2026, [0001193125-26-449918](https://www.sec.gov/Archives/edgar/data/1817713/000119312526449918/janx-20260930.htm) (filed 2026-11-05), read through MetricDuck. Q3 release: 8-K [0001193125-26-449790](https://www.sec.gov/Archives/edgar/data/1817713/000119312526449790/janx-20261105.htm).

## Is the name allowed?
| Check | Result | Source |
|---|---|---|
| Category | Clinical-stage oncology and autoimmune immunotherapy developer (T cell engagers). Not a banned category; biotech is allowed. | 10-Q `mda_overview` |
| Regulator finding of deceptive practice, last 3 years | **None found.** Search (2026-12-18): "Janux Therapeutics SEC enforcement OR FDA warning letter OR FTC OR attorney general settlement": only routine SEC filings (Form 144, DEF 14A, 13D/A). 10-Q legal proceedings: "not currently a party to any material legal proceedings". | web; 10-Q `legal_proceedings` |
| Limit | One combined web search (rule 41 asks for one regulator per search); no dedicated FDA warning-letter or OPDP database search. Re-check at the next refresh. | |
| Other 8-Ks in 2026 | 2026-06-23 (8.01): CMO William Go departed, termination without cause; "does not affect ... previously disclosed clinical timelines" ([0001193125-26-279428](https://www.sec.gov/Archives/edgar/data/1817713/000119312526279428/0001193125-26-279428-index.htm)). 2026-04-28 (5.02), 2026-06-12 (5.07) not read. No 8-K after 2026-11-05 in MetricDuck's list. | MetricDuck `list_filings` |

## Filed figures
| Item | Value | Source |
|---|---|---|
| Close | $10.48 on 2026-12-17 | Massive grouped daily bar 2026-12-17 (`watchlist/prices/2026-12-17.csv`) |
| Shares (basic, incl. pre-funded warrants) | 63,089,950 weighted Q3 2026; 61,174,412 common outstanding at 2026-09-30 (pre-funded warrants at $0.001 are counted in basic shares) | 10-Q, MetricDuck raw_data; `footnote_eps` |
| **shares_mn** | **63.09** | weighted Q3 count, the basis that includes pre-funded warrants |
| Options, RSUs, ESPP | 9,894,232 options, 1,136,514 unvested RSUs, 36,242 ESPP (anti-dilutive); strikes not read | 10-Q `footnote_eps` |
| Cash, equivalents, short-term investments | $945.7M at 2026-09-30 ($946.5M incl. $0.8M restricted) | Q3 release; 10-Q `mda_liquidity` |
| Debt | None on the balance sheet | 10-Q balance sheet (MetricDuck) |
| R&D, G&A | 9M 2026: R&D $88.372M (26.813 + 30.994 + 30.565), G&A $32.078M (11.133 + 10.963 + 9.982) | MetricDuck raw_data |
| Stock pay | 9M 2026: $26.866M (9.269 + 9.062 + 8.535) | MetricDuck raw_data |
| Interest (other income) | Q3 2026 $9.7M | 10-Q `mda_full` |
| Operating cash used | 9M 2026 $25.0M, helped by $50M from BMS ($15M upfront + $35M milestone, March 2026) | 10-Q `mda_liquidity`, `mda_overview` |
| Runway (company) | "at least the next 12 months" (boilerplate) | 10-Q |
| ATM | $150.0M available, unused | 10-Q `mda_liquidity` |
| BMS deal (Jan 2026) | Undisclosed solid-tumor target; Janux pays preclinical work to IND; $750.0M further contingent milestones; royalties high-single to low-double digit | 10-Q `mda_overview` |
| Merck deal (2020) | Up to $500.5M per target, two targets, plus royalties; no revenue in 9M 2026 | 10-Q `mda_overview` |
| Pipeline | JANX007 (PSMA-TRACTr, mCRPC) Phase 1b, taxane-naive monotherapy and darolutamide combination; JANX014 (double-masked PSMA-TRACTr) Phase 1 since April 2026; JANX013 (PSMA-TRACIr, CD28) Phase 1 with JANX007 since September 2026; JANX011 (CD19-ARM, autoimmune) Phase 1 in healthy volunteers since February 2026; JANX008 (EGFR) discontinued ([barchart](https://www.barchart.com/story/news/1543052/janux-therapeutics-announces-discontinuation-of-janx008-clinical-development)) | 10-Q, Q3 release |
| Next catalyst | "Additional clinical data from the Phase 1b study of JANX007 are expected to be presented at a medical congress in the first half of 2027" | Q3 release (company guidance) |
| JANX007 last data | Dec 2025 interim (109 patients, cutoff 2025-10-15): 73% PSA50 in 85 evaluable at >=2 mg (company); the stock fell about 50% on it ([Business Wire 2025-12-01](https://www.businesswire.com/news/home/20251201540800/en), [stocktwits](https://stocktwits.com/news-articles/markets/equity/janux-therapeutics-stock-sinks-50-after-prostate-cancer-trial-triggers-target-cuts-across-wall-street/cLIaocXREKa)). Secondary sources, not read in full | web |
| JANX011 data (2026-11-09) | 25 healthy volunteers, single doses 30 ug to 3 mg SC; at 3 mg 3/5 >90% peripheral B-cell depletion, CRS Grade 1 only (company claim) ([BioPharm International](https://www.biopharminternational.com/view/janux-s-janx011-t-cell-engager-shows-deep-b-cell-depletion-in-phase-1-healthy-volunteer-study)). Stock fell about 25% that day ([Trefis](https://www.trefis.com/data/companies/janx)). | web |

## Build sheet (judgment, set before the first run on 2026-12-18)
Model: `biotech`. Each drug at year 3 = peak sales × 3 × (1 − royalty) × chance of approval, discounted at 12% to approval, minus cost after year 3; plus year-3 cash; then discounted at the cost of equity (risk-free 5.06% + 1.0 × 5.0%). Market value today 63.09M × $10.48 = $661M, about $262M below cash.

| Input | Value | How |
|---|---|---|
| cash_mn | 923 | 945.7 − Q4 2026 burn ~23 (cash opex ~$31M a quarter (9M (88.372 + 32.078 − 26.866)/3 = 31.2) less ~$9.7M interest; estimate) |
| burn_per_year_mn | 130 | 9M cash opex 93.6 × 4/3 = 124.8 a year today; the company expects R&D to "increase substantially" (three PSMA programs + JANX011 moving to patients): assume ~$155M a year on average, less ~$25M average interest as cash falls (estimate). No BMS reimbursements or milestones counted |
| planned_raise_mn | 0 | Year-3 cash ≈ 923 − 390 = 533; no raise needed |
| share_change | 3%/yr | Common shares 60.38M → 61.17M in 9M 2026 (+1.3%, ~1.7% a year) plus RSU growth and option overhang (9.9M); rounded up (estimate) |
| Adjustment | +$40M | BMS $750M contingent (preclinical target) and Merck (two targets, no 2026 revenue): flat estimate, about 3% of the face value |
| JANX007 | $1,500M peak, phase1, 5 years, $250M cost after year 3 | Still Phase 1b; mCRPC PSMA market is large but competitive (radioligands, other PSMA T cell engagers). Peak for a later-line T cell engager is an estimate. Industry Phase 1 chance 7.9% (no override); oncology runs lower, the 73% PSA50 argues higher, the market reaction to durability argues lower |
| JANX011 | $1,000M peak, phase1, 6 years, $150M cost | Crowded CD19 autoimmune field (many T cell engagers and CAR-Ts); healthy-volunteer data only (estimate) |
| JANX014 + JANX013 | $500M peak, phase1, 7 years, $100M cost | Back-ups/combination in the same prostate market; overlap with JANX007 (estimate) |
| Catalyst | JANX007 1H 2027 data, default Phase 1 pass chance 52% | Industry default; 2027-06-01 is an estimate (ASCO window) |
| Market | Bad 0.6× (25%), Normal 1.0× (50%), Good 1.3× (25%) | Repo default spread (judgment) |

Not modelled: preclinical TRACTr/TRACIr/ARM programs, a takeover, the value of the platform beyond these drugs, cash spent on new programs beyond the burn assumed (the market's worry since the JANX011 day).

## Changes after the first run
None.

## Levers after the first run (rule 69; the model is not changed)
Each line changes one input in a copy of the model (same seed, 2026-12-17 close $10.48). Tested 2026-12-18.

| Lever | Median fair value | Chance worth more than the price | Verdict |
|---|---|---|---|
| Model as frozen | $8.30 | 0% | OVERVALUED |
| JANX007 at Phase 2 chance (15.1%) | $6.36 | 29% | FAIRLY VALUED |
| Burn $100M a year | $9.28 | 39% | FAIRLY VALUED |
| Costs after year 3 halved | $9.93 | 39% | FAIRLY VALUED |
| JANX007 peak $3,000M | $11.84 | 52% | FAIRLY VALUED |
| All four together | $8.70 | 29% | FAIRLY VALUED |

Reading:
- The biotech model has six discrete outcomes. The best one (success / Good market) is worth exactly $10.48, the same as the price, so the card's 0% sits on a knife edge: one cent lower and the chance would be about 13%. Either way it is 25% or less, so the verdict is still OVERVALUED.
- Every fail branch is worth about $6.35-6.40. That is year-3 cash ($7.6-7.7 a share) discounted at 10.06%, because the drugs that are left are worth about what they still cost.
- Every single lever moves the verdict to FAIRLY VALUED. No lever, and no combination tested, reaches UNDERVALUED.
- Conclusion: the stock trades below today's cash ($14.6 a share), but not below cash after 3 years of burn plus a fair return. Not enough evidence that it is undervalued. Today's verdict rests on the default Phase 1 chance and on the burn estimate, which are the inputs to check first.
