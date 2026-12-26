# DECK sources (Deckers Outdoor Corporation: HOKA, UGG, Teva), collected 2026-12-26

Market date 2026-12-25 (Christmas, market closed); last session 2026-12-24 (half day). Every number carries its source. Estimates are labelled. Research only, not advice.

## Filings since the 10-K (every one listed)
| Filed | Form | What |
|---|---|---|
| 2026-05-21 | 8-K earnings | FY2026 results |
| 2026-05-22 | 10-K FY2026 | [0001628280-26-037664](https://www.sec.gov/Archives/edgar/data/910521/000162828026037664/deck-20260331.htm) |
| 2026-07-23 | 8-K earnings | Q1 FY2027 results |
| 2026-07-24 | DEF 14A | proxy (not read this run) |
| 2026-07-30 | 10-Q Q1 FY2027 | [0000910521-26-000022](https://www.sec.gov/Archives/edgar/data/910521/000091052126000022/deck-20260630.htm) |
| 2026-08-31 | 8-K 1.01/2.03 | First Amendment to the Citibank credit agreement: $500M unsecured revolver to 2031-08-27, undrawn (10-Q debt note) |
| 2026-09-15 | 8-K 5.07 | annual meeting votes |
| 2026-10-22 | 8-K earnings | Q2 FY2027 results and outlook, [0000910521-26-000028](https://www.sec.gov/Archives/edgar/data/910521/000091052126000028/deckex991pressrelease-9302.htm) (Issuer-published) |
| 2026-10-29 | 10-Q Q2 FY2027 | [0001628280-26-068116](https://www.sec.gov/Archives/edgar/data/910521/000162828026068116/deck-20260930.htm) |
No covered-name filing since (MetricDuck `list_recent_filings`, 2026-12-26).

## Price history (MetricDuck `get_stock_price` 2024-12-02..2026-12-24, IEX closes)
- Close **$76.37** on 2026-12-24 (Massive `/v2/aggs/ticker/DECK/prev` and grouped bar; MetricDuck/IEX $76.325). Day value traded $131.5M (`watchlist/prices/2026-12-24.csv`).
- High $222.84 (2025-01-30) → low **$73.00 (2026-12-15)**: **-67.2%**, still at the low. Steps down on results days: 2025-01-31 -20% (Q3 FY2025), 2025-05-23 -20% (FY2025, no FY2026 guidance on tariffs), 2025-10-24 -15% (Q2 FY2026), 2026-10-23 -5% (Q2 FY2027 revenue guide cut); rally +19% on 2026-01-30 (Q3 FY2026). Causes on those days are inferred from the results dates (not read one by one).

## Inputs (filed figures, $M)
| Item | Value | Source |
|---|---|---|
| Shares outstanding | 133.479987M at 2026-10-08 | 10-Q Q2 FY2027 cover (MetricDuck `get_stock_price` shares field); 133.667M at 2026-09-30 balance sheet |
| Market value | $10,193.9M = 133.479987 × 76.37 | computed |
| Cash | $1,209.722M at 2026-09-30 (seasonal low: $1,907.2M at 2026-03-31, $2,086.7M at 2025-12-31) | 10-Q balance sheet |
| Debt | $0; $500M revolver undrawn ($0.588M letters of credit) | 10-Q debt note; release: "no outstanding borrowings" |
| Net cash | **$1,209.722M** (operating leases left out, as for other names) | computed |
| Enterprise value | $8,984.2M = 10,193.9 − 1,209.7 | computed |
| Goodwill + intangibles | $13.99M + $15.63M | 10-Q |
| Revenue TTM to 2026-09-30 | **$5,577.003M** = 1,957.549 (Q3 FY26) + 1,119.369 (Q4 FY26) + 1,019.531 (Q1 FY27) + 1,480.554 (Q2 FY27) | MetricDuck quarterly raw_data (10-Qs, 10-K) |
| Operating cash flow TTM | 1,128.460 = 1,041.880 + 95.842 + 47.904 − 57.166 | same |
| Capex TTM | 75.867 = 21.609 + 17.082 + 15.222 + 21.954 | same |
| Stock pay TTM | 46.051 = 11.812 + 13.132 + 10.741 + 10.366 | same |
| Dividends | none | cash flow statements |
| Buybacks | FY2026 $1,075.1M; 1H FY2027 $637.5M (6.5M shares at $98.77); $4.4bn authorization left | 10-K; Q2 release |

Annual history (10-Ks; MetricDuck annual raw_data):
| FY (to March) | Revenue | Op margin | FCF (OCF − capex) | Stock pay | FCF after stock pay | margin |
|---|---|---|---|---|---|---|
| FY2022 | 3,150.3 | 17.9% | 121.3 | 26.8 | 94.5 | 3.0% (inventory build −228.6) |
| FY2023 | 3,627.3 | 18.0% | 456.4 | 26.9 | 429.5 | 11.8% |
| FY2024 | 4,287.8 | 21.6% | 943.8 | 37.3 | 906.5 | 21.1% |
| FY2025 | 4,985.6 | 23.6% | 958.4 | 37.9 | 920.4 | 18.5% |
| FY2026 | 5,472.3 | 23.1% | 1,097.3 | 44.8 | 1,052.5 | 19.2% |
5-year average FCF-after-stock-pay margin 14.7% (FY2022-FY2026); 3-year 19.6%.

## fcf0 (ESTIMATE, trailing 12 months to 2026-09-30)
- FCF 1,128.460 − 75.867 = 1,052.593; less stock pay 46.051 = **1,006.542** (18.05% of revenue).
- Less the IEEPA tariff net refund received in Q2 FY2027, a one-off reversal of tariffs paid earlier: ($46.0M in cost of sales + $3.0M interest) × (1 − 23% guided tax rate) = **37.730** (Q2 release footnote 1). A further ~$41.9M arrived in Q3 FY2027 (refunds to 2026-10-08 total $87.9M + $4.7M interest, footnote 2): outside the TTM, not counted anywhere.
- Less after-tax interest on net cash: 1,209.722 × 4.0% × 0.77 = **37.259** (4.0% yield an ESTIMATE; average cash through the year is higher, so this understates the interest actually earned).
- **fcf0 = 1,006.542 − 37.730 − 37.259 = 931.553** (16.70% of TTM revenue). EV / fcf0 = **9.64x**; EV / FCF after stock pay 8.93x.
- Working capital: Q2 FY2027 receivables rose $312.4M vs $179.0M a year earlier (wholesale timing, EMEA logistics disruption named on the call); the TTM therefore carries a heavier build than usual. Not normalised (conservative).
- Tariffs: FY2026 and TTM margins already bear the tariffs paid; what replaces the IEEPA tariffs is not known; no adjustment.

## Guidance and trend (Q2 FY2027 release and call, 2026-10-22, Issuer-published)
- Q2: revenue +3.5% (constant currency +2.8%); HOKA +6.8% to $677.2M; UGG +3.5% to $786.4M; DTC −1.8%, DTC comparable −6.4%; domestic −0.4%, international +9.0%. Gross margin 60.5% incl. ~310 bp from refunds; operating margin 23.2% excluding refunds vs 22.8%.
- FY2027 (to March 2027): revenue $5.700-5.725bn (+4.2% to +4.6% on FY2026 $5,472.3M); HOKA high-single-digit, UGG low-single-digit; gross margin ~58.5% incl. ~150 bp refunds; operating margin ~23% incl. refunds (~21.5% underlying, ESTIMATE); tax ~23%; EPS $7.80-7.95 incl. ~$0.52 refunds; assumes $1.0bn buybacks.
- Management (a claim, not a fact): US athletic footwear "highly promotional"; consumers seeking discounts; HOKA calendar-2026 franchise updates "did not resonate as well"; Bondi 10 (January) and Mach Pro (April) launches.

## Peers (MetricDuck `compare_companies`, at the 2026-12-24 close; headline FCF before stock pay)
| | DECK | NKE | CROX | SHOO |
|---|---|---|---|---|
| FCF yield | 10.33% | 4.26% | 11.59% | 9.26% |
| Price / FCF (1 / yield) | 9.7x | 23.5x | 8.6x | 10.8x |
| EV/EBITDA | 6.47x | 10.86x | 7.58x | 8.22x |
| P/E | 9.61x | 15.98x | 9.79x | 12.62x |
| Op margin (TTM) | 23.59% | 8.19% | 22.55% | 8.70% |
| ROIC | 37.27% | 13.35% | 27.26% | 13.40% |
ONON and BIRK (foreign filers) returned no valuation rows. DECK's own history: at the $222.84 high the market value was ~$34bn, ~37x FY2025 FCF after stock pay (ESTIMATE: 152.7M diluted shares × $222.84 / 920.4).

## Beta (measured)
104 weekly returns DECK vs SPY, 2024-12-22..2026-12-21 (Massive `/v2/aggs/ticker/{T}/range/1/week`, adjusted): **raw beta 1.24**. Model uses **1.15** (Blume 0.67 × 1.24 + 0.33 = 1.16, rounded; ESTIMATE, the KLIC/DUOL method). Cost of equity 5.06% + 1.15 × 5.0% = **10.81%**.

## Build sheet (judgment; inputs fixed in `model.json` before the first run)
| Scenario | Chance | Revenue growth y1 / y3 | FCF margin y3 | EV/FCF y3 | Share change a year | Arithmetic and reason |
|---|---|---|---|---|---|---|
| Bad | 25% | −4% / −6% | 11% | 8x | −3% | UGG's fashion cycle turns (it did in FY2009-FY2012 and FY2015-FY2017, not measured here: ESTIMATE from memory of the brand's history, unsourced) and HOKA loses share in a promotional US market; revenue falls to ~4,780 by year 3 (5,577 × 0.96 × 0.95 × 0.94). Margin back to FY2023's 11.8% level as discounting and deleverage hit. 8x is CROX's multiple today, below DECK's 9.6x. Hand check below |
| Weak | 30% | +3% / +2% | 14% | 10x | −5% | Growth at the low end of today's trend (Q2 +3.5%, DTC comps −6.4%); margin slips ~1 pt a year from 16.7% as tariffs and marketing spend are not offset; multiple near today's |
| Expected | 33% | +4.5% / +5% | 16% | 12x | −6% | Year 1 at the FY2027 guide (+4.4%); HOKA high-single digits, UGG low; margin a little below fcf0's 16.7% (tariff cost, no further refunds); buybacks near the $1.0bn guide (~10% of today's market value; the engine charges them at the modelled price, so −6% a year is net of a rising price). 12x is between today's 9.6x and SHOO's 10.8x / NKE's 23.5x, for a 23% operating margin, 37% ROIC and net cash |
| Strong | 12% | +7% / +8% | 18% | 15x | −5% | HOKA launches (Bondi 10, Mach Pro) restore double-digit HOKA growth and international keeps +9%; margin back toward FY2025-FY2026 (18.5-19.2%); multiple still far below the 2025 high (~37x) |
- **Multiples (judgment):** EV / FCF after stock pay, the fcf0 basis (rule 22). Peer multiples above are headline (before stock pay): DECK's own stock pay is only 0.8% of revenue, so the basis gap is small (9.64x vs 8.93x).
- **Chances (judgment):** Bad 25% because revenue growth has slowed three quarters running and the stock has fallen 67% to its low without a bottom yet; Strong only 12%.
- **Cost of equity:** beta 1.15 (measured), 10.81%. No premium.
- **Hand check (Bad, year 3):** revenue ≈ 4,781; × 11% = 526 FCF; × 8 = 4,208 EV; + net cash 1,210 + ~3 years of kept FCF less buybacks (ESTIMATE ~+$700M) ≈ 6,100 equity / ~121.8M shares ≈ $50; discounted 1.1081³ = 1.361 → ≈ $37 today, −52% from $76.37. The stock's real fall from its high was −67% (already taken); the Bad case asks for a further −52% from the low.

## Eligibility and ethics (2026-12-26)
Not in `universe.never`: footwear and apparel; no gambling, lending, tobacco or weapons. Searches (web, one regulator per search; rules 24, 41):
| Search | Result |
|---|---|
| SEC: "Deckers Outdoor SEC enforcement action settlement" | None found (only Deckers' own IP suits and its routine filings) |
| FTC: "Deckers Brands FTC complaint order deceptive" | None found (a 2007 fur-rule comment letter by Deckers; BBB consumer complaints, not findings; an FTC "Made in USA" complaint against a different company) |
| State AGs: "Deckers Outdoor attorney general settlement" | None found from an AG; California Prop 65 private-enforcer notices (2019-2021, phthalates/reformulation) posted by the AG's office: private actions, chemical-warning law, not deception findings, and the settlements are 2023 or older |
| CFPB: "Deckers UGG HOKA CFPB consumer financial protection bureau action" | None found; a private antitrust suit by Last Brand (Quince) over Deckers' trade-dress litigation (2026, an allegation, not a finding) |
| Legal proceedings (10-Q Q2 FY2027 Item 1) | IP enforcement suits and ordinary-course claims; none expected to be material |
**Conclusion:** no regulator finding of deceptive practice in the last 3 years. No `hold_reason`. Limits: one search per regulator; foreign regulators (EU, China) not searched because the legal note names none.

## Next event
- Q3 FY2027 results, **~2027-01-28 (est.)**: Q3 FY2026 results 8-K was 2026-01-29 (MetricDuck `list_filings`). Re-value then.

## Levers tested after the first run (rule 69; model unchanged)
Card: **44%** at correlation 0.6; 38% at 0 and 48% at 1: the verdict holds. Each lever alone, `python3 -m engine` on a scratch copy of `model.json`:
| Lever | Median fair value | Chance worth more than $76.37 |
|---|---|---|
| Model as filed | $72.46 | 44% |
| Every year-3 multiple -20% | $61.96 | 28% |
| Every year-3 multiple +20% | $83.05 | 58% |
| Every year-3 margin -2 pts | $63.78 | 32% |
| Every year-3 margin +2 pts | $81.21 | 56% |
| Beta 1.0 (cost of equity 10.06%) | $73.95 | 46% |
| Beta 1.24 (raw) | $71.59 | 43% |
| Bad 15%, Expected 43% | $79.46 | 55% |
| Bad 35%, Expected 23% | $65.48 | 35% |
| All generous at once: multiples +20%, margins +2 pts, beta 1.0 | $95.23 | 71% |
No single lever, and not all generous levers together, reaches UNDERVALUED (75%); none reaches OVERVALUED (25%). The year-3 multiple drives fair value most (rank correlation +0.87), then the year-3 margin (+0.86). The weakest input is the Bad-case chance and depth: whether the brand slowdown is a cycle (UGG has had them; the history is not sourced here) or a pause. The stock at ~9.6x EV / FCF after stock pay prices roughly the Weak case.

## Changes after the first run
None.
