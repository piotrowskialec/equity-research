# Foundation Underwriting Memo: Deckers Brands (DECK)
*Pricing date: 2026-10-15 close **$86.58** (MetricDuck). Data through the Q1 FY2027 10-Q (quarter to 2026-06-30, filed 2026-07-30). Model: `python3 .claude/skills/foundation-30y-projection/scripts/projection.py models/configs/deck.json memos/deck-30y-projection.csv`.*

**Verdict: FOUNDATION BUY (small, staged).** Deckers is the top-ranked survivor of the bulletproof-balance-sheet screen (`reports/Bulletproof balance sheet screen.md`):
- **Balance sheet:** $1.13B net cash after leases, no funded debt.
- **Returns:** ROIC 34–36%.
- **Valuation:** about 10x EV/owner FCF.

At $86.58 the market is pricing a business whose owner FCF *shrinks* 2–6% a year for a decade (reverse DCF).

**Probability-weighted fair value: $94 at a 10% hurdle / $103 at 9%**, 8–19% above the price.
- **10-year expected return:** ~9.4% (geometric) to 10.9% (arithmetic) a year.
- **Severe bear:** −0.7% a year over 10 years.

The margin of safety is moderate, not large, and the verdict leans on two assumptions, shown in §3: buybacks and exit multiple.

*Research and analysis, not personalized financial advice.*

---

## 1. Why Deckers (comparison on the common screen score)

| Rank | Ticker | Gates | Score /100 | Why not #1 |
|---|---|---|---|---|
| **1** | **DECK** | ABCDE | **74** | — |
| 2 | PRDO | ABCDE | 72 | For-profit education: two False Claims Act suits (treble damages, unestimated) and Title IV dependence. Ethics flag (§7 of the report) |
| 3 | GNTX | ABCDE | 65 | Weak growth driver (Q2 sales −1%; growth partly acquired; auto cycle) |
| 4 | ITRN | ABCDE | 60 | Growth gate passed on one quarter; Israel risk; family related-party pay |
| 5 | MLI | ABCDE | 59 | Growth is the copper price; normalized EV/FCF 21x |

