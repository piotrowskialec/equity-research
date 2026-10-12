# Foundation Underwriting Memo: Autodesk (ADSK)
*Pricing date: 2026-10-09 close ($235.35). Data through the Q2 FY2027 10-Q (quarter ended 2026-07-31), the 2026-08-27 8-K guidance, and the MaintainX close on 2026-08-03.*

**Verdict: FOUNDATION WATCH. Not a buy at $235; accumulate at $166 or below.** Autodesk is a high-quality business: 91% gross margin, 28% ROIC, 16% revenue growth, and deep workflow lock-in. But **$235 already prices it fairly.** The price assumes about **10.6% annual growth in free cash flow after stock comp**, roughly what the company delivers.

**Fair value:**
- Probability-weighted: **$197 at a 10% discount rate, $234 at 9%**.
- Base case: $220 / $263.

**Role in the portfolio:** this is the **fallback to Intuit** if Intuit fails your ethics review. Buy only at a margin of safety.

**Correction to earlier work:** an earlier draft gave a "$322 buy level" and a "27% margin of safety". Both assumed a 22x exit multiple and are withdrawn. On the common method in [`docs/methodology.md`](../docs/methodology.md), Autodesk ranks third of five finalists.

---

## 1. Comparison on the common method
True FCF (FCF minus stock comp, one-offs removed) grows on a fading path. Year 10 uses common exit multiples (bear 12x, base 16.7x, bull 22x). Source: `models/finalists_comparison.py`.

| Ticker | Price | Fair value (10% / 9%) | Base-case annual return | Probability-weighted (geometric) | Bear-case 10-yr loss |
|---|---|---|---|---|---|
| INTU | $302.75 | $427 / $503 | +12.3% | 10.6% | 0% |
| DUOL | $149.92 | $160 / $184 | +7.9% | 6.4% | −34% |
| **ADSK** | **$235.35** | **$221 / $263** | **+6.5%** | **5.2%** | **−36%** |
| PCTY | $153.96 | $133 / $156 | +6.0% | 5.1% | −27% |
| NFLX | $70.30 | $53 / $63 | +5.8% | 3.8% | −53% |

**Why it still matters:** Autodesk has the cleanest conduct record among the higher-ranked names, but see the 2024 governance episode in Section 7.

---

