# Which stocks top INTU in the Foundation Buy zone? (2026-10-16)

*Prices: 2026-10-15 end-of-day closes (MetricDuck). Fundamentals: latest 10-Q/10-K via MetricDuck SEC XBRL. Model: `python3 models/intu_challengers.py screens/intu-challengers-2026-10-16/results.csv`.*

## Answer
**One stock clears every test: Adobe (ADBE).** No other name in the software, semis, cloud or frontier-tech universe beats INTU on this repo's method.

| | INTU | **ADBE** |
|---|---|---|
| Price (2026-10-15) | $330.17 | **$251.67** |
| EV / owner FCF (after stock comp) | 16.7x | **11.6x** |
| Owner-FCF yield | 5.97% | **8.60%** |
| 10-yr owner-FCF growth the price implies (10% hurdle) | 4.8% | **−0.2%** |
| Probability-weighted **geometric** 10-yr return (the ranking metric) | 8.3% | **10.4%** |
| Severe-bear 10-yr return | −7.0%/yr | **−3.6%/yr** |
| Base-case fair value, 10% / 9% hurdle | $427 / $503 | $418 / $492 |
| Price / 10%-hurdle fair value | 0.77 | **0.60** |
| Add up to (expected return ≥ 10%) | $359 | $330 |
| ROIC (TTM) | 17% | 41% |
| Net debt | $0.47B | $0.72B |

ADBE beats INTU on the ranking metric *and* on downside, and it does so in every stress test below, including ones that are harsher on Adobe than on Intuit. It stops beating INTU above roughly **$305** a share.

**INTU's own bar has moved.** INTU closed at $330.17 on 2026-10-15, up 9% from the memo's $302.75. Its expected return fell from 9.3% to **8.3%** geometric, and it now sits above its $310 tranche-1 level (still inside the ≤ $359 add zone).

*Research and analysis, not personalized financial advice.*

---

## 1. What "tops INTU in the Foundation Buy zone" means here
A challenger has to pass three tests, all taken from `docs/methodology.md` and `.claude/skills/foundation-30y-projection/references/method.md`:
1. **Buy zone:** the price is at or below the 10%-hurdle base fair value (the FOUNDATION BUY rule, method.md §6).
2. **Beats INTU on the ranking metric:** a higher probability-weighted geometric 10-year return (methodology §3.5), in *both* tests below.
3. **No worse downside:** a severe-bear 10-year loss no worse than INTU's (tie-breaker in §3.5).

**One engine for every name.** Each company runs through `models/intu_model.py`'s exact mechanics:
- owner FCF = FCF − stock comp;
- a fading growth path;
- a multiple glide from today's EV/owner FCF to a common exit multiple (10x / 12x / 16.7x / 22x);
- a fixed buyback rate and constant net debt.

This matters because the other memos in `memos/` use different exit multiples (VEEV base 26x, DECK base 11x), so their headline returns can't be compared with INTU's.

**Universe:** `CLAUDE.md` coverage (software, semis, cloud, frontier tech), with the user's exclusions (retail, consumer goods, legacy industrials, pharma, conglomerates).

## 2. The funnel
1. **MetricDuck screens** (TECH + COMM; pre-SBC FCF yield ≥ 4%; ROIC ≥ 12–15% or gross margin ≥ 45–50%; revenue growth ≥ 7–8%; market cap ≥ $3–10B) returned **50+ names**.
2. **Excluded before modelling:**
   - Memory at a cycle peak: MU, SNDK (same call as the 2026-10-12 screen).
   - Gambling, consumer lending or too much debt: LVS, SEZL, GEN.
   - Telecom outside the universe: TMUS.
   - Hardware or devices with low margins: HPQ, LOGI.
   - Takeover price caps the upside: PTC (Schneider, $205 cash).
   - Already underwritten below INTU: ADSK, PCTY, DUOL.
   - Owner-FCF yield under 4% at today's price, so they can't reach INTU's return without heroic growth: the book's mega-caps (MSFT 1.4%, META 1.1%, NVDA 2.2%, AAPL, GOOGL, AMD, TSLA; see `portfolio/fcf-dca-strategy-2026-10-13.md`) and QCOM (about 4.0% using an *estimated* ~$2.5B stock comp; revenue +1.9% TTM; China about 46% of FY25 sales).
