# Foundation Underwriting Memo: Danaher (DHR)
*Pricing date: 2026-10-14 close ($224.69, MetricDuck market-data feed). Data through the Q2 2026 10-Q (quarter ended 2026-06-26, filed 2026-07-21). Model: `python3 models/dhr_model.py memos/dhr-30y-projection.csv`.*

**Verdict: PASS at $225 (watch list; becomes interesting near $165, attractive below $150).**

Danaher is a high-quality franchise:
- 58–60% gross margins and a Danaher Business System operating culture.
- Bioprocessing leverage to the biologics and peptide build-out.
- A 0.6% dividend plus buybacks.

The price is the problem:
- **What the price assumes:** it implies **~11% a year** of unlevered owner-FCF growth for a decade at a 9% discount rate, against **3–4% core growth** guided for 2026.
- **Debt:** it now carries **$22.2B of net debt** after the $9.9B Masimo deal.

**Probability-weighted fair value: $149 at a 10% hurdle / $163 at 9%**, about 27–34% below the price. Expected 10-year total return including dividends is **4.3% a year** (base case 6.1%). Over 30 years it is 4.8% a year (base 5.8%).

This confirms and sharpens the biology report's ranking: on an identical method, **Veeva (fair value $260–285 vs $297) is far closer to fair value than Danaher.**

---

## 1. Why look at Danaher (comparison on the common method)

| Ticker | Price (Oct 14) | Fair value (10% / 9%) | Base 10-yr return | Expected 10-yr return | Severe-bear 10-yr | Implied owner-FCF growth at r = 9% | Delivered growth |
|---|---|---|---|---|---|---|---|
| **DHR** | $224.69 | **$149 / $163** | 6.1%/yr (incl. dividends) | 4.3%/yr total return (3.4% geometric, price only) | −8.9%/yr | **11.1%** | 3–4% core (2026 guide) |
| VEEV ([memo](VEEV-foundation-memo-2026-10-15.md)) | $297.35 | $260 / $285 | 8.9%/yr | 8.5% arith / 6.8% geometric | −7.4%/yr | 14.6% | 16–18% revenue |

The case for Danaher as a "biology" holding:
- **Biotechnology segment** (Cytiva, Pall), $7.29B in FY2025, +7.9%, 25.6% segment operating margin: it sells the resins, media, filters and single-use systems used to make biologics and peptides.
- **Life Sciences** (Beckman, SCIEX, Leica, IDT, Abcam): $7.33B, flat, 7.1% margin.
- **Diagnostics** (Cepheid, Radiometer, Beckman Dx, now Masimo): $9.94B, +1.6%, 26.7% margin.
- These are SEC XBRL segment data for FY2025 via MetricDuck.

**Coverage-rule note:** CLAUDE.md excludes conglomerates. Danaher was historically one, but after spinning off Fortive (2016), Envista (2019) and Veralto (2023) it is a focused life-science and diagnostics company. The spin-off history is background knowledge, not re-verified here. It qualifies, but the Masimo deal (patient monitoring) shows its appetite for adjacent M&A.

## 2. Audited financials (SEC XBRL via MetricDuck)

| $B (calendar FY) | FY2022 | FY2023 | FY2024 | FY2025 | TTM Jun-2026 | 2026 guide |
|---|---|---|---|---|---|---|
| Revenue | 26.64 | 23.89 | 23.88 | 24.57 | 25.11 | core +3–4%; Q3 core +2–3% |
| Revenue growth | +7.4% | −10.3% | −0.1% | +2.9% | +4.6% | |
| Gross margin | 60.8% | 58.7% | 59.5% | 59.1% | 58.5% | |
| GAAP operating margin | 28.3% | 21.8% | 20.4% | 19.1% | 20.4% | |
| Operating cash flow | 8.52 | 7.16 | 6.69 | 6.42 | 6.63 | |
| Capex | 1.12 | 1.38 | 1.39 | 1.16 | 1.17 | |
| FCF (reported) | 7.40 | 5.78 | 5.30 | 5.26 | 5.47 | non-GAAP Q2 FCF $1.3B, +15.5% |
| Stock comp | 0.30 | 0.31 | 0.29 | 0.30 | ~0.30 (est.) | |
| FCF margin | 27.8% | 24.2% | 22.2% | 21.4% | 21.8% | |
| Adjusted EPS (non-GAAP) | — | — | — | — | — | **$8.45–8.60** (raised) |
| GAAP diluted EPS | 9.66 | 6.38 | 5.29 | 5.05 | — | |
| Diluted shares (M) | 737.1 | 743.1 | 737.2 | 716.1 | 707.6 (Q2) | |