**Business:** two brands.
- **UGG:** $2.74B FY26, +8.2%.
- **HOKA:** $2.59B, +15.9%.
- Other brands: $146M, −33.9%.
- Non-US sales grew 26.8% while US sales were flat (+0.15%) in FY26 ([10-K FY26](https://www.sec.gov/Archives/edgar/data/910521/000162828026037664/0001628280-26-037664-index.htm)).

**Moat (narrow):**
- **Brand equity and pricing power:** gross margin rose from 50% in FY23 to 58% in FY26.
- **HOKA's running-shoe franchise.**
- **Capital-light outsourced manufacturing**, which yields 34–36% ROIC.

Brand moats in footwear are real but fragile, which is why the bear cases carry 40% probability.

## 2. Audited financials (SEC XBRL via MetricDuck)

| $M (FY ends Mar 31) | FY2022 | FY2023 | FY2024 | FY2025 | FY2026 | TTM Jun-26 |
|---|---|---|---|---|---|---|
| Revenue | 3,150 | 3,627 | 4,288 | 4,986 | 5,472 | 5,530 |
| Growth | — | +15.1% | +18.2% | +16.3% | +9.8% | +7.9% |
| Gross margin | 51.0% | 50.3% | 55.6% | 57.9% | 57.7% | 57.8% |
| Operating margin | 17.9% | 18.0% | 21.6% | 23.6% | 23.1% | 22.7% |
| FCF | 121 | 456 | 944 | 958 | 1,097 | 1,120 |
| SBC | 27 | 27 | 37 | 38 | 45 | ~47 (est.) |
| **Owner FCF** | 94 | 430 | 907 | 920 | 1,052 | **~1,073** |
| Buybacks | 357 | 297 | 415 | 567 | 1,075 | 1,230 |
| Diluted shares (M) | n.c.* | 160.1 | 156.3 | 152.7 | 145.8 | 136.7 (basic, 6/30/26) |

\*FY2022 is pre-split (6-for-1 split in 2024), so it is not comparable.

**Sources:** [10-K FY26](https://www.sec.gov/Archives/edgar/data/910521/000162828026037664/0001628280-26-037664-index.htm), [10-K FY25](https://www.sec.gov/Archives/edgar/data/910521/000091052125000017/0000910521-25-000017-index.htm), [10-K FY24](https://www.sec.gov/Archives/edgar/data/910521/000091052124000017/0000910521-24-000017-index.htm), [10-Q Q1 FY27](https://www.sec.gov/Archives/edgar/data/910521/000091052126000022/0000910521-26-000022-index.htm).

**Balance sheet at 2026-06-30 (independently reconciled, Phase 3b):**

| Item | Value |
|---|---|
| Cash | $1,602.6M |
| Funded debt | None (interest expense $2.5M in FY26) |
| Operating leases | $472.3M ($73.4M current + $399.0M non-current) |
| **Net cash after leases** | **$1,130.3M** |
| Current ratio | 2.75 |
| Goodwill + intangibles | $29.6M (1.3% of equity) |
| Inventory | $807.6M, **−4.9% YoY** (the Q1 seasonal build is smaller than last year) |

- **Controls:** no material weakness found (cluster read); no auditor-change 8-K since 2024-10.
- **Flag:** inventory turnover is falling during the seasonal build, and Q1 FY27 operating income fell 6%. Watch the Q2 inventory level.

## 3. Valuation

| Item | Value |
|---|---|
| Market cap ($86.58 × 136.2M, 10-Q cover count 7/16/26) | $11.79B |
| EV (net cash after leases) | **$10.71B** |
| EV / owner FCF (TTM $1.073B) | **10.0x** → 10.0% owner-FCF yield |
| P/E (TTM) | 12.2x (8-quarter median ~25.4x) |
| FY27 EPS guide (raised) | $7.35–7.50 → 11.7x forward |

**Reverse DCF** (implied 10-yr owner-FCF CAGR, 3% terminal growth):

| Discount rate | 8% | 9% | 10% | 11% |
|---|---|---|---|---|
| Implied CAGR | −6.3% | −4.2% | −2.3% | −0.6% |

**The price discounts a shrinking business.**

### Scenarios: 30-year YoY projection with multiple compression

Leases are treated as debt (conservative, since owner FCF is already after rent). The model includes no multiple expansion except in the bull case. Buybacks are set at ~5% of shares a year, about 60% of owner FCF at the modelled multiples. The rest is assumed not returned (conservative). Full path: [`memos/deck-30y-projection.csv`](deck-30y-projection.csv).

| Scenario | Prob. | Revenue growth (yr1 → yr10 → yr30) | Owner-FCF margin (yr10 / yr30) | EV/owner FCF (yr10 / yr30) | Shares/yr | Narrative |
|---|---|---|---|---|---|---|
| Severe bear | 15% | −2% → 1% → 1% | 13% / 12% | 8x / 7x | −5% | HOKA fades like past running brands; UGG cycles down; tariffs on Vietnam |
| Bear | 25% | 3% → 3% → 2.5% | 16% / 15% | 9x / 8x | −5% | US saturation; growth only international |
| **Base** | 40% | 8% → 5% → 3% | 18.5% / 18% | **11x / 10x** | −5% | HOKA international plus a steady UGG; slight margin give-back |
| Bull | 20% | 12% → 7% → 4% | 20% / 20% | 14x / 12x | −4% | HOKA becomes a #3 global performance brand |

| Scenario | Price FY2037 (yr 10) | 10-yr return/yr | Price FY2057 (yr 30) | 30-yr return/yr |
|---|---|---|---|---|
| Severe bear | $81 | −0.7% | $222 | 3.2% |
| Bear | $145 | 5.3% | $560 | 6.4% |
| **Base** | **$272** | **12.1%** | **$1,419** | **9.8%** |
| Bull | $434 | 17.5% | $2,379 | 11.7% |
| **Probability-weighted** | **$245** | 10.9% arith / **9.4% geometric** | **$1,222** | 9.2% |

**Probability-weighted price path:**

| Year | 1 | 2 | 3 | 5 | 10 | 15 | 20 | 25 | 30 |
|---|---|---|---|---|---|---|---|---|---|
| FY (Mar) | 2028 | 2029 | 2030 | 2032 | 2037 | 2042 | 2047 | 2052 | 2057 |
| Price | $96 | $106 | $118 | $145 | $245 | $378 | $573 | $847 | $1,222 |

### Assumption sensitivity: the verdict is not robust to everything

| Run | Base exit multiple | Buyback rate | Fair value (10% / 9%) |
|---|---|---|---|
| A. Multiple re-rates to 16x (base) | 16x | −3.5%/yr | $117 / $128 |
| **B. Final (used)** | **11x** | **−5%/yr** | **$94 / $103** |
| C. Harshest: no re-rate, weak buybacks | 11x | −3.5%/yr | $83 / $91 |

**Base 10-yr exit-multiple sensitivity (run B):** 8x → 8.8%/yr; 10x → 11.1%; 11x → 12.1%; 14x → 14.7%; 16x → 16.2%.

**Reading:** DECK is cheap if it simply keeps buying back stock at today's pace and the multiple does not fall further. In the harshest run it is fairly priced, not overpriced. That asymmetry is the margin of safety.

### Sizing
- Kelly is uncapped at these inputs, so it is not meaningful.
- **Target 3–4% of the portfolio**, smaller than a software compounder because consumer-brand moats can fade quickly.

## 4. Catalysts (dated)

| Date | Event | Watch |
|---|---|---|
| ~late Oct 2026 (company's usual timing; unconfirmed) | Q2 FY27 results | HOKA growth rate; UGG sell-through into holiday; inventory vs revenue; gross margin under tariffs |
| ~late Jan 2027 | Q3 FY27 (holiday quarter, ~40% of annual FCF) | The quarter that decides the FCF year |
| Ongoing | US tariff policy on Vietnam/Asia footwear | Gross-margin hit vs pricing power |

## 5. Position-building plan

| Tranche | Condition |
|---|---|
| 1 (40% of target) | **Changed 2026-10-16:** after the Q2 FY27 print (10/22/26). ≤ $95 if green, ≤ $90/$85 if amber, none if red. See `reports/Deckers third party report diligence.md` §Q2 scorecard |
| 2 (30%) | After Q2 FY27 results, if HOKA growth ≥ 10% and inventory growth ≤ revenue growth, at ≤ $95 |
| 3 (30%) | ≤ $78 (52-week intraday low $77.20 per LSEG), if the thesis is intact |

## 6. Exit triggers (any one)

1. HOKA revenue growth below 5% for two consecutive quarters (the brand-fade signal).
2. Gross margin below 52% for two consecutive quarters (excluding any one-off IEEPA tariff refund).
3. Inventory growth above revenue growth +10pp for two consecutive quarters, or the company takes on funded debt for buybacks.
4. **Ethics gate:** a credible finding of forced or child labour in the supplier base, or a regulator action on supply-chain labour.

## 7. Ethics and governance record

- **Business:** consumer footwear and apparel, with no excluded activity.
- **Supply chain:** manufacturing is outsourced to Asian contract factories (largely Vietnam), so labour standards are the main ESG exposure. Supplier audits were not researched this session; verify against Deckers' Creating Change report.
- **Governance:** buybacks rather than dividends. SBC is low (~0.8% of revenue), and the share count fell 8% YoY. No controlling shareholder or dual class found (not specifically researched).

## 8. Estimates, proxies and limitations

- **Estimates:**
  - TTM SBC (~$47M) is estimated.
  - The share count is basic (diluted ≈ +0.5M, immaterial).
  - Treating leases as debt is a conservative choice.
- **Buyback modelling:** the buyback rate is an assumption (§3); cash is held flat in the engine.
- **Data gaps:** customer concentration is "top-10 ≈ 23.7%, none >10%" from the cluster notes; I didn't re-verify it. The Q2 FY27 report date is unconfirmed.
- **Universe:** the screen covered US-listed $0.3–15B names. DECK sits outside the project's core tech coverage universe because the user asked for a full cross-sector screen.
