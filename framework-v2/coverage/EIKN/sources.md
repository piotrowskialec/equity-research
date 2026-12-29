# EIKN sources (Eikon Therapeutics, Inc.), collected 2026-12-29 (market date 2026-12-28)

Research only, not advice. Filing: 10-Q Q3 2026, [0001193125-26-456835](https://www.sec.gov/Archives/edgar/data/1861123/000119312526456835/eikn-20260930.htm) (filed 2026-11-12), read through MetricDuck. Q3 release: 8-K [0001193125-26-456794](https://www.sec.gov/Archives/edgar/data/1861123/000119312526456794/eikn-ex99_1.htm) (issuer-published, SEC-filed exhibit). Legacy report for context only: `../reports/Eikon Therapeutics EIKN deep dive.md` (2026-10-15, before the ESMO data and the Q3 10-Q).

## Is the name allowed?
| Check | Result | Source |
|---|---|---|
| Category | Clinical-stage oncology developer (TLR7/8 agonist, PARP1-selective, WRN, AR programs). Not a banned category; biotech is allowed. | Q3 release |
| SEC | No enforcement action found. Search 2026-12-29 "Eikon Therapeutics SEC enforcement action": job posts, IPO coverage, EDGAR indexes only. | web |
| FDA | No warning letter found. Search 2026-12-29 "Eikon Therapeutics FDA warning letter": filings, IND news, 2025 layoffs coverage (Fierce Biotech) only. | web |
| FTC | Nothing found. Search 2026-12-29 "\"Eikon Therapeutics\" Federal Trade Commission". | web |
| California AG (home state) | Nothing found. Search 2026-12-29 "\"Eikon Therapeutics\" California attorney general settlement". | web |
| 10-Q legal note | "not presently a party to any legal proceedings that, in the opinion of management, would have a material adverse effect" | 10-Q `legal_proceedings` |
| Limit | Web searches only, one regulator each (rule 41); no direct query of the FDA warning-letter database. Re-check at the next refresh. | |
| Verdict | Eligible, no hold. | |

## Filed figures
| Item | Value | Source |
|---|---|---|
| Close | $5.55 on 2026-12-28 (MetricDuck/IEX $5.56) | Massive grouped daily bar 2026-12-28 (`watchlist/prices/2026-12-28.csv`) |
| Shares | 54,186,095 on 2026-11-02 (cover); 54,181,872 at 2026-09-30 | 10-Q XBRL `EntityCommonStockSharesOutstanding`; balance sheet |
| **shares_mn** | **54.19** | cover count |
| Options, warrants | 7,955,797 options outstanding at 2026-09-30 (strikes not read); 739,559 warrants at $43.59 (far out of the money) | 10-Q XBRL `CommonStockCapitalSharesReservedForFutureIssuance`, `ClassOfWarrantOrRightExercisePriceOfWarrantsOrRights1` |
| Cash, equivalents, marketable securities | $461.717M at 2026-09-30 ($335.975M at 2025-12-31) | Q3 release balance sheet data |
| Debt | None; finance lease liability $0 | 10-Q balance sheet; XBRL `FinanceLeaseLiability` |
| Operating lease | Liability $249.547M; payments due $530.605M undiscounted ($39.310M next 12 months, $370.302M after year 4); cash paid 9M 2026 $31.457M | 10-Q XBRL |
| Operating cash used | 9M 2026 $223.95M (Q1 $89.80M, Q2 $64.96M, Q3 $69.19M) | 10-Q cash flow (MetricDuck raw_data) |
| Operating expenses | Q3 2026 R&D $71.826M, G&A $18.726M; 9M R&D $217.333M, G&A $53.950M; interest income 9M $13.903M | Q3 release |
| Stock pay | Q1-Q3 2026 $2.777M + $4.219M + $3.747M | MetricDuck raw_data |
| Runway (company) | Cash "to fund operations into the first quarter of 2028" | Q3 release |
| Seven and Eight / SW licence (EIK1001) | Paid $46.0M to date; up to $219.6M development and regulatory milestones for a non-conjugate (EIK1001); SW up to $29.4M regulatory and $350.0M commercial milestones. No royalty rate found in the passages read. | 10-Q `mda_liquidity` |
| Impact licence (EIK1003, EIK1004) | Up to $181.0M development/regulatory and $775.0M commercial milestones; tiered royalties high single-digit to low-teen % of net sales; $13.5M paid | 10-Q `mda_liquidity` |
| All licences | Up to $630.0M development/regulatory and $1.1B sales milestones | 10-Q `footnote_commitments` |
| MSD supply agreements | Pembrolizumab supplied for TeLuRide-006 (2024-08-01), EIK1005 trial (2025-12-03), TeLuRide-008 (2025-12-05) | 10-Q `mda_full` |
| TeLuRide-005 (ESMO 2026-10-26) | n=65: ORR 63.1%, DCR 89.2%, median follow-up 17.2 months; squamous ORR 72.4%, mDOR 12.9 mo; non-squamous ORR 55.6%, mDOR 11.2 mo. Single arm (company data). | Q3 release |
| Stock on the ESMO NSCLC day | $7.24 (2026-10-23) → $5.535 (2026-10-26), -24% | MetricDuck `get_stock_price` |
| EIK1003 (ESMO 2026-10-23) | Monotherapy ORR 14.3% (n=49), 31.3% PARPi-naive; + abiraterone ORR 20.8% (n=24); + paclitaxel ORR 26.4% (n=53) | Q3 release |
| EIK1004 | ORR 12.1%, DCR 62.1% (n=58) | Q3 release |
| EIK1005 | 6 of 8 stable disease (monotherapy); first combination patient a partial response | Q3 release |
| EIK1006 | IND submitted 2026-10-14 | Q3 release |
| Next catalysts (company guidance) | TeLuRide-006 interim for advancement to Phase 3: 1H 2027. TeLuRide-008 interim for dose selection: 2H 2027. EIK1003 Cohort 1D and Phase 2 dose optimization, EIK1004 docetaxel arm, EIK1005 monotherapy, EIK1006 first data: 2H 2027 | Q3 release |

## Build sheet (judgment, set before the first run on 2026-12-29)
Model: `biotech`. Each drug at year 3 = peak sales × 3 × (1 − royalty) × chance of approval, discounted at 12% to approval, minus cost after year 3; plus year-3 cash; then discounted at the cost of equity (risk-free 5.06% + 1.0 × 5.0% = 10.06%). Market value today 54.19M × $5.55 = $301M, about $86M below the estimated year-end cash.

| Input | Value | How |
|---|---|---|
| cash_mn | 387 | 461.7 − Q4 2026 burn ~75 (9M operating cash used 223.95 / 3 = 74.7 a quarter; estimate) |
| burn_per_year_mn | 340 | Today's run-rate 223.95 × 4/3 = 298.6 a year. The runway guide (461.7 into Q1 2028, about 5.5 quarters) implies about $84M a quarter, $336M a year, with two registrational Phase 2/3 trials enrolling. Rounded to 340 (estimate). Includes about $39M a year of lease payments. |
| planned_raise_mn, raise_price | 650 at $4.72 | 3-year need 387 − 3 × 340 = −633; a raise of 650 leaves about $17M at year 3. Price 15% below today's close (the discount used for KURA; estimate). 137.7M new shares, about 2.5× today's count. |
| share_change | 3%/yr | 7.96M options (14.7% of shares) and stock pay of about $14M a year (estimate) |
| EIK1001 melanoma | $1,200M peak, phase2, 4 years, 10% burden, $150M cost after year 3 | Add-on to pembrolizumab in 1L melanoma; peak from the legacy report (estimate). Burden 10% = licence milestones (up to $219.6M + $29.4M + $350M commercial) spread over sales (estimate; no royalty disclosed). Class record poor (bempegaldesleukin failed in PIVOT IO 001; legacy report, secondary source). |
| EIK1001 NSCLC | $2,500M peak, phase2, 5 years, 10% burden, $300M cost after year 3 | Largest market, single-arm data only; the stock fell 24% on the full data, so the market reads the increment over pembrolizumab + chemo as modest (estimate). |
| EIK1003 | $1,000M peak, phase1, 6 years, 15% burden, $200M cost | Impact royalties high single to low-teen (midpoint ~11%) plus milestones; AstraZeneca's saruparib is ahead in Phase 3 (legacy report) (estimate). |
| EIK1004 | $600M peak, phase1, 7 years, 15% burden, $100M cost | Brain-penetrant niche, same licence (estimate). |
| EIK1005 | $800M peak, phase1, 7 years, 0% burden, $100M cost | Internal; about 10 WRN inhibitors in the clinic (legacy report) (estimate). |
| Catalyst | TeLuRide-006 interim, default Phase 2 pass 28.9%, 2027-06-30 | Company guides 1H 2027; date is the window's end (estimate). |
| Market | Bad 0.6× (25%), Normal 1.0× (50%), Good 1.3× (25%) | Repo default spread (judgment) |

Not modelled: EIK1006 (IND only), the imaging platform, a takeover or partnership, overhead and lease costs after year 3 (about $36M a year of rent continues to 2035+; this flatters the value), and the link between the two EIK1001 trials (the engine treats them as independent: a melanoma failure does not lower the NSCLC value, which flatters the fail branches). Burn does not fall in the fail branches (a restructuring would save cash), which understates them.

## Changes after the first run
None.

## Levers after the first run (rule 69; the model is not changed)
Each line changes one input in a copy of the model (same seed, 2026-12-28 close $5.55). Tested 2026-12-29.

| Lever | Median fair value | Chance worth more than the price | Verdict |
|---|---|---|---|
| Model as frozen | $1.79 | 21% | OVERVALUED |
| Raise at today's price ($5.55) | $2.00 | 21% | OVERVALUED |
| Raise at the success/Normal value ($9.32) | $2.74 | 29% | FAIRLY VALUED |
| Burn $300M a year (raise $530M) | $2.06 | 21% | OVERVALUED |
| Costs after year 3 halved | $3.13 | 21% | OVERVALUED |
| NSCLC peak $4,000M | $3.65 | 21% | OVERVALUED |
| First four together (raise at $5.55, burn 300, costs halved, NSCLC $4,000M) | $6.35 | 82% | UNDERVALUED |

Reading:
- The biotech model has six discrete outcomes. The three fail branches (72% together) are worth $1.10-2.31 today; the success branches $4.22-9.07. Only success / Normal and success / Good market are above the price, which is the 21%.
- The fail branches are low because the company needs about $650M before year 3: at $4.72 that is 137.7M new shares, so today's holders end with about 30% of the company. The raise is the weakest input: its size depends on the burn guide, its price on the 2027 data. The engine uses one raise price in every branch, so success is understated and fail overstated.
- One lever at a time keeps the verdict OVERVALUED except a raise priced after a success (FAIRLY VALUED, 29%). All four generous levers together give UNDERVALUED (82%): the verdict rests on the burn, the raise and the NSCLC peak together, not on any one of them.
- Conclusion: the stock trades below today's cash ($8.52 a share at 2026-09-30, $7.14 at the estimated year-end), but not below the value of that cash after the burn and the dilution needed to reach the 2027-2029 readouts. Not enough evidence that it is undervalued. Re-value after the TeLuRide-006 interim (1H 2027) or any financing.
