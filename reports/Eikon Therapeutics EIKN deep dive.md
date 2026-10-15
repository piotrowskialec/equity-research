# Eikon Therapeutics (EIKN): a coin-flip priced at fair value

**Report date:** October 15, 2026 · **Price:** $7.01 (Nasdaq close, Oct 14, 2026, LSEG) · **Model:** `models/eikn_model.py`

## Verdict

**EIKN is not a mispriced bargain.** It is a pre-revenue oncology biotech whose market value (~$380M) sits roughly **$50–70M below its estimated cash**. That negative enterprise value (EV) is real, but it is not a margin of safety: the company burns about $80–90M a quarter and guides runway only "into the second half of 2027." On my risk-adjusted NPV (rNPV) the central fair value is **~$7.20 per fully-diluted share**, about today's price. The defensible range is **~$1.60 to ~$14.90** depending on spending, success odds and deal multiples.

The scenario math has a positive **arithmetic** expectation (about +42% at my probabilities) but a **geometric** expectation near zero (+3%). I estimate a **~55–60% chance of losing money** over 12–18 months. That pattern is a lottery-style payoff: a few big wins average out a majority of losing outcomes.

**For an investor who describes themselves as ethical and "not a gambler": do not own EIKN as an investment.** If you want exposure as a deliberate speculation:
- Cap it at **≤0.5–1% of the portfolio**, sized so a total loss is tolerable.
- Prefer waiting until after the **ESMO 2026 data (Oct 23 and Oct 26)**.

Paying up after good data costs less than guessing wrong before a binary readout on an 81%-volatility stock. Veeva, from the companion report *Best biology stock buy 2026*, remains the compounding pick.

*Research and analysis, not personalized financial advice.*

**Evidence labels:**
- **[L]** your LSEG Stock Reports Plus screenshots (Oct 15, 2026)
- **[S]** web-search extracts of SEC filings, press releases or news (the full documents could not be opened from this environment)
- **[E]** my calculation or assumption

---

## 1. Business architecture

