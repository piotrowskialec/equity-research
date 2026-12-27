# DHR sources (Danaher Corporation: life sciences, diagnostics, biotechnology tools), collected 2026-12-27

Market date 2026-12-25 (Christmas, market closed); last session 2026-12-24 (half day). Every number carries its source. Estimates are labelled. Research only, not advice.

## Filings read (MetricDuck `list_filings`, 1 year)
| Filed | Form | What |
|---|---|---|
| 2026-02-24 | 10-K FY2025 | [0000313616-26-000062](https://www.sec.gov/Archives/edgar/data/313616/000031361626000062/dhr-20251231.htm) |
| 2026-03-25 | DEF 14A | proxy (not read this run) |
| 2026-04-17 / 2026-04-29 / 2026-06-03 | 8-K 1.01 / 2.03 | financing for the Masimo deal (not read one by one) |
| 2026-04-21 | 10-Q Q1 2026 | [0000313616-26-000107](https://www.sec.gov/Archives/edgar/data/313616/000031361626000107/dhr-20260327.htm) |
| 2026-07-21 | 10-Q Q2 2026 | [0000313616-26-000161](https://www.sec.gov/Archives/edgar/data/313616/000031361626000161/dhr-20260626.htm) |
| 2026-08-03 / 2026-10-13 | 8-K 5.02 | CEO transition (Julie Sawyer Montgomery named CEO; not read in detail) |
| 2026-10-21 | 8-K earnings | Q3 2026 results and outlook, [0000313616-26-000201](https://www.sec.gov/Archives/edgar/data/313616/000031361626000201/dhr-20261021xex991.htm) (Issuer-published) |
| 2026-10-21 | 10-Q Q3 2026 | [0000313616-26-000199](https://www.sec.gov/Archives/edgar/data/313616/000031361626000199/dhr-20260925.htm) |
No covered-name filing since 2026-12-24 (MetricDuck `list_recent_filings`, 2026-12-27; newest filing in the feed accepted 2026-12-23).

## Price history
- Close **$239.49** on 2026-12-24 (Massive `/v2/aggs/ticker/DHR/prev`, t=1798077600000; MetricDuck/IEX $239.45).
- High in the window read: $332.55 on 2021-09-03 (MetricDuck `get_stock_price` 2021-08-25..2021-09-15; the all-time high may be outside that window: not measured). Low **$161.92 on 2026-05-15** (MetricDuck 2026-05-08..2026-05-22). Fall from that high to the low: **−51.3%**. Since the low: **+47.9%** to $239.49.
- Weekly closes 2024-12-22..2026-12-21 (Massive weekly bars, adjusted): $231.10 at the start, $161.91 weekly low (week of 2026-05-10), +3.6% over two years.

## Inputs (filed figures, $M)
| Item | Value | Source |
|---|---|---|
| Shares outstanding | **703.530815M** at 2026-10-15 | 10-Q Q3 2026 cover (MetricDuck `get_stock_price` shares field); 703.4M at the 2026-09-25 balance sheet |
| Market value | $168,488M = 703.530815 × 239.49 | computed |
| Cash | $5,682M at 2026-09-25 | 10-Q Q3 2026 balance sheet (MetricDuck raw_data) |
| Total debt | $26,482M at 2026-09-25 (long-term $24,388M) | same |
| StatLab acquisition, 2026-09-28 | ~$1,400M cash incl. assumed debt, net of acquired cash; "financed with cash on hand"; StatLab 2025 revenue ~$250M | 10-Q Q3 2026 Note 2, subsequent event |
| Net debt | **$22,200M** = 26,482 − 5,682 + 1,400 (StatLab, after the balance-sheet date; operating leases left out, as for other names) | computed |
| Enterprise value | $190,688M = 168,488 + 22,200 | computed |
| Revenue TTM to 2026-09-25 (as reported) | **$25,608M** = 6,838 (Q4 2025) + 5,951 (Q1 2026) + 6,265 (Q2 2026) + 6,554 (Q3 2026) | MetricDuck quarterly raw_data (10-Qs, 10-K) |
| Operating cash flow TTM | 6,859 = 2,117 + 1,322 + 1,534 + 1,886 | same |
| Capex TTM | 1,132 = 371 + 237 + 269 + 255 | same |
| Stock pay TTM | 329 = 63 + 58 + 93 + 115 | same (Q3 includes special long-term growth equity awards, $14M in Q3; release footnote E) |
| Interest expense | Q4 2025 55, Q1 2026 63, Q2 2026 107, Q3 2026 135 (TTM 360) | same |
| Dividends | Q3 2026 $281M ($0.40 a share); TTM $1,016M | same |
| Buybacks | 2024 $5,979M; 2025 $3,088M; 9M 2026 $894M | MetricDuck annual and quarterly raw_data |

### Masimo (closed 2026-06-10; 10-Q Q3 2026 Note 2)
- Cash price ~$9.8bn ($180.00 a share) net of cash acquired; net cash consideration $9,844M; goodwill $4,876M, intangibles $5,006M. Financed with cash, long-term debt and commercial paper. Masimo 2025 revenue "approximately $1.5 billion".
- Pro forma sales (Note 2): 9M 2026 **$19,425M**, 9M 2025 **$18,852M** (as if both deals closed 2025-01-01). Reported 9M 2026 = 18,770; reported 9M 2025 = 17,730 (MetricDuck Q3 2025 10-Q fact).
- One-offs in 2026: inventory step-up $158M pretax (9M, non-cash), transaction costs $51M, pre-acquisition share-based and change-in-control payments (in the $79M pretax line, release footnote C).
- Masimo legal matters (10-Q Note 13): Apple judgment $634M plus ~$184M pre-judgment interest, under appeal (a possible gain, **not counted**); DOJ subpoenas and a False Claims Act civil investigative demand on Rad-G and Rad-97 returns and the Rad-G recall, supplemental grand jury subpoena 2026-02-27: company's reasonably possible loss **$5M-$40M** (immaterial at this size; not modelled); Kiani severance claim (2.7M Masimo shares' value plus $35M cash); Willow arbitration.

### Pro forma revenue (ESTIMATE)
- Masimo revenue before the close inside the TTM: 2026 part = 19,425 − 18,770 = **655**; Q4 2025 part = ~1,500 − (18,852 − 17,730 = 1,122) = **~378** (rests on "approximately $1.5 billion").
- StatLab: **~250** (2025 revenue).
- **revenue0 = 25,608 + 655 + 378 + 250 = 26,891** (ESTIMATE).

## fcf0 (ESTIMATE, trailing 12 months to 2026-09-25, pro forma)
- FCF 6,859 − 1,132 = 5,727; less stock pay 329 = **5,398** (21.08% of reported revenue).
- Plus FCF of the acquired revenue not in the TTM: 1,283 × **12%** = **+154** (12% FCF margin is an ESTIMATE: Masimo's own cash flow was not pulled this run; set well below Danaher's 21% because the business was bought for growth and carried legal and restructuring costs).
- Less the full-year interest on the Masimo debt: Q3 2026 run rate 135 × 4 = 540 vs TTM 360 → 180 pretax × (1 − 21% ESTIMATE tax) = **−142**.
- Less after-tax interest on the cash left after StatLab: (5,682 − 1,400) × 4.0% × 0.79 = **−135** (4.0% yield an ESTIMATE; rule: don't count cash twice).
- Masimo deal costs and change-in-control payments in the TTM are **left in** (conservative; ~$74M after tax per release footnote C, part of it non-cash).
- **fcf0 = 5,398 + 154 − 142 − 135 = 5,275** (19.62% of pro forma revenue). EV / fcf0 = **36.1x**.

Annual history (10-Ks; MetricDuck annual raw_data):
| FY | Revenue | Op margin | FCF (OCF − capex) | Stock pay | FCF after stock pay | margin |
|---|---|---|---|---|---|---|
| FY2021 | 24,802 | 25.7% | 7,118 | 184 | 6,934 | 28.0% (Covid testing) |
| FY2022 | 26,643 | 28.3% | 7,401 | 295 | 7,106 | 26.7% (Covid testing) |
| FY2023 | 23,890 | 21.8% | 5,781 | 306 | 5,475 | 22.9% |
| FY2024 | 23,875 | 20.4% | 5,296 | 288 | 5,008 | 21.0% |
| FY2025 | 24,568 | 19.1% | 5,260 | 298 | 4,962 | 20.2% |
5-year average FCF-after-stock-pay margin 23.8% (includes two Covid years); 3-year 21.4%. Revenue FY2021-FY2025 essentially flat (+2.9% in 2025); figures from continuing operations after the Veralto spin (FY2021-FY2022 recast).

## Guidance and trend (Q3 2026 release, 2026-10-21, Issuer-published)
- Q3 2026: revenue +8.5% to $6.6bn; core revenue +3.0%; core excluding respiratory +5.5%; operating cash flow $1.9bn; non-GAAP FCF $1.6bn; adjusted EPS $2.11 (+11.5%).
- Q4 2026: core ex-respiratory +4.0% to +5.0%; respiratory ~150 bp headwind; core ~+3.0%. FY2026 adjusted EPS $8.57-8.62 (raised from $8.45-8.60). FX adds ~1.0% to FY2026 sales.
- Q3 one-offs: $52M facility impairment (Biotechnology), $263M discrete tax benefit (audit settlements): both outside FCF or non-cash.
- Management (a claim, not a fact): "improving trends ... across our end markets".

## Peers (MetricDuck `compare_companies`, at the 2026-12-24 close; headline FCF before stock pay)
| | DHR | TMO | A | WAT | ABT | RVTY |
|---|---|---|---|---|---|---|
| FCF yield | 3.40% | 2.82% | 2.49% | 0.61% | 3.61% | 3.34% |
| Price / FCF (1 / yield) | 29.4x | 35.5x | 40.2x | 164x | 27.7x | 29.9x |
| EV/EBITDA | 24.12x | 26.35x | 27.25x | 46.40x | 20.27x | 25.13x |
| P/E | 38.90x | 38.13x | 35.75x | 484.05x | 39.83x | 69.85x |
| Op margin (TTM, period end) | 20.38% | 17.88% | 22.58% | 4.73% | 13.78% | 12.65% |
| ROIC | 6.12% | 8.19% | 13.30% | 1.59% | 6.19% | 3.17% |
| Net debt / EBITDA | 2.13x | 3.08x | 0.85x | 2.85x | 1.79x | 2.86x |
DHR's own range on the fcf0 basis (ESTIMATE): at the 2026-05-15 low, ~$114bn market value (707.7M shares × $161.92) + ~$13.9bn net debt (2026-03-27: 18,484 − 5,701 + ~$9.8bn Masimo then pending, not added) ≈ $128bn over ~$5.0bn FCF after stock pay ≈ **~25x**; today **36.1x**.

## Beta (measured)
104 weekly returns DHR vs SPY, 2024-12-22..2026-12-21 (Massive `/v2/aggs/ticker/{T}/range/1/week`, adjusted, three pages each): **raw beta 0.80** (correlation 0.42). Model uses **0.85** (Blume 0.67 × 0.80 + 0.33 = 0.87, rounded down to the nearest 0.05 as for DECK; ESTIMATE). Cost of equity 5.06% + 0.85 × 5.0% = **9.31%**.

## Build sheet (judgment; inputs fixed in `model.json` before the first run)
| Scenario | Chance | Revenue growth y1 / y3 | FCF margin y3 | EV/FCF y3 | Share change a year | Arithmetic and reason |
|---|---|---|---|---|---|---|
| Bad | 20% | +1% / +2% | 17% | 22x | 0% | Bioprocessing and China diagnostics stay weak, respiratory testing keeps falling, Masimo integration stumbles; revenue ~28,120 by year 3 (26,891 × 1.01 × 1.015 × 1.02). Margin below FY2025's 20.2% as tariffs, deal costs and the Masimo mix bite. 22x is below the ~25x the market paid at the May 2026 low. No buybacks (debt paydown first). Hand check below |
| Weak | 30% | +3.5% / +4% | 19% | 27x | −0.5% | Core growth near today's +3% plus a little from Masimo; margin slips from 19.6%; multiple between the May low (~25x) and ABT's ~28x |
| Expected | 35% | +5% / +6% | 21% | 32x | −1% | Core ex-respiratory +4-5.5% (Q3, Q4 guide) plus FX and Masimo growth; respiratory headwind fades; margin back to the FY2024 level (21.0%) as bioprocessing recovers; 32x below today's 36.1x and TMO's ~35x price/FCF; buybacks ~1% a year (2024-2025 pace was larger, 2026 smaller while paying down deal debt) |
| Strong | 15% | +7% / +8% | 23% | 37x | −1% | Bioprocessing upcycle and share gains (the new CEO's stated aim); margin back to the FY2023 level (22.9%), still below the Covid years; multiple a little above today's, near the 2021 peak (~37x, ESTIMATE: 2021-09-03 $332.55 × ~714M shares + ~$20bn net debt over ~$6.9bn) |
- **Dividends:** `dividend_payout_of_fcf` 0.21 = TTM dividends 1,016 annualized at the Q3 rate (281 × 4 = 1,124) over fcf0 5,275 = 21.3%, rounded.
- **Multiples (judgment):** EV / FCF after stock pay, the fcf0 basis (rule 22). Peer multiples above are price / headline FCF; DHR's stock pay is ~1.3% of revenue, so the basis gap is small, but net debt adds ~13% to EV.
- **Chances (judgment):** Bad 20% because revenue has been flat for four years and a 2026 low was only seven months ago; Strong 15%.
- **Kept cash:** the engine keeps FCF less dividends and buybacks as debt paydown (~$11-13bn over 3 years) and earns nothing on it; Danaher usually spends it on acquisitions, which this model neither credits nor charges.
- **Cost of equity:** beta 0.85 (measured), 9.31%. No premium.
- **Hand check (Expected, year 3, ESTIMATE):** revenue ≈ 31,580 (26,891 × 1.05 × 1.055 × 1.06); × 21% = 6,630 FCF; × 32 = 212,200 EV; net debt ≈ 22,200 − ~13,800 kept FCF + ~5,000 buybacks ≈ 13,400; equity ≈ 198,800 / ~683M shares ≈ $291 + ~$5.5 dividends ≈ $296; ÷ 1.0931³ (1.306) ≈ **$227 today**, −5% from $239.49.
- **Hand check (Bad, year 3, ESTIMATE):** revenue ≈ 28,120; × 17% = 4,780; × 22 = 105,200 EV; net debt ≈ 22,200 − ~10,500 ≈ 11,700; equity ≈ 93,500 / 703.5M ≈ $133 + ~$4.5 ≈ $137; ÷ 1.306 ≈ **$105 today**, −56% from $239.49 (the 2021-2026 fall was −51%).

## Eligibility and ethics (2026-12-27)
Not in `universe.never`: life-science tools, diagnostics and (since 2026-06-10) patient monitoring; no gambling, lending, tobacco or weapons. Searches (web, one regulator per search; rules 24, 41):
| Search | Result |
|---|---|
| SEC: "Danaher SEC enforcement action settlement" | None found. A private securities class action (Hawkins, bioprocessing demand 2022-2023) settled for ~$172.5M without admitting wrongdoing, final approval September 2026 (10-Q Note 13; insurance receivable offsets it): a private suit, not a regulator finding. An FTC/HSR matter against co-founder Mitchell Rales personally ($720k, 2024, filing rules, not deception) |
| FTC: "Danaher subsidiary FTC complaint order deceptive" | None found; FTC matters are merger (Clayton Act Section 7) orders: GE Biopharma (2020), MDS/Arcturus (2010) |
| State AGs: "Danaher Beckman Coulter Cepheid attorney general settlement" | None found |
| CFPB: "Danaher CFPB consumer financial protection bureau action" | None for the company; results concern a TransUnion executive named John Danaher (a person, unrelated) |
| DOJ (named in the 10-Q legal note): "Masimo DOJ False Claims Act settlement Rad-G 2026" | No settlement or finding found; an open DOJ investigation (subpoenas 2024, grand jury subpoena 2026-02-27), company-estimated possible loss $5M-$40M. A separate FCA whistleblower suit (Pronto) ended in summary judgment for Masimo. Masimo's own securities class action settled ~$33.8M (private, approved 2026-05-14) |
| SEC / FTC (Masimo): "Masimo SEC FTC enforcement order deceptive advertising finding" | None against Masimo; the SEC order found is against investor RTW (beneficial-ownership reporting, 2026), not Masimo |
| Legal proceedings (10-Q Q3 2026 Note 13) | Hawkins and derivative suits; the Masimo matters above |
**Conclusion:** no regulator finding of deceptive practice in the last 3 years. The DOJ matter is an open investigation of an acquired unit, not a finding, and is immaterial in size; it is noted here and in the handoff for the user, not set as a `hold_reason` (NVDA's hold was for open investigations of the whole company; this one is sized by the company at ≤ $40M, ~0.02% of market value). Limits: one search per regulator; foreign regulators (EU, China) not searched because the legal note names none.

## Next event
- Q4 2026 results, **~2027-01-27 (est.)**: last year's Q4 results came before the 10-K filed 2026-02-24 (8-K date not pulled this run). Re-value then.

## Levers tested after the first run (rule 69; model unchanged)
Card: **23%** at correlation 0.6; 13% at 0 and 28% at 1: **the verdict rests on the correlation judgment** (FAIRLY VALUED at 1), so the board marks it \*. Each lever alone, `python3 -m engine` on a scratch copy of `model.json`:
| Lever | Median fair value | Chance worth more than $239.49 |
|---|---|---|
| Model as filed | $188.61 | 23% |
| Every year-3 multiple -20% | $149.58 | 3% |
| Every year-3 multiple +20% | $227.65 | 44% |
| Every year-3 margin -2 pts | $167.53 | 13% |
| Every year-3 margin +2 pts | $209.76 | 34% |
| Beta 1.0 (cost of equity 10.06%) | $184.78 | 21% |
| Beta 0.80 (raw) | $189.91 | 24% |
| Bad 10%, Expected 45% | $203.02 | 28% |
| Bad 30%, Expected 25% | $172.54 | 19% |
| fcf0 +5% (acquired FCF at Danaher's 21% instead of 12%) | $188.93 | 23% |
| All generous at once: multiples +20%, margins +2 pts, beta 0.80 | $254.45 | 57% |
The year-3 multiple drives fair value most (rank correlation +0.92), then the year-3 margin (+0.82). Most single generous levers (multiples +20%, margins +2 pts, a lighter Bad case) move the verdict to FAIRLY VALUED; no lever, and not all generous levers together, reaches UNDERVALUED (75%). The weakest input is the Expected multiple (32x): the stock trades at 36.1x EV / FCF after stock pay, and the market paid ~25x seven months ago; the model assumes part of today's premium fades. A known conservative bias: the engine parks ~$11-13bn of kept FCF as debt paydown earning nothing, while Danaher historically reinvests it in acquisitions. fcf0 barely matters (the starting margin and multiple only set the path, the year-3 inputs decide).

## Changes after the first run
None.
