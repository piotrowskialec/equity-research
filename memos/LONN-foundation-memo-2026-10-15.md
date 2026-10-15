# Foundation Underwriting Memo: Lonza Group (LONN.SW)
*Pricing date: 2026-10-14 SIX close, **CHF 585.40** ([ad-hoc-news](https://www.ad-hoc-news.de/boerse/news/corporate-news/lonza-hebt-wachstumsziele-an-10-00-bis-13-00-prozent-wachstum-praegt-die-lonza-group-aktie/70327536)). Alternatives: 580.6 (Investing.com) and 585.00. Oct 15 was trading ~2–3% higher. Data through H1 2026 (half-year to 2026-06-30) and the 14 Oct 2026 Capital Markets Day (CMD). Model: `python3 models/lonn_model.py memos/lonn-30y-projection.csv`. All figures CHF.*

**Verdict: FOUNDATION WATCH. Accumulate below CHF 535; it ranks between Veeva and Danaher.**

Lonza is the best-positioned pure CDMO for the biologics, ADC and peptide build-out:
- **Growth:** sales +16% at constant exchange rates (CER) in H1 2026.
- **Margins:** CORE EBITDA margin up to 34.8%.
- **New targets:** organic growth of 10–13% and a "high-thirties" margin.

But it is still in a heavy capex phase (17–20% of sales), so owner FCF is only ~10% of sales. At CHF 585 the price needs **~17.5% a year of owner-FCF growth at an 8% CHF discount rate**. The base case delivers ~16%.

**Probability-weighted fair value:**
- **CHF 489 / 536 / 588** at 10% / 9% / 8% hurdles.
- **Expected 10-year total return:** 6.7% a year in CHF, including dividends (base 8.9%).
- **30-year:** 6.6% a year.

**Currency note.** Swiss 10-year yields are ~0.6% against ~4% in the US, so a CHF 8% hurdle carries roughly the same risk premium as a USD 10–11% hurdle. On that basis Lonza is about **fairly valued**. It is better value than Danaher (−27 to −34% vs fair value) and about level with Veeva (−4 to −12%).

> **Data-quality warning.** Lonza does not file with the SEC, and its IR site and PDFs could not be opened from this environment. Every input comes from search-result extracts of Lonza's own releases (tagged in `research_notes/Lonza 30 year projection/`).
>
> Several key items are **estimates**:
> - June-2026 net debt
> - share-based payments
> - D&A
> - the value of the retained 40% CHI stake
> - the treasury-share count
>
> Re-check against the H1 2026 report and CMD deck before buying.

---

## 1. Why Lonza (comparison on the common method)

| Ticker | Price (Oct 14) | Fair value (10% / 9%) | Base 10-yr return | Expected 10-yr return | Severe-bear 10-yr | Implied owner-FCF growth | Delivered |
|---|---|---|---|---|---|---|---|
| **LONN** (CHF) | CHF 585.40 | **CHF 489 / 536** (CHF 588 at 8%) | 8.9% total return | 6.7% total return (4.8% price, geometric) | −8.0% | 17.5% at r = 8% (20.2% at 9%) | +16% CER sales; owner FCF should outgrow sales as capex intensity falls |
| VEEV ([memo](VEEV-foundation-memo-2026-10-15.md)) | $297.35 | $260 / $285 | 8.9% | 8.5% arith / 6.8% geometric | −7.4% | 14.6% at 9% | 16–18% |
| DHR ([memo](DHR-foundation-memo-2026-10-15.md)) | $224.69 | $149 / $163 | 6.1% total return | 4.3% total return | −8.9% | 11.1% at 9% | 3–4% core |

**Why it matters for the biology thesis:** Lonza manufactures the drugs, so it gains whichever biologic, ADC or peptide wins.
- **Advanced Synthesis** (small molecules, peptides, ADC payloads): +27.7% CER, 48.1% margin in H1 2026.
- **Specialized Modalities** (bioconjugates/ADCs, cell and gene): +22.6%, 28.0% margin.
- **Integrated Biologics:** +10.0%, 36.0% margin.

**Its weakness vs Veeva:** it is capital-intensive (owner FCF ~30% of CORE EBITDA vs Veeva's ~27% of *sales*) and customer- and cycle-exposed. The Moderna volume loss after COVID and the ~60% drawdown from CHF 785 (Sep 2021) to CHF 312 (Oct 2023) show that.

## 2. Financial statements: period-over-period with variance analysis

*Per the financial-statements and variance-analysis workflows. Materiality: ±10% or ±CHF 100m on income-statement lines; ±200bp on margins.*

### Multi-year summary (CHF m)

| Line | FY2021 | FY2022 | FY2023 | FY2024 | FY2025 | FY25 vs FY24 | Basis note |
|---|---|---|---|---|---|---|---|
| Sales | 5,409 | 6,223 | ~6,717 | 6,574 | ~6,500 | n.m. (CHI moved to discontinued) | FY21–24 include CHI (~CHF 1.1bn sales); FY25 = CDMO only |
| CORE EBITDA | 1,665 | 1,995 | 1,999 | 1,908 | 2,064 | +156 (+8.2%) | Company-adjusted (non-IFRS) |
| CORE EBITDA margin | 30.8% | 32.1% | 29.8% | 29.0% | 31.6% | **+260bp** ⚑ | |
| Net profit | 677 | 1,218 | 655 | 637 (602 continuing) | 909 | +307 vs continuing (+51%) ⚑ | |
| CORE EPS (CHF) | n.f. | n.f. | 13.89 | 15.03 | 15.08 | +0.3% | |
| Capex | ~24% of sales | 1,268 (conflict) | 1,682 / 1,071 (conflict) | 1,417 (22%) | 1,373 (~21%) | −44 (−3.1%) | |
| Lonza FCF (before M&A) | n.f. | n.f. | 329 / ~374 (conflict) | 473 | 674 group / **545 CDMO** | +201 group (+42%) ⚑ | Definition of "operational FCF" not confirmed |
| Net debt | n.f. | n.f. | ~0.5x CORE EBITDA | 2,859 (1.5x) | 3,258 (1.4x group) | +399 ⚑ | Vacaville (~USD 1.2bn, Oct 2024) |
| Dividend / share (CHF) | n.f. | n.f. | n.f. | 4.00 | 5.00 | +25% | |

n.f. = not found. ⚑ = material variance.

### H1 2026 vs H1 2025 (CDMO, CHF m)

| Line | H1 2025 (restated CDMO) | H1 2026 | Δ CHF m | Δ % | Margin Δ |
|---|---|---|---|---|---|
| Sales | 3,034 | 3,374 | **+340** ⚑ | +11.2% reported / +16.0% CER | |
| CORE EBITDA | 922 | 1,175 | **+253** ⚑ | +27.4% | 30.4% → 34.8%, **+444bp** ⚑ |
| Basic EPS (CHF) | 5.68 (continuing) | 8.18 | +2.50 | +44% ⚑ | |
| Capex | ~643 (est., 21.2%) | 530 (15.7%) | −113 | −18% ⚑ | −550bp of sales |
| FCF | 116 | 426 | **+310** ⚑ | +267% | |

### Variance bridges (waterfalls)

```
SALES BRIDGE: H1 2025 → H1 2026 (CHF m)
H1 2025 CDMO sales                                3,034
  |--[+] Advanced Synthesis, CER growth (+27.7%)    +189   (est. split)
  |--[+] Integrated Biologics, CER growth (+10.0%)  +177   (est. split)
  |--[+] Specialized Modalities, CER (+22.6%)       +129   (est. split; residual segment)
  |--[-] Rounding / other                             −9
  |--[-] FX translation (strong CHF)                −145   (−4.8% of base)
H1 2026 CDMO sales                                3,374   Net +340 (+11.2%)
```

| Driver | CHF m | % of variance | Outlook |
|---|---|---|---|
| Advanced Synthesis (CER) | +189 | 56% | Strong; peptide/ADC-payload demand. Watch GLP-1 oral-pill substitution (orforglipron is a small molecule, potentially still Lonza-addressable) |
| Integrated Biologics (CER) | +177 | 52% | Steady. Vacaville is flat at ~CHF 0.6bn through 2028, then ramps to up to CHF 2bn by the early 2030s (company) |
| Specialized Modalities (CER) | +129 | 38% | Bioconjugates strong; cell & gene historically volatile |
| FX | −145 | −43% | Recurring headwind (2–3% guided for FY2026); a structural feature of a CHF reporter with USD sales |
| **Total** | **+340** | 100% | |

Segment prior-period figures are back-solved from reported H1 2026 sales and CER growth with a uniform FX factor. They are estimates, so the split will differ slightly from Lonza's own bridge.

```
CORE EBITDA BRIDGE: H1 2025 → H1 2026 (CHF m)
H1 2025 CORE EBITDA                                 922   (30.4%)
  |--[+] Volume: +340 sales × 30.4% prior margin    +103
  |--[+] Margin: +444bp × 3,374 current sales       +150   (mix toward 48%-margin Advanced Synthesis; utilisation)
H1 2026 CORE EBITDA                               1,175   (34.8%)   Net +253 (+27.4%)
```

**Material-variance narratives:**
- **CORE EBITDA (+CHF 253m, +27.4%, favourable).** About 59% of the gain is margin rather than volume: mix shifts to Advanced Synthesis (48.1% margin) and utilisation rises at Visp. *Outlook:* management guides a slower H2 and 33–34% for the full year, so H1's 34.8% is seasonally high. *Action:* monitor the H2 margin vs the 33–34% guide.
- **FCF (+CHF 310m, +267%, favourable).** Driven by EBITDA growth and capex falling to 15.7% of sales, partly timing: Lonza says some capex is slipping into 2027. *Outlook:* partly timing, partly a trend as capex intensity normalises. *Action:* do not annualise H1. FY2026E owner FCF is modelled at ~CHF 0.70bn.
- **FX (−CHF 145m).** Unfavourable and recurring. *Outlook:* continues while the CHF is strong. *Action:* none for the thesis; it matters for USD-based holders (see §3).

## 3. Valuation

### Pro-forma balance sheet and enterprise value

| Item | CHF bn | Source |
|---|---|---|
| Market cap (585.40 × ~69.87m shares) | 40.90 | Price per ad-hoc-news; shares implied from CHF 40.9bn market cap (est.) |
| Net debt, end-2025 | 3.26 | FY2025 release |
| → Jun-2026 (est.: − H1 FCF 0.43 + dividend 0.35) | 3.18 | est. (not found) |
| − CHI upfront proceeds (60% to Lone Star, closing by end-2026) | −1.70 | Lonza, Mar 2026 |
| + CHF 500m expedited buyback (→ ~69.0m shares) | +0.50 | Lonza |
| **Pro-forma net debt** | **1.98** | est. |
| − Retained 40% CHI stake (conservative) | −0.50 | est. |
| **Core enterprise value** | **41.88** | |

### FY2026E owner FCF (CDMO), bottom-up

| Item | CHF bn | Basis |
|---|---|---|
| Sales | 7.07 | 6.5 × (1 + 11.5% CER) × (1 − 2.5% FX), per guidance |
| CORE EBITDA (33.5%) | 2.37 | Guide 33–34% |
| − Capex (17%) | −1.20 | "Middle of mid-to-high-teens" |
| − Unlevered cash tax (17.5% on EBITDA − D&A at 8.5% of sales) | −0.31 | ETR guide 17–19%; D&A est. |
| − Working capital (1.5% of sales) | −0.11 | est. |
| − Share-based payments | −0.05 | est. (not found) |
| **Owner FCF** | **0.70** (9.9% of sales; 30% of EBITDA) | Cross-check: FY2025 CDMO FCF 0.545; H1 2026 0.426 |

| Multiple | Value |
|---|---|
| EV / CORE EBITDA FY26E | **17.7x** (10-yr median ~24x; year-end 2025 19.4x per GuruFocus/aggregators) |
| EV / owner FCF FY26E | **59.8x** → 1.7% yield. Depressed by growth capex |
| Dividend yield | 0.85% (CHF 5.00) |
| Forward P/E (consensus-implied) | ~30x 2026, 26x 2027, 22x 2028 (StocksGuide; single source) |

**Reverse DCF** (implied 10-yr owner-FCF CAGR, terminal 2.5%, CHF):

| Discount rate (CHF) | 7% | 8% | 9% | 10% |
|---|---|---|---|---|
| Implied growth | 14.5% | **17.5%** | 20.2% | 22.7% |

In the base case owner FCF compounds at **~16%** (CHF 0.70bn → 3.17bn by FY2036), because the margin rises from 9.9% to 19% as capex intensity falls and the EBITDA margin expands. That is just short of the 17.5% the price needs at 8%.

### Scenarios: 30-year YoY projection with multiple compression

**Method** (identical to the Veeva and Danaher memos):
- Revenue growth interpolates year 1 → 10 → 30.
- The owner-FCF margin moves from 9.9%.
- EV/owner FCF **compresses** from 59.8x.
- Price = (owner FCF × multiple − CHF 1.98bn net debt + CHF 0.5bn CHI stake) / shares.
- Dividends are paid at 50% of owner FCF (today's ratio).
- Year 1 = FY2027. Full YoY path: [`memos/lonn-30y-projection.csv`](lonn-30y-projection.csv).

| Scenario | Prob. | Sales growth (yr1 → 10 → 30) | Owner-FCF margin (yr10 / 30) | EV/owner FCF (yr10 / 30) | Shares/yr | What it means |
|---|---|---|---|---|---|---|
| Severe bear | 10% | 6% → 2% → 1.5% | 10% / 11% | 15x / 12x | 0% | CDMO overcapacity (Samsung ~845 kL, Fujifilm, Thermo) and pharma insourcing; capex stays high for low returns; the oral-GLP-1 shift hits the peptide upside |
| Bear | 20% | 8% → 4% → 2.5% | 14% / 15% | 20x / 15x | 0% | Below the 10–13% target; margin stalls in the low 30s |
| **Base** | 50% | 11% → 7% → 3.5% | 19% / 20% | 25x / 18x | −0.5% | Hits the CMD 10–13% range near term; CORE EBITDA ~38%; capex falls to ~13% of sales by the mid-2030s as growth slows. Note the CMD says capex stays mid-to-high teens "mid-term" |
| Bull | 20% | 13% → 9% → 4% | 23% / 24% | 29x / 20x | −1.0% | Vacaville reaches CHF 2bn; ADC/peptide boom; BIOSECURE reshoring benefits |

| Scenario | Sales FY2036 | Price yr 10 (FY2036) | 10-yr return (price / total) | Sales FY2056 | Price yr 30 | 30-yr return (price / total) |
|---|---|---|---|---|---|---|
| Severe bear | 10.4bn | CHF 206 | −9.9% / **−8.0%** | 14.8bn | CHF 261 | −2.7% / −0.5% |
| Bear | 12.7bn | CHF 492 | −1.7% / −0.1% | 23.8bn | CHF 754 | 0.8% / 3.1% |
| **Base** | 16.7bn | **CHF 1,187** | 7.3% / **8.9%** | 45.7bn | **CHF 2,746** | 5.3% / **7.7%** |
| Bull | 20.1bn | CHF 2,119 | 13.7% / 15.3% | 68.9bn | CHF 6,448 | 8.3% / 11.0% |
| **Probability-weighted** | | **CHF 1,136** | 6.9% arith (4.8% geometric) / **6.7%** | | **CHF 2,840** | 5.4% / **6.6%** |

**Probability-weighted YoY price path** (selected; every year in the CSV):

| Year | 1 | 2 | 3 | 5 | 10 | 15 | 20 | 25 | 30 |
|---|---|---|---|---|---|---|---|---|---|
| FY | 2027 | 2028 | 2029 | 2031 | 2036 | 2041 | 2046 | 2051 | 2056 |
| Prob-weighted (CHF) | 662 | 740 | 818 | 964 | 1,136 | 1,543 | 1,996 | 2,448 | 2,840 |
| Base | 674 | 765 | 854 | 1,019 | 1,187 | 1,576 | 1,994 | 2,400 | 2,746 |
| Severe bear | 574 | 557 | 533 | 468 | 206 | 222 | 237 | 250 | 261 |

**Base-case sensitivity to the year-10 exit multiple:**

| Exit EV/owner FCF | 20x | **25x (model)** | 30x | 35x | 40x |
|---|---|---|---|---|---|
| Base 10-yr price (CHF) | 945 | 1,187 | 1,429 | 1,671 | 1,913 |
| Base 10-yr total return (approx.) | 6.4% | 8.5% | 10.4% | 12.0% | 13.4% |

The total returns in this table are approximate: they add undiscounted dividends to the year-10 price, so they differ slightly from the scenario table's IRR. At a CHF 600 entry (≈ Oct 15) the base return falls to ~8.3%.

**Interpretation:**
- **The exit multiple is the swing factor.** Lonza traded at 14–46x EV/EBITDA over the last decade. A 30x owner-FCF exit equals ~16x EV/EBITDA at a 19% FCF margin and ~38% EBITDA margin, which is not demanding for a scarce-capacity CDMO.
- **The bull and bear spread is the widest of the three companies** because operating leverage *and* capex intensity both move with demand.

**Currency for a USD-based investor.** Every figure above is in CHF. Over long periods the CHF has tended to appreciate against the USD, roughly in line with the interest-rate gap. If that continues, a 6.7% CHF return could translate to ~8–9% in USD, unhedged. That is an assumption, not a forecast, and it adds FX volatility.

### Fair value and sizing

| Measure | Value |
|---|---|
| Probability-weighted 10-yr price + dividends, discounted | **CHF 489 (10%) / 536 (9%) / 588 (8%)** |
| Kelly (10-yr vs CHF 0.6% risk-free) | Unbounded (hits the 100% cap); not meaningful |
| **Size actually used** | Target **2–4% of the portfolio** at full weight. Smaller than Veeva because of capex/cycle risk, single-country listing and FX |

## 4. Catalysts (dated)

| Date | Event | What to watch |
|---|---|---|
| By end-2026 | CHI sale closes (CHF 1.7bn upfront), then the CHF 500m buyback | Closing; buyback pace |
| ~late Jan 2027 (est.; FY2025 results were 28 Jan 2026) | FY2026 results | Delivery on 11–12% CER and 33–34% margin; FY2026 FCF; 2027 capex (part slipped from 2026); first numbers on the new mid-term framework |
| 2026–2028 | Visp large-scale mammalian (commercial since H1 2026); Visp payload-linker and Ibex bioconjugation suites (~2028) | Utilisation and contract wins |
| 2028 → early 2030s | Vacaville ramp from ~CHF 0.6bn to up to CHF 2bn | Signed customer volumes |
| Dec 2026 onward | BIOSECURE implementation lists | Any WuXi designation, which would shift demand to Lonza |
| From 29 Sep 2026 | US pharma tariffs (10–100%) | Impact on Swiss-made supply. Lonza has not quantified it; it has US sites (Vacaville, Portsmouth) |

## 5. Position-building plan (CHF)

| Tranche | Condition |
|---|---|
| 1 (25%) | **≤ CHF 590** (≈ the 8% CHF hurdle fair value), only after the CHI sale closes, to confirm the pro-forma balance sheet |
| 2 (25%) | After FY2026 results (Jan 2027) if CER growth ≥ 10% and the margin ≥ 33%, at ≤ CHF 560 |
| 3 (25%) | ≤ CHF 535 (9% hurdle) |
| 4 (25%) | ≤ CHF 490 (10% hurdle). The 52-week low was CHF 454.60 (reported range 454.60–597.80), so this is reachable |

## 6. Exit triggers (any one)

1. CER sales growth below 8% for two consecutive half-years outside a disclosed one-off.
2. CORE EBITDA margin below 30% for a full year, or capex above 20% of sales beyond 2027 without matching contract announcements.
3. Net debt / CORE EBITDA above 2.5x, or a large debt-funded acquisition.
4. **Ethics gate:** new environmental contamination findings at Visp/Gamsenried beyond the existing remediation plan, or serious worker-safety or GMP enforcement action.

## 7. Ethics and governance record

- **What it does:** it manufactures medicines (biologics, ADCs, peptides, cell and gene therapies) for third parties. It has no drug-pricing role, but it is indirectly exposed to pharma pricing pressure.
- **Environmental legacy:** historical **mercury contamination** around Visp and the Gamsenried landfill means a decades-long remediation; the slurry wall is scheduled to start end-2026 or early 2027. Reported quantities removed conflict (3.5 t vs "35 Tonnen"), so verify. This is the main ESG flag. The current position is remediation, not new harm.
- **Governance:**
  - **Management turnover:** CEO turnover was high. Pierre-Alain Ruffieux left abruptly in Sep 2023, and Albert Baehny served as interim CEO three times.
  - **Current leadership:** CEO **Dr. Wolfgang Wienand** (from Siegfried; appointed Apr 2024). CFO Philippe Deecke. Chair Jean-Marc Huët (re-elected May 2026).
  - **Board refresh:** three new directors joined at the 2026 AGM.
- **Not researched:** worker-safety statistics, GMP inspection history (FDA 483s), shareholder structure.

## 8. Estimates, proxies and limitations

- **Primary documents not read.** All data comes from search extracts of Lonza releases. Conflicts remain on FY2022–23 capex, FY2023 FCF and the price (580.6 vs 585.0 vs 585.40).
- **Estimated inputs:**
  - June-2026 net debt
  - D&A (8.5% of sales)
  - working capital
  - share-based payments (CHF 50m)
  - the CHI 40% stake (CHF 0.5bn)
  - the share count (69.87m)
- **Not found:** lease liabilities, hybrids and pensions, so EV may be understated.
- **Basis breaks:** FY2021–24 include CHI and FY2025 onward exclude it, so the multi-year table is not like-for-like.
- **Assumptions held constant:** net debt is held flat after the CHI pro forma, and the dividend payout of owner FCF stays at 50%.
- **Not modelled:** M&A, FX, and a capex super-cycle beyond the scenario margins.
- **Analyst assumptions:** scenario probabilities, growth fades, margins and exit multiples. The CMD's "high-thirties" margin and "mid-to-high-teens" capex are inputs to the base case. The base case assumes capex intensity *falls below* that range after the mid-term, which management has not guided.
- **Sell-side reference** (not used in the model): consensus target ~CHF 670–690 (~23 analysts, pre-CMD), Morgan Stanley CHF 675, Jefferies CHF 781–798 (conflict), Stifel CHF 650, ZKB fair value CHF 766, Goldman Sachs CHF 680 ([ad-hoc-news](https://www.ad-hoc-news.de/boerse/news/corporate-news/goldman-sachs-bestaetigt-680-00-chf-fuer-die-lonza-group-aktie/70314482)). These sit above my CHF 489–588 because they typically use lower CHF discount rates and higher exit multiples.

*Research and analysis, not personalized financial advice.*