3. **Modelled:** 11 names, INTU included.

### Test 1: valuation only (every name gets INTU's own growth paths, buyback rates and probabilities)
| Ticker | Price | EV/owner FCF | Owner-FCF yield | Implied growth | Geometric return | Severe bear | Result |
|---|---|---|---|---|---|---|---|
| **ADBE** | $251.67 | 11.6x | 8.60% | −0.2% | **12.4%** | −3.5% | Pass |
| GDDY | $107.29 | 13.1x | 7.65% | 1.4% | 11.8% | −6.1% | Pass |
| TTD | $13.13 | 11.4x | 8.79% | −0.5% | 11.1% | −2.1% | Pass |
| CART | $51.13 | 14.2x | 7.04% | 2.5% | 9.8% | −4.8% | Pass |
| **INTU** | $330.17 | 16.7x | 5.97% | 4.8% | **8.3%** | −7.0% | Bar |
| CRM | $246.74 | 20.1x | 4.97% | 7.2% | 6.4% | −11.1% | Fail |
| DOCU | $77.52 | 23.2x | 4.30% | 9.2% | 4.8% | −9.0% | Fail |
| PAYC | $252.87 | 24.5x | 4.08% | 9.9% | 4.2% | −11.8% | Fail |
| IBM | $234.12 | 23.5x | 4.25% | 9.3% | 4.1% | −17.8% | Fail |
| EBAY | $122.91 | 33.1x | 3.02% | 13.9% | 0.7% | −15.9% | Fail |
| NTNX | $69.98 | 37.1x | 2.69% | 15.5% | 0.4% | −12.4% | Fail |

### Test 2: company-specific growth paths (survivors, plus CRM as a check)
Names with more AI or competitive risk than INTU get heavier bear weights: 15/25/40/20 instead of INTU's 10/20/45/25.

| Ticker | Geometric | Arithmetic | Severe bear | Bear | Base | Bull | FV 10% / 9% | Price / FV10 | Verdict |
|---|---|---|---|---|---|---|---|---|---|
| **ADBE** | **10.4%** | 13.0% | **−3.6%** | +4.5% | +15.0% | +20.4% | $418 / $492 | 0.60 | **Tops INTU** |
| INTU (bar) | 8.3% | 10.9% | −7.0% | −0.8% | +11.3% | +17.7% | $427 / $503 | 0.77 | — |
| GDDY | 8.3% | 11.4% | −6.6% | +2.0% | +13.1% | +19.5% | $147 / $176 | 0.73 | Ties at best; does not top |
| CART | 8.2% | 11.0% | −5.6% | +2.3% | +12.6% | +18.9% | $76 / $89 | 0.67 | Below; also excluded (see below) |
| TTD | 7.7% | 10.2% | −4.0% | +1.7% | +11.2% | +18.5% | $19 / $21 | 0.69 | Below |
| CRM | 5.9% | 8.6% | −11.1% | −2.2% | +8.8% | +15.4% | $256 / $307 | 0.96 | Below |