## 2. Audited financials (SEC filings via MetricDuck)
Sources: [10-K FY2026](https://www.sec.gov/Archives/edgar/data/769397/000076939726000015/0000769397-26-000015-index.htm), [10-Q Q2 FY2027](https://www.sec.gov/Archives/edgar/data/769397/000076939726000061/0000769397-26-000061-index.htm), [8-K Q2 FY2027](https://www.sec.gov/Archives/edgar/data/769397/000076939726000059/0000769397-26-000059-index.htm). Fiscal years end January 31.

| $B | FY2023 | FY2024 | FY2025 | FY2026 | FY2027 guide (includes MaintainX) |
|---|---|---|---|---|---|
| Revenue | 5.01 | 5.50 | 6.13 | 7.21 | 8.295–8.345 (+15–16%) |
| Billings | — | — | — | — | 8.575–8.650 |
| Gross margin | 90.4% | 90.7% | 90.6% | 91.0% | — |
| GAAP operating margin | 19.8% | 20.5% | 22.1% | 21.9% | 25–27% |
| Non-GAAP operating margin | — | — | — | — | about 39% |
| FCF | 2.03 | 1.25 | 1.51 | 2.38 | 2.725–2.75 (after about $45M deal costs) |
| Stock comp | 0.66 | 0.70 | 0.68 | 0.79 | about 9% of revenue (about 0.75) |
| **True FCF** | 1.37 | 0.55 | 0.82 | 1.59 | **about 1.99** |
| **Cash quality: FCF / (net income + stock comp + D&A)** | **1.15** | 0.66 | 0.69 | 0.90 | — |
| Diluted shares (M) | 218 | 216 | 217 | 215 | 209 (Jul-26, basic) |

**Q2 FY27 (quarter ended Jul-26):**

| Metric | Value |
|---|---|
| Revenue | $2.046B, +16% (+14% constant currency) |
| By product | Design $1.708B (+16%); Make $244M (+26%) |
| By industry | AECO $1.029B (+17%); AutoCAD $500M (+14%); Manufacturing $385M (+15%) |
| Operating margin | GAAP 29%, non-GAAP 41% |
| FCF | $561M |
| Contract backlog (remaining performance obligations) | Total $7.43B (+2%); next-12-months portion $5.25B (+12%) |
| Unbilled deferred revenue | **−8%**, from deliberately cutting multi-year discounts |

**Balance sheet after MaintainX:**
- **Debt:** $2.5B senior notes (2027 / 2030 / 2031 / 2035), $1B commercial paper at 4.17%, and a $1B 364-day term loan at 4.58%.
- **Net debt:** about $2.35B, roughly 0.8x EBITDA, against a 3.5x covenant.
- **Short-term refinancing need:** about $2.5B over the next 12 months ($1B term loan, $1B commercial paper, $500M notes due June 2027).

**Capital returns:**
- Buybacks of $1.40B in FY26 and about $450M a quarter in FY27.
- **$6.58B of authorization remaining**, about 13% of the market cap.
- No dividend.

---

## 3. Valuation
### What the price assumes
$$EV = 235.35 \times 0.209 + 2.35 = \$51.54\text{B} \qquad \text{True FCF}_{FY27} = 2.7375 - 0.75 = \$1.99\text{B}$$

| Measure | Value |
|---|---|
| True FCF yield | 3.86% |
| EV / true FCF | 25.9x |
| EV / reported FCF | 18.8x |

| Discount rate | 9% | **10%** | 11% |
|---|---|---|---|
| Implied 10-yr true-FCF growth (3% long-run growth after year 10) | 8.4% | **10.6%** | 12.7% |

**Reading:** revenue is growing 14–16% with margins rising, and the price assumes about 10.6%. There is some cushion, but not a margin of safety.

### Scenarios
| | Severe bear | Bear | **Base** | Bull |
|---|---|---|---|---|
| Probability (judgment) | 10% | 20% | **45%** | 25% |
| What happens | AI agents cut seats and pricing; design tools commoditize | Growth slows to single digits; MaintainX disappoints | Guide delivered; margin moves toward the about 41% FY29 non-GAAP target *(target unverified)* | AI drives seat-plus-usage pricing; design, make and operate come together |
| True-FCF growth (yrs 1→10) | −3% → −3% | 4% → 2% | 13% → 6% | 16% → 8% |
| Exit multiple (yr 10 / yr 30) | 10x / 8x | 12x / 10x | 16.7x / 15x | 22x / 18x |
| Share count change per year | −0.5% | −0.5% | −1.5% | −2.0% |
| **10-year price** | $62 | $149 | **$443** | $779 |
| **10-year annual return** | −12.5% | −4.4% | **+6.5%** | +12.7% |
| 30-year price (annual return) | $34 (−6.2%) | $220 (−0.2%) | $1,118 (+5.3%) | $2,240 (+7.8%) |

**Probability-weighted:**
- 10-year price **$430**: **6.2% a year arithmetic, 3.7% geometric**.
- 30-year price $1,110, about 5.3% a year.

**Price levels:**

| Price | Expected 10-yr return (probability-weighted) |
|---|---|
| **$166** | 10% |
| $139 | 12% |
| $240 | 6% (the current price is already at the trim threshold) |

**Price path** (the full year-by-year file is `adsk-30y-projection.csv`):

| | Y1 | Y2 | Y3 | Y5 | Y10 | Y15 | Y20 | Y25 | Y30 |
|---|---|---|---|---|---|---|---|---|---|
| Severe bear | $214 | $194 | $175 | $139 | $62 | $50 | $42 | $37 | $34 |
| Bear | $233 | $229 | $223 | $209 | $149 | $162 | $178 | $197 | $220 |
| Base | $261 | $288 | $314 | $363 | $443 | $591 | $759 | $939 | $1,118 |
| Bull | $276 | $321 | $369 | $478 | $779 | $1,115 | $1,499 | $1,891 | $2,240 |

### Valuation benchmarks
| Benchmark | Value |
|---|---|
| **Takeover comparable:** Schneider Electric's $205/share all-cash deal for PTC (2026-10-05) | $23.7B EV, about 21x 2027 EBITA, about 25x trailing reported FCF. The same multiple on Autodesk's FY27 FCF guide gives about **$317/share**. That is what a strategic buyer might pay, not a value for a minority shareholder. |
| Analyst consensus *(unverified search snippets)* | About $315–319; range about $220–456; Citi Neutral at $246 |

The gap between those figures and the $197–234 fair value comes from two things: stock comp (about 9% of revenue) and richer exit multiples.

### Sizing
- **Full Kelly** against a 4% risk-free rate at **today's price: 50%.** It is a poor guide here, because the expected return at $235 is only about 4–6%.
- **Ruin check:** the severe-bear loss is −74%, so a 7% position would cost 5.2% of the portfolio, above the 5% limit. **Target cap: 6%**, which limits the severe-bear loss to about 4.4%.

---

## 4. Catalysts
| When | Catalyst | Check |
|---|---|---|
| About Nov 24–25, 2026 (estimated from past filing dates) | Q3 FY27 results | Guide: revenue $2.125–2.140B, GAAP EPS $1.57–1.87 |
| Late Feb 2027 (estimated) | FY27 results and **FY28 guidance** | First full-year outlook with MaintainX |
| By mid-2027 | Refinancing about $2.5B of short-term debt into bonds | Removes the overhang |
| FY27–28 | Multi-year discount wind-down washes out | Unbilled deferred revenue stops shrinking |
| Rolling | Agentic AI across Forma, Fusion and Flow (previewed at AU 2026, Sept 15) | Adoption and evidence of usage-based pricing |
| Rolling | MaintainX (over $135M annual recurring revenue at signing, growing more than 50%) | Integration and margin dilution |
| Open | 2024 securities class action and derivative suits | Resolution |

---

## 5. Position-building plan (target 6%)
| Tranche | Size | Condition |
|---|---|---|
| 1 | 2% | **Price ≤ $166** (10% probability-weighted return) |
| 2 | 2% | Price ≤ $166 **and** a quarter with constant-currency growth ≥ 12% and next-12-months backlog growth ≥ 10% |
| 3 | 1% | FY28 guide shows growth ≥ 10% and short-term debt refinanced |
| 4 | 1% | Price ≤ $139 with all of the above still holding |

**Price discipline:** add at $166 or below; hold from $166 to $240; trim above $240. The current price ($235.35) is inside the hold zone, so **no buy today**.

---

## 6. Exit triggers (any one)
1. **Growth:** constant-currency revenue growth below 8% for 2 consecutive quarters, or next-12-months backlog growth below 5%.
2. **Cash-flow quality:** the ratio FCF / (net income + stock comp + D&A) above 1.25 for a fiscal year without a disclosed reason, or a new audit-committee or regulator inquiry.
3. **Balance sheet and dilution:** net debt above 2x EBITDA, another large debt-funded deal, or the share count rising YoY.

**Ethics gate:** any new finding of misleading disclosure means an immediate exit.

---

## 7. Governance record
- **2024 free-cash-flow investigation:** in March 2024 the audit committee investigated FCF and non-GAAP operating-margin practices for FY22–FY24. It found that "decisions about discretionary spending, collections and accounts payable were informed by how they could impact" those metrics. FCF was also a factor in executive pay.
  - **Outcome:** no restatement. The FY24 10-K was delayed to June 2024. The CFO was replaced (and moved to Chief Strategy Officer, which Starboard criticized).
  - **Regulators:** the **SEC and the US Attorney's Office both closed their inquiries in August 2025**. Sources: Bigdata.com (MT Newswires, CNBC, Q2 FY26 release).
- **The numbers line up:** FY23's cash-quality ratio was 1.15, the period under investigation. FY24–25 fell to 0.66–0.69 as billing moved to annual. FY26 is 0.90, a normal level. This is why exit trigger 2 exists.
- **Pending:** the 2024 federal securities class action and the consolidated derivative suits (10-Q legal proceedings).
- **Activist:** Starboard's 2024 proxy fight followed the episode.
- **Assessment:** this was a governance and disclosure problem, not a consumer-harm finding. It was resolved without regulatory action. It is less severe than Intuit's FTC order, but it calls for watching cash-flow quality.

---

## 8. Estimates, proxies and limitations
- **Estimates:**
  - FY27 stock comp is about 9% of revenue (management commentary via a search snippet, not checked against a filing).
  - Post-deal net debt is reconstructed from the Jul-31 balance sheet plus the August 3 closing.
  - Earnings dates are estimated.
  - All growth paths, probabilities and exit multiples are my assumptions.
- **Not verified:** analyst targets, the FY29 margin target and peer multiples come from search snippets that couldn't be fetched in this environment. They are not used in the fair value.
- **Model:** `models/adsk_model.py` reproduces every number in this memo.
- **Price:** last close 2026-10-09.