| Item | Detail |
|---|---|
| What it is | Clinical-stage oncology biopharma. CEO Roger Perlmutter, ex-head of Merck Research Labs (the period that included Keytruda's development). Kenneth C. Frazier (identified as the former Merck CEO from background knowledge) is a director [L][E] |
| Origin | Founded on super-resolution single-molecule-tracking imaging for drug discovery. In practice, value today rests mostly on **in-licensed** clinical assets [S] |
| Revenue | None. No collaboration revenue [L][S] |
| IPO | Feb 4, 2026: 21.18M shares at **$18.00** (top of range), $381.2M gross / ~$349M net. Closed near $15 on day one [S] |
| Private capital | >$1.1B raised: Series A $148M, B $517.8M (reported ~$3B valuation), C $106M, D $350.7M (Feb 2025) [S]. **Today's value is ~87% below the Series B mark** [E] |

### Pipeline

| Program | Mechanism / origin | Stage | Evidence to date |
|---|---|---|---|
| **EIK1001** + pembrolizumab, 1L metastatic NSCLC (TeLuRide-005, NCT06246110) | Systemic TLR7/8 dual agonist, licensed from Seven and Eight Biopharmaceuticals (2023); terms not found | Phase 2, single arm | ASCO 2026: ORR **63.1%** (n=65), DCR 90.8%; non-squamous ORR 55.6%, mDOR >11 mo; low-grade CRS only [S] |
| **EIK1001** + pembrolizumab, 1L melanoma (TeLuRide-006, NCT06697301) | same | Phase 2/3, randomized, double-blind | Aug 2026: IDMC chose 0.60 mg/m² dose and said continue unmodified. **No efficacy disclosed.** PFS readout date not found [S] |
| **EIK1003** | PARP1-selective (Impact Therapeutics IMP1734) | Phase 1/2 | ASCO 2026: monotherapy ORR 14.3% (n=49; 26.7% PARPi-naïve), + paclitaxel 24.5% (n=53) [S, third-party summary] |
| **EIK1004** | Brain-penetrant PARP1-selective (Impact IMP1707) | Phase 1 (NCT06907043) | First data at ESMO, Oct 23 [S] |
| **EIK1005** | WRN helicase inhibitor (MSI-high); first internal program | Phase 1/2 | First safety data at ESMO, Oct 23 [S] |
| **EIK1006 / ARv7** | Next-gen AR antagonist | Early (stage not found) | None |

Impact Therapeutics licence (EIK1003/1004), ex-China: up to $181M development/regulatory and $775M commercial milestones; royalties high-single-digit to low-teens [S]. A $5.0M milestone was paid in Q1 2026 [S].

## 2. Moat durability: weak until proven

- **No validated moat yet.** The two most advanced assets are in-licensed and carry milestone and royalty burdens. The imaging platform's first internal clinical product (EIK1005) has only just entered the clinic.
- **EIK1001's class has a poor record.** IO add-ons to PD-1 in first-line melanoma have repeatedly failed in randomized trials. Bempegaldesleukin + nivolumab (PIVOT IO 001): PFS 4.17 vs 4.99 mo, HR 1.09; ORR 27.7% vs 36.0% [S]. Wedbush's bear case explicitly cites TLR7/8's history of limited efficacy and a narrow therapeutic window [S].
- **The 63% NSCLC ORR is single-arm and cross-trial.** Pembrolizumab + chemo historically shows ORRs in roughly the high-40s % (non-squamous) to high-50s % (squamous) in its pivotal trials. That is background knowledge, not verified in this research, so the EIK1001 increment is modest and unproven until randomized [E].
- **Crowded follow-on programs:**
  - **PARP1-selective:** AstraZeneca's saruparib is already in multiple Phase 3s (EvoPAR-Prostate01/02, EvoPAR-Breast01) [S].
  - **WRN:** about 10 WRN inhibitors are in the clinic, including Roche/Vividion's (ORR 10.6%, 7/66, Nature Medicine) and Novartis's HRO761 [S].
  - EIK1003/1004/1005 are therefore likely fast-followers, not first movers.

## 3. Financial health

| Metric | Value | Label |
|---|---|---|
| Cash, equivalents & marketable securities, Jun 30, 2026 | **$531.2M** (Mar 31: $596.0M) | [S] 10-Q |
| Debt | None found; LSEG debt-to-capital 0.0% | [L][S] |
| Q1 / Q2 2026 net loss | $83.0M / $88.4M | [S] |
| Q2 R&D / G&A | $75.5M / $17.9M | [S] |
| H1 2026 operating cash used | $154.8M (~$77M/qtr) | [S] |
| Basic shares (Aug 3, 2026) | **54.17M** | [S] 10-Q cover |
| Options / warrants | 7.92M / 0.74M (warrants third-party) → ~62.8M fully diluted before RSUs | [S][E] |
| Runway guidance | "Into the second half of 2027" | [S] |
| Consensus EPS (6 analysts) | Q3-26 −$1.70, FY26 −$7.08, FY27 −$7.08 | [L] |

**Market cap check:** LSEG shows $405M, which implies ~57.8M shares. The 10-Q basic count gives **$380M** at $7.01. I use the 10-Q figure [E].

**Cash and EV estimate** (my estimate, Q3 not yet reported):

| Q3 burn assumption | Cash Sep 30 | Cash/share | ≈ Cash mid-Oct | ≈ EV at $7.01 | Quarters of cash |
|---|---|---|---|---|---|
| $70M | $461M | $8.51 | $450M | **−$70M** | 6.6 |
| $80M | $451M | $8.33 | $438M | **−$58M** | 5.6 |
| $90M | $441M | $8.15 | $426M | **−$47M** | 4.9 |

**Why negative EV is not a floor:**
- **The cash is being spent.** Holders would only receive it in a wind-down, which management has no incentive to choose.
- **Consensus implies more losses.** FY27 consensus EPS of −$7.08 × 54M shares implies a ~$380M loss in 2027, roughly the entire market cap.
- **A raise is likely within ~12 months, and it would be dilutive.** A $200M raise at $7 adds ~28.6M shares (**+53%**) [E].
- **The lock-up already expired** (Aug 4, 2026) [S], so that overhang is gone, but VC holders (top 5 ≈ 41% [L]) can now sell.

**What LSEG's scores do and don't say:** "Fundamental 10/10" comes from zero debt and the earnings-quality sub-scores; profitability is unrated. It says nothing about the business's quality. The scores that matter here are **Risk 1/10** and **Price Momentum 2/10** [L].

## 4. Valuation reverse-engineering (rNPV)

**Method** [E]:
- Value at approval = **3× peak sales × (1 − royalty burden)**.
- Discounted at **12%** from the expected approval year, then multiplied by the **probability of success (PoS)**.
- Then subtract the expected present value (PV) of future operating spend and add cash (~$438M).

PoS anchors:
- Oncology Phase 1→approval is ~5% (BIO 2006–2015: 5.1%; all-indication 2011–2020: 7.9%) [S].
- Oncology Phase 2→Phase 3 transition is 24.6% [S].

All peak-sales figures are **my assumptions**. No sourced comparables were found.

| Program | Peak sales (assumed) | Years to approval | PoS | Royalty burden | rNPV |
|---|---|---|---|---|---|
| EIK1001 1L NSCLC | $2.5B | 4.5 | 10% | 12% | $396M |
| EIK1001 1L melanoma | $1.2B | 3.5 | 15% | 12% | $320M |
| EIK1003 PARP1 | $1.0B | 5.5 | 6% | 12% | $85M |
| EIK1004 brain-pen PARP1 | $0.8B | 6.5 | 4% | 12% | $40M |
| EIK1005 WRN | $1.0B | 6.5 | 4% | 0% | $57M |
| EIK1006 / ARv7 | $0.8B | 7.5 | 3% | 0% | $31M |
| **Gross pipeline** | | | | | **$930M** |

**About 77% of the pipeline value is one molecule, EIK1001** ($716M of $930M), and its two indications are highly correlated. That is a single-asset company in risk terms.

**Equity value per fully-diluted share (62.8M)** = pipeline rNPV + cash − PV of expected spending. Spending is modelled over 5 years with programs dropping off as they fail.

| Opex assumption ↓ / Value-at-approval multiple → | 2.5× | 3.0× | 4.0× |
|---|---|---|---|
| Lean: $300M/yr, 75%/yr continuation | $7.49 | $9.95 | $14.88 |
| **Base: $340M/yr, 80%** | $4.73 | **$7.20** | $12.13 |
| Heavy: $380M/yr, 85% | $1.57 | $4.03 | $8.96 |

**Reverse-engineered:** at $7.01 the market prices EIK1001 roughly in line with industry base rates (~10–15% PoS). To justify the analysts' **$23.50 mean target** [L] you need roughly **PoS ≈ 30%+ and $3B+ peak sales** for EIK1001, i.e. a belief that this TLR7/8 agonist will succeed where the class has not [E]. The **$4 low target** (Wedbush) corresponds to the heavy-spend / low-multiple corner [E].

## 5. Scenarios (12–18 months; probabilities are my judgment)

| Scenario | Probability | Price | Return | What has to happen |
|---|---|---|---|---|
| **Bull** | 20% | ~$28 | +300% | ESMO/melanoma data clearly beat pembrolizumab benchmarks; partnership or non-dilutive financing; sell-side targets ($26–32) [S] become credible |
| **Base** | 45% | ~$7 | 0% | Incremental data, no clean read-through; ~$200M+ raise at $6–8 dilutes ~30–50% |
| **Bear** | 35% | ~$3.5 | −50% | Melanoma or NSCLC randomized signal disappoints; market prices remaining cash net of wind-down/burn |

| Statistic [E] | Value |
|---|---|
| Probability-weighted price | **$9.97 (+42%)** |
| Geometric (log) expected return | **+3%** |
| Probability of loss | **~55–60%** |
| Sensitivity: P(bull) 10% / 15% / 25% | +10% / +26% / +59% expected |
| Annualized volatility (5.11% daily SD) | **~81%** [L→E] |
| Beta to S&P 500 (1-yr) | 2.10 [L] |

**Reading the numbers:**
- The positive average comes entirely from the 20% bull tail. The median outcome is flat to down.
- The bull probability is the most important input and the least knowable. Moving it from 20% to 10% cuts the expected return from +42% to +10%.

**Sizing.** Full-Kelly sizing on these inputs (13–51% of wealth) is meaningless because the probabilities are subjective. A practitioner would use a small fraction of Kelly *after* haircutting the probabilities.

For this investor's stated mandate (compounding, downside protection, not gambling):
- **0% in the core portfolio.**
- At most **0.5–1%** in an explicitly speculative sleeve.

## 6. Catalysts and checklist

| Date | Event | Why it matters |
|---|---|---|
| **Fri Oct 23, 2026** | ESMO: EIK1003 update; first EIK1004 data; first EIK1005 safety | Tests whether the follow-on pipeline has independent value |
| **Mon Oct 26, 2026** | ESMO: full TeLuRide-005 (EIK1001 + pembro, 1L NSCLC) data | **The key near-term binary for the largest value driver.** Look for PD-L1-subgroup ORR, durability, PFS, and comparison to pembro + chemo |
| ~Nov 12, 2026 | Q3 10-Q | Real cash balance, burn and any runway update. Check for shelf or ATM filings |
| TBD | TeLuRide-006 melanoma PFS | The first *randomized* efficacy test of EIK1001 and the true thesis test |

**Before buying a single share, verify:**
- The Q3 cash figure.
- Seven and Eight milestone and royalty terms (in the S-1).
- The RSU count.
- Any post-lock-up insider or VC selling (Form 4/144).
- The actual ESMO abstracts, not third-party summaries.

## 7. Thesis-killers

1. **EIK1001 randomized failure in melanoma** (PFS HR ≥ ~0.9). This removes ~75% of rNPV and likely triggers restructuring.
2. **NSCLC data that fail to separate from pembro + chemo** in the full ESMO dataset, especially by PD-L1 subgroup or durability.
3. **A deeply discounted financing** (e.g., <$5 with warrants), which permanently transfers value from current holders.
4. **Competitive obsolescence:** saruparib approvals ahead of EIK1003; a WRN-class safety issue or better-differentiated rival.
5. **Licence economics** (Seven and Eight terms unknown) that consume more of EIK1001's value than the 12% royalty burden assumed here.

## 8. What the LSEG report gets right and wrong

| LSEG signal [L] | My read |
|---|---|
| Analyst mean "Buy," target $23.50 (+235%) | Sell-side IPO underwriters (JPM, MS, BofA, Mizuho, Cantor) dominate coverage. Their incentives skew bullish. The one non-underwriter, Wedbush, is at $4 |
| Verus Optimized Score 8 | Backtest-based factor blend. For micro-caps it leans on insider trading (8). That insider signal rests on one Column Group purchase of 89,200 sh at ~$11.56 (~$1.0M) on Sep 3 [S], now ~39% under water |
| Fundamental 10 | Artefact of zero debt; no profitability data |
| Risk 1, Momentum 2 | Accurate: more volatile than 98% of S&P 500 firms; price −25% (1 mo) and −31% (3 mo) |

## Limitations

- **Sources:** primary filings (sec.gov, eikontx.com) could not be opened from this environment. Every [S] figure comes from search-result extracts that often quote the filings verbatim, and should be confirmed against the source documents.
- **Assumptions:** peak sales, PoS, the value-at-approval multiple, the spending path and scenario probabilities are explicit assumptions. Change them in `models/eikn_model.py`.
- **Not found:** Q3 2026 cash; Seven and Eight deal terms; the date of the melanoma PFS readout; the cause of the Sep–Oct decline (no company-specific negative event was found).
- **Method fit:** the project's 30-year YoY projection framework is not meaningful for a pre-revenue biotech whose value hinges on 1–3 trial readouts, so it was replaced by rNPV plus catalyst scenarios.

## Sources

- User-supplied LSEG Stock Reports Plus, Eikon Therapeutics (EIKN-O), report date Oct 15, 2026 (transcribed in `research_notes/Eikon Therapeutics EIKN deep dive/lseg_report_extract.md`)
- Research notes with inline links:
  - `research_notes/Eikon Therapeutics EIKN deep dive/financials_capital_structure.md`: IPO 424B4, Q1/Q2 2026 10-Q extracts, funding press coverage
  - `research_notes/Eikon Therapeutics EIKN deep dive/pipeline_competition_catalysts.md`: ClinicalTrials.gov, ASCO 2026, ESMO 2026 program, analyst actions, competitor publications
- BIO/Informa/QLS clinical development success rates (2006–2015; 2011–2020), cited in the notes