**Why the near-misses don't top INTU:**
- **GDDY:** 8.3% is a tie, not a win. That figure strips its FY25 deferred-tax benefit ($158M, the same treatment INTU's memo gave its $1.28B deferred-tax swing); keeping it gives 9.8%.
  - Revenue guide is decelerating to about +5% (Q3 midpoint); Core Platform +4%.
  - Net debt $2.6B, about 1.2x EBITDA, and negative book equity.
  - FTC final order (May 2025) over misleading security claims, in force for 20 years.
- **CART (Instacart):** a consumer grocery-delivery marketplace, outside your tech mandate.
  - It settled FTC deceptive-practice claims for $60M in Dec 2025 (denies wrongdoing), and a pricing-tool inquiry is still open.
  - Even with both set aside, it is below INTU.
- **TTD:** revenue growth fell from +11.8% (Q1: $688.9M vs $616.0M) to **+3.0%** in Q2 2026 ($715.1M vs $694.0M).
  - The stock is down 72% in a year and stock comp takes 52% of FCF.
  - It only wins in Test 1, which assumes INTU-quality growth it isn't delivering.

## 3. Adobe: why it holds up
**Audited figures** ([10-Q Q3 FY26](https://www.sec.gov/Archives/edgar/data/796343/000079634326000156/0000796343-26-000156-index.htm), [10-K FY25](https://www.sec.gov/Archives/edgar/data/796343/000079634326000003/0000796343-26-000003-index.htm)):

| $B | FY2023 | FY2024 | FY2025 | TTM Aug-26 |
|---|---|---|---|---|
| Revenue | 19.41 | 21.51 | 23.77 | 25.97 (+12.0%) |
| Operating margin (GAAP) | 34.3% | 31.3% | 36.6% | 35.7% |
| FCF | 6.94 | 7.87 | 9.85 | 10.59 |
| Stock comp | 1.72 | 1.83 | 1.94 | 2.07 |
| **Owner FCF** | 5.22 | 6.04 | 7.91 | **8.52** |
| Diluted shares (M) | 459.1 | 450.0 | 427.0 | 391 (period-end, Aug-26) |

- **Balance sheet (2026-08-28):** debt $6.36B, cash and short-term investments $5.64B, so net debt is $0.72B. Interest coverage 36x. Current ratio 0.77, which is normal for deferred-revenue software.
- **Capital returns:** $9.29B of buybacks in the TTM; the share count fell 6.9% YoY.
- **Guidance (FY26, raised at Q3):** revenue $26.58–26.63B (about +12%); ending ARR $27.5B, +11.2%; AI-first ARR above $650M, up more than 150% (company release, single-source via press).
- **What the price says:** at 11.6x owner FCF the market is pricing owner FCF that **shrinks slightly for a decade**, against +12% revenue growth and +8% owner-FCF growth TTM vs FY25. Adobe's 5-year median EV/FCF was 25x.

**Company-specific scenarios** (owner-FCF growth years 1→10; share change per year; probability):
- **Severe bear, −4%→−4%, −2.0%, 15%:** generative AI (Canva, Figma and model-native tools) commoditises creative seats.
- **Bear, +1%, −3.0%, 25%:** seat erosion offsets pricing.
- **Base, +8%→+5%, −4.0%, 40%:** guide delivered and growth fades. Owner FCF grows more slowly than INTU's base (10%→6%).
- **Bull, +11%→+7%, −3.5%, 20%:** AI monetises across the creative and document-cloud base.

**Stress tests: ADBE still wins each one when INTU gets the same treatment.**

| Test | ADBE geometric | INTU geometric |
|---|---|---|
| Company-specific (above) | 10.4% | 8.3% |
| ADBE paths with INTU's lighter probabilities | 12.2% | 8.3% |
| Harsh AI case (severe bear −6%/yr at 20%, bear 0% at 30%, base and bull trimmed) | 7.3% | **3.1%** |
| No buybacks at all | 6.7% | 5.5% |
| ADBE price at which it merely ties INTU | ~$305 | — |

**Probability-weighted price path** (company-specific; full detail from the model):

| | Y1 | Y2 | Y3 | Y5 | Y10 | Y15 | Y20 | Y25 | Y30 |
|---|---|---|---|---|---|---|---|---|---|
| Severe bear | $243 | $235 | $226 | $211 | $175 | $147 | $129 | $119 | $115 |
| Bear | $263 | $275 | $287 | $313 | $389 | $429 | $484 | $559 | $659 |
| Base | $296 | $346 | $402 | $536 | $1,022 | $1,388 | $1,839 | $2,376 | $2,994 |
| Bull | $316 | $392 | $481 | $707 | $1,617 | $2,300 | $3,113 | $4,007 | $4,901 |
| Probability-weighted | $284 | $320 | $363 | $466 | $856 | $1,145 | $1,498 | $1,909 | $2,360 |

**Price discipline (same rules as INTU):**

| Price | Action |
|---|---|
| ≤ $330 | Add (10% probability-weighted expected return) |
| $330–478 | Hold |
| > $478 | Trim (expected return ≤ 6%) |

**Sizing:** the severe-bear 10-year loss is about 31%, so a 7% position costs about 2.1% of the portfolio in that case (INTU's equivalent is 3.6%).

## 4. Ethics and governance: read before acting
- **ADBE, DOJ/FTC subscription case:** on 2026-03-13 the DOJ filed a proposed order settling ROSCA claims about hidden early-termination fees and hard cancellation.
  - Terms: a $75M civil penalty plus $75M in free services; Adobe admits no wrongdoing.
  - Sources: [CG Channel](https://www.cgchannel.com/2026/03/adobe-to-pay-75-million-to-settle-us-subscription-terms-lawsuit/), [Compliance Week](https://www.complianceweek.com/technology/adobe-agrees-to-150m-settlement-over-alleged-cancellation-fee-violations/).
  - Court entry of the order is **unverified** (one consumer site says 2026-04-10).
  - The UK CMA has opened an investigation into the same practice.
- **How this compares with INTU:** this is a *settlement without admission*, while INTU's was an adjudicated FTC *finding* (2024-01-22). But Adobe's is more recent and also concerns consumer deception.
  - Under `config/desk.yaml` ("a regulator finding of deceptive practice in the last three years excludes the name"), a consent settlement is arguably not a "finding". In spirit, though, it puts ADBE in the same bucket as INTU: **acceptable only if you accept INTU's record**.
  - If INTU's record is disqualifying for you, ADBE's should be too. In that case **no name in this universe tops INTU on an ethics-clean basis**, and GDDY (FTC security order) and CART (FTC settlement) fail as well.
- **ADBE, CEO succession:** Shantanu Narayen announced on 2026-03-12 that he will step down once a successor is named ([Business Wire](https://www.businesswire.com/news/home/20260312777904/en/Shantanu-Narayen-Announces-Decision-to-Transition-as-Adobes-CEO-Once-Successor-is-Named)). Whether a successor has been named was **not verified** this session.

## 5. Exit triggers if you buy ADBE (any one)
1. Ending ARR growth below 8% for 2 quarters, or Digital Media net-new ARR down YoY for 2 quarters.
2. Owner FCF (FCF − stock comp) below $7.0B in a fiscal year, or stock comp above 10% of revenue.
3. Net debt above 1.5x EBITDA, or the diluted share count rising YoY.

**Ethics gate:** any new regulator finding of deceptive consumer practice, or a breach of the ROSCA order, means an immediate exit.

**Next checkpoint:** Q4 FY26 results, about mid-December 2026 (estimated). Check the FY27 ARR guide.

## 6. Corrections and discrepancies found
- **INTU memo, internal inconsistency:** §1's table shows INTU at **10.6%** geometric, from the 3-scenario `finalists_comparison.py` (25/50/25, no severe bear). §3 shows **9.3%**, from the 4-scenario `intu_model.py`.
  - Both were at $302.75. The 4-scenario figure is the one comparable with this screen.
  - At today's price the 4-scenario figure is 8.3%.
- **MetricDuck's TTD summary** says Q2 revenue "decreased 3%", but its own filed figures ($715.1M vs $694.0M) show **+3.0%**. This report uses the filed figures.
- **Screen-level market caps** in MetricDuck's screener were stale (INTU shown at $84.8B). Every valuation here is recomputed from the 2026-10-15 close × period-end shares.

## 7. Estimates, proxies and limitations
- **Judgment inputs:** all growth paths, probabilities and buyback rates are judgment calls. Exit multiples are the repo's common set, applied identically.
- **Share counts:** period-end figures (ADBE 391M at 2026-08-28). Buybacks since then are ignored, which is slightly conservative for ADBE.
- **ADBE acquisition:** goodwill rose $1.17B and intangibles $0.56B in Q2 FY26 (an acquisition of about $1.7B). Its contribution to the +12% revenue growth was not separately verified, so organic growth may be about 1 point lower.
- **Interest:** no add-back for any name, matching INTU. GDDY and CRM, which carry more debt, are penalised slightly.
- **Web sources are single-source press reports**, and were not verified against the primary releases: Adobe's guidance and ARR, the ROSCA settlement and the CEO transition, the GDDY FTC order, and the CART settlement.
- **Not a full memo.** ADBE should get a full `foundation-30y-projection` memo before any tranche is placed. This report is the screen that justifies writing it.
