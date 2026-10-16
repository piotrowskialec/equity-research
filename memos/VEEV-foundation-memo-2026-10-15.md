# Foundation Underwriting Memo: Veeva Systems (VEEV)
*Pricing date: 2026-10-14 close ($297.35, MetricDuck market-data feed). Data through the Q2 FY2027 10-Q (quarter ended 2026-07-31, filed 2026-08-27). Model: `python3 models/veev_model.py memos/veev-30y-projection.csv`.*

**Verdict: FOUNDATION WATCH. Accumulate slowly; this is not a full buy at $297.**
- **Quality:** Veeva is the highest-quality compounder in the biology universe. It is modality-agnostic, has net cash, its owner-FCF margin is 27% and climbing, and it has a credible public goal of a $6B revenue run-rate by 2030.
- **Price:** today's price already asks for about 15% a year of owner-FCF growth for a decade. That is roughly what Veeva is delivering, so there is little margin of safety.

**Probability-weighted fair value: $260 at a 10% hurdle / $285 at 9%** (price $297.35).
- **10-year expected return:** 8.5% a year arithmetic and 6.8% geometric.
- **30-year expected return:** 6.9% and 5.4% a year respectively.

> **Correction to the 2026-10-15 biology report.** That report used a $301.63 price (single source) and FCF before stock-based compensation (SBC), and found a ~9.6% implied growth hurdle.
>
> On the same 9% discount rate, the true-owner basis used here gives a **14.6%** hurdle. That basis deducts $495M of SBC and the ~$211M of after-tax interest earned on the cash pile, which the model adds back separately as cash.
>
> Veeva still asks for growth *close to* what it is actually delivering. Danaher, by contrast, needs roughly 3x its current growth. So the ranking stands, but the margin of safety is thinner than that report stated.

---

## 1. Why Veeva (comparison on the common method)

| Ticker | Price | Fair value (10% / 9%) | Base 10-yr return | Expected 10-yr return (geometric) | Severe-bear 10-yr return |
|---|---|---|---|---|---|
| **VEEV** | $297.35 (Oct 14) | **$260 / $285** | 8.9%/yr | 6.8%/yr | −7.4%/yr (price $138) |
| DHR (from the biology report, not re-modelled here) | ~$223 (Oct 13) | not computed | ~6%/yr (illustrative) | not computed | ~1%/yr in its bear case |