**Sources:**
- 10-Ks: [FY2025](https://www.sec.gov/Archives/edgar/data/313616/000031361626000062/0000313616-26-000062-index.htm), [FY2024](https://www.sec.gov/Archives/edgar/data/313616/000031361625000043/0000313616-25-000043-index.htm), [FY2023](https://www.sec.gov/Archives/edgar/data/313616/000031361624000052/0000313616-24-000052-index.htm)
- 10-Qs: [Q1 2026](https://www.sec.gov/Archives/edgar/data/313616/000031361626000107/0000313616-26-000107-index.htm), [Q2 2026](https://www.sec.gov/Archives/edgar/data/313616/000031361626000161/0000313616-26-000161-index.htm)
- Guidance: [Q2 2026 release (8-K)](https://www.sec.gov/Archives/edgar/data/0000313616/000031361626000163/dhr-20260721xex991.htm); EPS guide per [RTTNews](https://www.rttnews.com/3668717/danaher-raises-fy26-earnings-guidance.aspx?type=ern); core guide per [Webull](https://www.webull.com.au/news-detail/15265697695343616)

**The trend is the thesis problem.** FCF margin has fallen every year since the 2021–22 COVID-testing peak (28.7% → 21.4%). Reported revenue in 2025 was still 8% below 2022.

**Balance sheet (Jun 26, 2026):**
- Total debt $26.56B (up from $18.48B a quarter earlier, Masimo-funded). Cash $4.35B. **Net debt $22.21B ≈ 3.9x owner FCF.**
- Goodwill $47.4B plus intangibles $21.4B = 74% of total assets.
- Interest expense rose to $107M in Q2, from $63M in Q1.

**Masimo deal:** $180/share cash, ~$9.9B including assumed debt; closed **June 10, 2026**, ahead of schedule. Masimo's 2025 preliminary revenue was ~$1.52B ([Masimo 8-K, Jan 2026](https://www.sec.gov/Archives/edgar/data/937556/000093755626000005/masi-20260112x8kxex991.htm); [InsideArbitrage](https://www.insidearbitrage.com/2026/02/danaher-to-acquire-masimo-for-9-9-billion); [Respiratory Therapy](https://respiratory-therapy.com/products-treatment/industry-regulatory-news/business-news/danaher-completes-acquisition-of-masimo/)).

**Capital returns (TTM):**
- Buybacks $2.90B and dividends $964M; basic shares −1.8% year on year.
- The Q2 dividend per share rose 25.7%.

## 3. Valuation

### What the price assumes

| Item | Value |
|---|---|
| Market cap ($224.69 × 707.6M diluted) | $159.0B |
| Enterprise value (+ $22.21B net debt) | **$181.2B** |
| Unlevered owner FCF, TTM (FCF 5.47 − SBC ~0.30 + after-tax interest ~0.23) | $5.40B |
| + Masimo full-year run-rate (est.) | +$0.28B → **$5.68B pro forma** (21.3% of $26.7B pro-forma revenue) |
| EV / owner FCF | **31.9x** → owner-FCF yield **3.1%** (5-yr median EV/reported FCF 29.7x; p25 26.4x) |
| Dividend yield | 0.61% |

**Reverse DCF** (implied 10-yr unlevered owner-FCF CAGR, 3% terminal growth):

| Discount rate | 8% | 9% | 10% | 11% |
|---|---|---|---|---|
| Implied growth | 8.5% | **11.1%** | 13.4% | 15.6% |

Even at an 8% discount rate the price needs 8.5% a year. That is more than double the 2026 core growth guide and above management's own "exit 2026 at mid-single-digit core growth" ambition ([iTiger summary](https://www.itiger.com/hans/news/2653276171)).

### Scenarios: 30-year YoY projection with multiple compression

**Method** (identical to the Veeva memo, plus leverage and dividends):
- Revenue growth interpolates year 1 → year 10 → year 30.
- The owner-FCF margin moves from 21.3%.
- EV/owner FCF **compresses** from 31.9x.
- Price = (owner FCF × multiple − $22.2B net debt) / shares.
- Dividends are paid at a constant 17% of owner FCF.
- Year 1 = FY2027. The full YoY path is in [`memos/dhr-30y-projection.csv`](dhr-30y-projection.csv).

| Scenario | Prob. | Revenue growth (yr1 → yr10 → yr30) | Owner-FCF margin (yr10 / yr30) | EV/owner FCF (yr10 / yr30) | Shares/yr | What it means |
|---|---|---|---|---|---|---|
| Severe bear | 10% | 2% → 1% → 1% | 18% / 18% | 14x / 11x | 0% | Biopharma capex stays depressed; NIH and China weakness persists; Masimo dilutes margins; leverage magnifies the fall |
| Bear | 20% | 4% → 3% → 2.5% | 21% / 21% | 18x / 14x | −1.0% | Today's growth persists; no margin recovery |
| **Base** | 50% | 6% → 5% → 3.5% | 24% / 25% | 23x / 17x | −1.5% | Bioprocess recovery and Masimo get back to mid-single-digit growth plus bolt-on M&A; margin recovers to the FY2023 level |
| Bull | 20% | 8% → 7% → 4% | 27% / 28% | 27x / 19x | −2.0% | A biologics/peptide capacity super-cycle, with margins back toward the 2021–22 peak |

| Scenario | Price yr 10 (FY2036) | 10-yr return, price / incl. dividends | Price yr 30 (FY2056) | 30-yr return, price / incl. dividends |
|---|---|---|---|---|
| Severe bear | $79 | −9.9% / **−8.9%** | $74 | −3.6% / −2.5% |
| Bear | $187 | −1.8% / −0.9% | $320 | 1.2% / 2.2% |
| **Base** | **$377** | 5.3% / **6.1%** | **$933** | 4.9% / **5.8%** |
| Bull | $654 | 11.3% / 12.0% | $2,119 | 7.8% / 8.7% |
| **Probability-weighted** | **$365** | 5.0% arith (3.4% geometric) / **4.3%** | **$962** | 5.0% / **4.8%** |

The probability-weighted total-return figures are the probability-weighted average of each scenario's total-return IRR.

**Probability-weighted YoY price path** (selected years; every year is in the CSV):

| Year | 1 | 2 | 3 | 5 | 10 | 15 | 20 | 25 | 30 |
|---|---|---|---|---|---|---|---|---|---|
| FY | 2027 | 2028 | 2029 | 2031 | 2036 | 2041 | 2046 | 2051 | 2056 |
| Prob-weighted | $237 | $249 | $262 | $289 | $365 | $486 | $629 | $791 | $962 |
| Base | $239 | $254 | $270 | $301 | $377 | $492 | $626 | $774 | $933 |
| Severe bear | $211 | $198 | $183 | $154 | $79 | $78 | $77 | $76 | $74 |

**Base-case sensitivity to the year-10 exit multiple** (the most contestable assumption):

| Exit EV/owner FCF | 20x | **23x (model)** | 26x | 30x | 32x (≈ today) |
|---|---|---|---|---|---|
| Base 10-yr price | $323 | $377 | $431 | $502 | $538 |
| Base 10-yr total return | 4.4% | 5.9% | 7.3% | 8.8% | 9.6% |

**Even with zero multiple compression, the base case does not clear a 10% hurdle.** The growth simply is not there at today's price.

### Fair value and sizing

| Measure | Value |
|---|---|
| Probability-weighted 10-yr price + dividends, discounted at 10% / 9% | **$149 / $163** |
| Kelly (10-yr, vs 4% risk-free) | 57%. Not meaningful: the expected excess return is small and the estimate ignores parameter error |
| **Size actually used** | **0% at $225.** Re-underwrite at ≤$165, the 9%-hurdle fair value |

## 4. Catalysts (dated)

| Date | Event | What to watch |
|---|---|---|
| ~Oct 21, 2026 (expected; Danaher reported Q3 2025 on Oct 21, 2025, so this date is unconfirmed) | Q3 2026 results | Core growth vs the +2–3% guide (respiratory testing ~250bp headwind per [Hudson Labs](https://www.hudson-labs.com/research/danaher-q3-2026-earnings-preview-dhr-guidance-and-preview)); bioprocess orders vs shipments (resin timing); first full quarter of Masimo; interest expense |
| Jan 2027 | FY2026 results and 2027 guidance | Whether core growth is guided at mid-single digits, and the deleveraging pace |
| 2026–2028 | Masimo integration | Masimo's ~27–30% operating-margin targets (company long-range plan, secondary source) vs dilution of Danaher's margins |

## 5. Position-building plan

None at the current price. Watch-list triggers:

| Tranche | Condition |
|---|---|
| 1 (33%) | ≤$165, **and** reported core growth ≥4% for two consecutive quarters |
| 2 (33%) | ≤$150 (10%-hurdle fair value) |
| 3 (33%) | ≤$135, if bioprocess orders keep growing (a margin of safety against the bear case) |

A path to these prices exists: the 52-week low was $161.91 (MetricDuck), and the five-year EV/FCF p25 is 26.4x.

## 6. Exit triggers (if owned)

1. Core growth below 3% for four consecutive quarters after 2026.
2. Net debt / owner FCF above 4.5x, or another large leveraged deal before deleveraging below 3x.
3. FCF margin below 19% on a trailing-twelve-month basis.
4. **Ethics gate:** a material product-safety, export-control or bribery enforcement action.

## 7. Ethics and governance record

- **What it does:** tools for biologics manufacturing, diagnostics and research, with positive health utility. There is no direct drug-pricing exposure.
- **Capital allocation:** the Danaher Business System and long M&A history have created value historically, with 10- and 20-year total-return CAGRs of 12.8% and 12.4% (FinanceCharts, single source). But it also concentrates risk in goodwill (74% of assets) and in acquisition pricing.
- **Not researched this session:** product-liability and enforcement history (including Masimo's own litigation history and the Beckman Coulter and Cepheid regulatory records), and political or China-exposure risks. Treat the ethics gate as untested.

## 8. Estimates, proxies and limitations

- **Estimates in the inputs:**
  - TTM SBC (~$0.30B) and TTM interest (~$0.29B) are partly estimated, because the Q3 2025 quarterly values were not pulled.
  - Masimo's run-rate owner FCF (+$0.28B) and revenue (+$1.55B) are estimates from its preliminary 2025 revenue and a secondary summary of its long-range plan.
  - The Masimo financing mix is unconfirmed: sources conflict on cash on hand vs new debt, but Q2 debt rose $8.1B.
- **Debt and cash:** net debt is held flat for 30 years. In reality Danaher typically delevers and then re-levers for M&A. M&A-driven growth is not modelled explicitly beyond the base and bull revenue paths.
- **Comparability:** the model uses unlevered owner FCF against enterprise value, while the Veeva model uses unlevered operating owner FCF with interest income on cash removed. Both are consistent with their own EV.
- **Assumptions:** scenario probabilities, growth fades, margins and exit multiples are analyst assumptions, not forecasts.
- **Q3 timing:** Q3 2026 results (expected ~Oct 21) may change the inputs within a week. Re-run the model afterwards.
- **30-year horizon:** this is a disciplined thought experiment. Its main finding is that **Danaher's price embeds a growth recovery its recent results do not yet show.**

*Research and analysis, not personalized financial advice.*