Why Veeva rather than the wet-lab tools names:
- **It is paid on the volume of trials, filings and launches, not on which modality wins.** Peptide, pill, antibody, gene therapy or AI-designed molecule all run through its systems.
- **It has net cash** ($7.24B, no borrowings found) and a buyback that now exceeds SBC dilution. Basic shares fell 1.25% year on year.
- **Its growth is self-reported and checkable.** It hit its $1B (2020) and $3B (2025) run-rate goals, and the $6B 2030 goal is "on track" per the company ([2025 Investor Day](https://s206.q4cdn.com/200001835/files/doc_events/2025/Oct/16/2025-Veeva-Investor-Day.pdf); [Q3 FY26 8-K](https://www.sec.gov/Archives/edgar/data/1393052/000139305225000074/veev-20251031q326xex991.htm)).

## 2. Audited financials (SEC XBRL via MetricDuck)

| $M (FY ends Jan 31) | FY2023 | FY2024 | FY2025 | FY2026 | TTM Jul-2026 | FY2027 guide |
|---|---|---|---|---|---|---|
| Revenue | 2,155 | 2,364 | 2,747 | 3,195 | 3,460 | 3,682–3,687 |
| Revenue growth | 16.4% | 9.7% | 16.2% | 16.3% | 16.5% | ~15.3% |
| Gross margin | 71.7% | 71.3% | 74.5% | 75.5% | 75.0% | — |
| GAAP operating margin | 21.3% | 18.2% | 25.2% | 28.7% | 29.9% | ~44.5% non-GAAP (~$1,640M) |
| Operating cash flow | 780 | 911 | 1,090 | 1,415 | 1,665 | — |
| Stock comp | 352 | 394 | 437 | 473 | 495 (14.3% of rev) | — |
| After-tax interest on cash (est.) | 36 | 106 | 164 | 211 | 211 | — |
| **Owner operating FCF** (OCF − SBC − capex − after-tax interest) | ~392 | ~412 | ~488 | ~731 | **~945** | ~1,005 (est.) |
| Diluted shares (M) | 162.4 | 163.5 | 165.2 | 167.0 | 165.1 (Q2) | — |

**Sources:**
- 10-Ks: [FY2026](https://www.sec.gov/Archives/edgar/data/1393052/000139305226000014/0001393052-26-000014-index.htm), [FY2025](https://www.sec.gov/Archives/edgar/data/1393052/000139305225000022/0001393052-25-000022-index.htm), [FY2024](https://www.sec.gov/Archives/edgar/data/1393052/000139305224000013/0001393052-24-000013-index.htm), [FY2023](https://www.sec.gov/Archives/edgar/data/1393052/000139305223000025/0001393052-23-000025-index.htm)
- 10-Qs: [Q1 FY27](https://www.sec.gov/Archives/edgar/data/1393052/000139305226000026/0001393052-26-000026-index.htm), [Q2 FY27](https://www.sec.gov/Archives/edgar/data/1393052/000139305226000036/0001393052-26-000036-index.htm)
- Guidance: [Q2 FY27 release](https://s206.q4cdn.com/200001835/files/doc_financials/2027/q2/VEEV-Q2-27-Earnings-Release.pdf)

**Two estimates sit inside the owner-FCF row:**
- **Capex** (~$15M a year) is not XBRL-tagged after FY2020. It was $3–10M a year in FY2017–20.
- **Interest income.** MetricDuck serves a line labelled "interest expense" of $267M for FY2026. For a company with no borrowings this is almost certainly interest and other income on the cash pile. I treat it as income, tax it at 21%, and remove it from operating FCF so the cash is not counted twice. **Verify this in the 10-K income statement.**

**Balance sheet (Jul 31, 2026):**
- Cash $1,812M plus short-term investments $5,431M = **$7.24B**. No borrowings were identified (MetricDuck notes this is not proof of zero debt).
- Total equity $7.43B.
- **Buyback:** $2B authorized Jan 5, 2026 for two years. $180M was used in FY2026 and ~$467M in 1H FY2027 (2.66M shares) ([8-K](https://www.sec.gov/Archives/edgar/data/1393052/000139305226000003/veev20260105ex991sharerepu.htm); [Q2 10-Q](https://www.sec.gov/Archives/edgar/data/0001393052/000139305226000036/veev-20260731.htm)).
- No dividend.
- **Flag:** deferred revenue fell 12% year on year at Q2 ($1.49B → $1.31B, per MetricDuck's earnings summary). This may reflect billing-timing changes, but it is worth reading in the 10-Q before adding.

## 3. Valuation

### What the price assumes

| Item | Value |
|---|---|
| Market cap ($297.35 × 165.06M diluted) | $49.08B |
| Enterprise value (less $7.24B cash) | **$41.84B** |
| EV / reported-style FCF (OCF − capex, $1.65B) | 25.3x, vs a 5-yr median EV/FCF of 44.2x (p25 38.7x) per MetricDuck |
| EV / owner FCF, TTM / FY27E | **44.3x / 41.6x** → owner-FCF yield **2.4%** |
| P/E (TTM GAAP) | 47.9x (5-yr median 55.5x) |

**Reverse DCF** (implied 10-yr owner-FCF CAGR, 3% terminal growth, FY27E owner FCF $1.0B):

| Discount rate | 8% | 9% | 10% | 11% |
|---|---|---|---|---|
| Implied growth | 11.9% | **14.6%** | 17.0% | 19.3% |

Against reported multiples Veeva looks cheap relative to its own history. On a true-owner basis it is fully priced. The stock has also roughly doubled from its 52-week low ($151.43 → $306.22 high; MetricDuck), so much of the re-rating has already happened.

### Scenarios: 30-year YoY projection with multiple compression

**Method:**
- Revenue growth interpolates linearly from year 1 to year 10, then from year 10 to year 30.
- The owner-FCF margin moves from 27.3% to its year-10 and year-30 levels.
- The EV/owner-FCF multiple **compresses** from today's 41.6x to the exit multiple.
- Shares change at a fixed annual rate.
- Price = (owner FCF × multiple + $7.24B cash) / shares.
- Year 1 = FY2028 (ends Jan 2028).
- The full YoY path is in [`memos/veev-30y-projection.csv`](veev-30y-projection.csv).

| Scenario | Prob. | Revenue growth (yr1 → yr10 → yr30) | Owner-FCF margin (yr10 / yr30) | EV/owner FCF (yr10 / yr30) | Shares/yr | What it means |
|---|---|---|---|---|---|---|
| Severe bear | 10% | 8% → 2% → 1% | 20% / 20% | 14x / 11x | +0.5% | CRM migration lost to Salesforce; AI agents compress per-seat pricing |
| Bear | 20% | 11% → 5% → 3% | 28% / 28% | 20x / 14x | −0.5% | Misses the $6B goal (reaches ~$5.4B in FY31); no margin expansion |
| **Base** | 50% | 14% → 9% → 4% | 34% / 35% | 26x / 18x | −1.0% | Hits the **$6.0B goal in FY2031**; operating leverage; mature-software multiple |
| Bull | 20% | 17% → 12% → 5% | 38% / 40% | 31x / 20x | −1.5% | Vault CRM wins most of the industry; data and AI (Falcon) become a second engine |

| Scenario | Revenue FY2037 | Price yr 10 (FY2037) | 10-yr return | Revenue FY2057 | Price yr 30 (FY2057) | 30-yr return |
|---|---|---|---|---|---|---|
| Severe bear | $6.0B | $138 | **−7.4%/yr** | $8.0B | $130 | −2.7%/yr |
| Bear | $7.9B | $329 | 1.0%/yr | $17.2B | $527 | 1.9%/yr |
| **Base** | $10.9B | **$696** | **8.9%/yr** | $37.6B | **$1,997** | **6.6%/yr** |
| Bull | $14.3B | $1,235 | 15.3%/yr | $70.3B | $5,433 | 10.2%/yr |
| **Probability-weighted** | | **$675** | 8.5% arith / **6.8% geo** | | **$2,203** | 6.9% arith / **5.4% geo** |

**Probability-weighted YoY price path** (selected years; every year is in the CSV):

| Year | 1 | 2 | 3 | 5 | 10 | 15 | 20 | 25 | 30 |
|---|---|---|---|---|---|---|---|---|---|
| FY (Jan) | 2028 | 2029 | 2030 | 2032 | 2037 | 2042 | 2047 | 2052 | 2057 |
| Prob-weighted price | $328 | $360 | $395 | $469 | $675 | $994 | $1,388 | $1,815 | $2,203 |
| Base | $332 | $369 | $409 | $492 | $696 | $992 | $1,335 | $1,688 | $1,997 |
| Severe bear | $291 | $282 | $271 | $240 | $138 | $139 | $137 | $134 | $130 |

**How to read the 30-year numbers:**
- **Compounding slows over time.** 30-year returns are *lower* than 10-year ones in every scenario except the severe bear. Growth fades toward GDP-like rates and the multiple keeps compressing, so the stock eventually compounds at roughly its FCF growth plus buybacks.
- **Precision is illusory.** A 30-year price target cannot be precise. Its value is showing that even the base case ends up as a ~6–7% a year compounder from today's price, not a "biology 10-bagger."
- **The bull case is aggressive.** $70B of nominal revenue in FY2057 is roughly 19x today. No TAM evidence was gathered to support it, so treat it as an upper bound.

### Fair value and sizing

| Measure | Value |
|---|---|
| Probability-weighted 10-yr price, discounted at 10% / 9% | **$260 / $285** |
| Entry for a 10%/yr base-case return | $268 |
| Entry for a 10%/yr bear-case return | $127 |
| Kelly (10-yr outcomes vs 4% risk-free) | Unbounded at these inputs (the formula hits its 100% cap). Not a usable guide; it ignores estimation error and correlation with the rest of the book |
| **Size actually used** | Target **3–5% of the portfolio** at full weight, built only at or below fair value (see §5) |

## 4. Catalysts (dated)

| Date | Event | What to watch |
|---|---|---|
| ~late Nov / early Dec 2026 (estimated; Yahoo shows Nov 25, unconfirmed) | Q3 FY2027 results | The Q3 guide is $932–935M revenue and $417–420M non-GAAP operating income ([Q2 release](https://s206.q4cdn.com/200001835/files/doc_financials/2027/q2/VEEV-Q2-27-Earnings-Release.pdf)). Also subscription growth (16% in Q2), the deferred-revenue trend and the Vault CRM live-customer count |
| 2026 (company) | First go-lives of the Veeva Falcon agentic platform, with 5 early adopters | Evidence that AI raises revenue per customer rather than cutting seat counts |
| ~Mar 2027 | FY2028 guidance and 10-K | The growth rate implied for the path to $6B, and capex and interest disclosure |
| Through Sep 2030 | Wind-down of legacy Veeva CRM on the Salesforce platform ([IntuitionLabs](https://intuitionlabs.ai/articles/veeva-vault-vs-salesforce-life-sciences-crm)) | Every top-20 biopharma CRM decision. Salesforce has publicly won AstraZeneca and Novartis; Veeva cites Novo Nordisk International Operations, Roche and Merck (secondary sources) |
| Through Jan 2028 | $2B buyback authorization | Whether the pace of repurchases keeps net shares falling |

## 5. Position-building plan

Build in four equal tranches. Each tranche needs the thesis intact (no exit trigger hit) **and** the price condition:

| Tranche | Condition | Rationale |
|---|---|---|
| 1 (25%) | Now, at ≤$300 | Price ≈ the 9%-hurdle fair value ($285 + ~5%). Establishes the position |
| 2 (25%) | After Q3 FY27 results if subscription growth is ≥14%, at ≤$285 | 9%-hurdle fair value |
| 3 (25%) | ≤$260 | 10%-hurdle fair value |
| 4 (25%) | ≤$235 | ~10% below fair value, for a margin of safety. The 52-week low was $151, so this level is reachable |

If the price runs away above $300, keep only tranche 1. Chasing would require bull-case outcomes to earn 10% a year.

## 6. Exit triggers (any one)

1. **Subscription revenue growth below 10%** year on year for two consecutive quarters.
2. **Owner-FCF margin below 22%** on a trailing-twelve-month basis.
3. **CRM migration loss:** three or more publicly reported top-20 biopharma Vault CRM losses to Salesforce, or management withdraws or cuts the $6B 2030 goal.
4. **Ethics gate:** a material patient-data privacy breach or regulatory sanction in its data products, or the abandonment of its public-benefit-corporation commitments.

## 7. Ethics and governance record

- **What it does:** Veeva's products make clinical trials, regulatory submissions and drug safety work faster and more compliant. That is a plausibly positive social contribution, and there is no direct exposure to drug pricing.
- **Public benefit corporation:** Veeva converted to a PBC in 2021. This is background knowledge, not re-verified in this research; confirm in the 10-K.
- **Dilution:** SBC is high at 14.3% of revenue, though buybacks now offset it. Weigh this as a governance cost.
- **Data privacy:** its data products (e.g., HCP and patient-level datasets) carry privacy and regulatory risk. No sanction was found, but this was not specifically researched.
- **Founder-CEO:** Peter Gassner is founder and CEO. His ownership stake and any remaining dual-class features were not verified in this research.

## 8. Estimates, proxies and limitations

- **Estimates in the inputs:**
  - **Interest-income treatment:** the $267M line is treated as income; this is a judgment.
  - **Capex:** ~$15M a year.
  - **FY27 owner FCF:** owner margin × the guide midpoint.
  - **Scenario inputs:** probabilities, growth fades, margins and exit multiples are analyst assumptions. They are not forecasts from the company or consensus.
- **Price and share count:**
  - **Price:** $297.35 is the MetricDuck end-of-day close for Oct 14, 2026. A news-sourced $301.63 used earlier in the biology report conflicts with it; MetricDuck is preferred.
  - **Share count:** the model uses the 165.06M diluted weighted count rather than the 161.83M period-end basic count, which is conservative.
- **Cash** is held flat in the projection. Future FCF is assumed spent on buybacks (captured in the share decline), not accumulated. If Veeva hoards cash instead, per-share values are understated in the bull and base cases and the returns depend on reinvestment.
- **Not modelled:** M&A, a large-scale return of the $7.2B cash, rate changes to interest income, FX, taxes beyond 21%, and recession or biopharma budget cycles (Veeva's customers cut spending in FY2024, when growth fell to 9.7%).
- **30-year horizon:** this is a disciplined thought experiment, not a forecast. Its main lesson is that today's price embeds most of a strong base case.

*Research and analysis, not personalized financial advice.*
