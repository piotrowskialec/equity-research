# Bulletproof Balance Sheet Screen — Semis / Semicap / Electronic Components / Computing Hardware (US-listed, USD 300M–15B), as of 2026-10-15

> Data: MetricDuck MCP (SEC XBRL + filing text). Prices are the 2026-10-14 close unless marked (10-15) (MetricDuck get_company_overview / get_stock_price, pulled 2026-10-15/16). TTM = latest 10-Q/10-K in MetricDuck (mostly quarter ended Jun/Jul 2026). "(est.)" = my arithmetic on MetricDuck inputs. "(screen, stale)" = value from screen_companies, whose market cap/P-E use an older price and must not be used for gating. All percentages in the ranked table are decimals.
>
> **Scoring weights (0–100):** balance sheet 30 (net cash incl. leases 10, current ratio 5, D/E 5, FCF years 5, intangibles 3, contingencies 2); moat 25 (ROIC TTM 10, 5-yr median ROIC 8, gross margin 4, qualitative 3); valuation 25 (EV/FCF 12, P/E 8, discount to own 5-yr median 5, minus a penalty if normalized FCF fails); runway 20 (growth 12, driver strength 8). Scores are my judgement on the cited inputs, so the coordinator can re-score from the raw columns.

## Which semis/semicap/hardware names in range pass all five gates? Which are near-misses (fail one gate), and why?

### Takeaway
**No company in this cluster passes all five gates (A–E) as of 2026-10-15.** Three are one-gate near-misses: **CRUS** (fails growth E), **LOGI** (fails growth E) and **NSSC** (fails valuation D on P/E 29.8x). Every AI-levered semicap and semi name with a clean balance sheet (KLIC, FORM, ONTO, ACLS, COHU, SITM, MTSI, LSCC, VICR, RMBS) fails on price (P/E 38–90x) and usually also on TTM ROIC. The cheap names (PLAB, OLED, CTS, QRVO, HIMX) fail on moat (ROIC/gross margin) and/or growth.

### Method and screen-mechanics caveats (reproducibility)
- Screens run (MetricDuck `screen_companies`, 2026-10-15): (1) all sectors, strict gates (mcap 0.3–15B, ROIC≥15%, GM≥35%, D/E≤0.25, CR≥1.5, 0<P/E≤25), which returned only **CRUS** in-cluster (the rest were retail, apparel, pharma and internet names, all out of scope); (2) required_tags semiconductor_design / hardware_sale / export_controlled / ai_ml_infrastructure with mcap+GM filters; (3) TECH, OTHER and IND sectors with relaxed ROIC≥12% / P/E≤40; (4) cheap-first (0<P/E≤30, GM≥30%, CR≥1.5), which surfaced LOGI, OLED, QRVO, ITRI, OSIS, CTS, PLAB, NVEC, BKTI, SONO and VREX. Then 45+ named tickers were pulled one by one with `get_company_overview`.
- **Caveat 1:** a D/E filter silently drops companies whose debt is untagged (null D/E): KLIC, LOGI, OLED, VICR, NVEC and BKTI vanished from D/E-filtered screens. Every such name was then checked by hand from 10-K/10-Q lease and credit notes.
- **Caveat 2:** screener market caps are stale. CRUS showed $7.34B in the screen but $5.43B at the 2026-10-14 close; LOGI showed $13.47B vs $14.48B. All gating uses overview values.
- **Caveat 3:** tag coverage is patchy. The semiconductor_design tag returned only 20 names in range (no POWI, DIOD, LSCC, RMBS, SITM), and the "OTHER" sector filter was ignored by the API (it returned all sectors). FPIs (CAMT, NVMI, TSEM, HIMX, SIMO) have no TTM or valuation metrics in MetricDuck, so I estimated them from price × shares and annual 20-F data.
- One query timed out twice (all-sector strict screen including D/E for TECH+OTHER+IND); it was re-run per sector.

### Cited Findings — full screen log (every company evaluated)

**PASS ALL (A–E): none.**

**NEAR MISS (exactly one gate failed)**
- **CRUS (Cirrus Logic)**: fails **E only**. Revenue 3-yr CAGR FY23→FY26 = $1,897.6M→$1,997.4M ≈ 1.7% (est.); TTM YoY +6.25%; Q2 FY27 guide $510–570M is −4% YoY at midpoint. It passes A ($5.43B), B, C (ROIC TTM 19.13%, 5-yr median 16.24%, GM 52.78%) and D (P/E 12.79x, EV/FCF 7.95x). — [CRUS overview / 10-Q Q1 FY27](https://www.sec.gov/edgar/browse/?CIK=0000772406); [CRUS 10-K FY26](https://www.sec.gov/Archives/edgar/data/772406/000077240626000018/0000772406-26-000018-index.htm)
- **LOGI (Logitech)**: fails **E only**. 3-yr CAGR FY23→FY26 = $4,538.8M→$4,840.8M ≈ 2.2% (est.); TTM +6.63%. It passes A ($14.48B, near the top of the range), B, C (ROIC 32.99% TTM, 5-yr median 26.58%, GM 45.13%) and D (P/E 18.40x, EV/FCF 12.53x). — [LOGI overview / 10-Q Q1 FY27](https://www.sec.gov/edgar/browse/?CIK=0001032975); [LOGI 10-K FY26](https://www.sec.gov/Archives/edgar/data/1032975/000103297526000021/0001032975-26-000021-index.htm)
- **NSSC (Napco Security; security electronics, so cluster-borderline)**: fails **D only**. P/E 29.82x (GAAP, depressed by a $16M litigation charge); EV/FCF 19.39x passes. A $1.29B (10-15 close); B: no debt, cash $137.6M, D/E 0, FCF positive 5/5 (FY22–26: $6.9M/$21.7M/$43.8M/$51.4M/$59.2M); C: ROIC 21.94%, GM 59.21% (5-yr median ROIC not retrieved; 8Q median 24.55%); E: TTM +11.39%. — [NSSC overview / 10-K FY26](https://www.sec.gov/Archives/edgar/data/69633/000110465926100081/0001104659-26-100081-index.htm)

**FAIL (two or more gates, or a hard fail). Values are MetricDuck TTM/MRQ unless marked**
| Ticker | Price (date) | Mcap | Key values | Gates failed | Source |
|---|---|---|---|---|---|
| OLED | $74.95 (10-14) | $3.47B | ROIC TTM 9.88%, 5y med 13.21%, GM 75.33%, P/E 18.08, EV/FCF 13.61, rev TTM −8.32%, 3y CAGR ≈1.8% | C (ROIC TTM), E; D on normalized FCF (EV/5y-avg FCF ≈24.5x est.) | [OLED 10-Q Q2-26](https://www.sec.gov/Archives/edgar/data/1005284/000119312526326123/0001193125-26-326123-index.htm) |
| PLAB | $28.36 (10-14) | $1.65B | GM 33.65%, ROIC 10.38% (5y med 11.70%), P/E 9.95, EV/FCF 8.88, net cash $668.9M (pre-lease), rev TTM +1.25% | C, E | [PLAB overview](https://www.sec.gov/edgar/browse/?CIK=0000810136) |
| IDCC | $325.86 (10-14) | $8.41B | Debt $389.1M (converts), cash+ST $1.11B, D/E 0.32, P/E 27.79, EV/FCF 13.86, rev TTM −11.66%, China 37% of FY25 rev | B (D/E), D (P/E), E (TTM) | [IDCC overview](https://www.sec.gov/edgar/browse/?CIK=0001405495) |
| KLIC | $84.51 (10-14) | $4.42B | ROIC 11.15%, GM 48.18%, P/E 38.16, EV/FCF 94.97, rev TTM +44.4%, inventory +41.7% vs Oct-25 | C, D | [KLIC overview](https://www.sec.gov/edgar/browse/?CIK=0000056978) |
| ACLS | $118.61 (10-14) | $3.66B | ROIC 7.55%, P/E 39.54, EV/FCF 49.74, rev TTM −3.35% | C, D, E | [ACLS overview](https://www.sec.gov/edgar/browse/?CIK=0001113232) |
| CAMT (FPI) | $135.72 (10-14) | ≈$6.2B (est.) | Debt $519.8M vs cash+ST $256.7M (Dec-25), D/E 0.84; valuation withheld | B (likely D) | [CAMT overview](https://www.sec.gov/edgar/browse/?CIK=0001109138) |
| NVMI (FPI) | $331.38 (10-14) | ≈$10.5B (est.) | Debt $731.7M vs cash+ST $536.3M, D/E 0.56 | B (likely D) | [NVMI overview](https://www.sec.gov/edgar/browse/?CIK=0001109345) |
| ONTO | $241.41 (10-14) | $11.84B | ROIC 5.04%, P/E 89.89, EV/FCF 45.26, MetricDuck total debt $1.47B (D/E 0.77; unusual, unverified) | B?, C, D | [ONTO overview](https://www.sec.gov/edgar/browse/?CIK=0000704532) |
| FORM | $119.71 (10-14) | $9.35B | ROIC 9.58%, P/E 80.56, EV/FCF 66.25, rev TTM +18% | C, D | [FORM overview](https://www.sec.gov/edgar/browse/?CIK=0001039399) |
| COHU | $58.24 (10-14) | $2.93B | Net loss, ROIC −4.44%, debt $296M, D/E 0.38 | B, C, D | [COHU overview](https://www.sec.gov/edgar/browse/?CIK=0000021535) |
| UCTT | $56.79 (10-14) | n/r | GM 15.83%, ROIC 2.39% | C (D) | [UCTT](https://www.sec.gov/edgar/browse/?CIK=0001275014) |
| ICHR | $47.86 (10-14) | n/r | GM 10.39%, ROIC −3.58% | C, D | [ICHR](https://www.sec.gov/edgar/browse/?CIK=0001652535) |
| AOSL | $23.47 (10-14) | n/r | GM 22.32%, ROIC −6.34%, rev −2.48% | C, D, E | [AOSL](https://www.sec.gov/edgar/browse/?CIK=0001387467) |
| POWI | $44.78 (10-14) | n/r | GM 53.64%, ROIC 2.26%, rev +1.56% | C, E (D) | [POWI](https://www.sec.gov/edgar/browse/?CIK=0000833640) |
| DIOD | $86.71 (10-14) | ≈$5.0B (screen, stale) | GM 31.73%, ROIC 3.41%, P/E 58 (screen, stale) | C, D | [DIOD](https://www.sec.gov/edgar/browse/?CIK=0000029002) |
| SITM | $524.93 (10-14) | n/r | ROIC −1.32%, rev +83% | C, D | [SITM](https://www.sec.gov/edgar/browse/?CIK=0001451809) |
| LSCC | $115.00 (10-14) | n/r | ROIC 5.37%, GM 69.0%, rev +33% | C, D | [LSCC](https://www.sec.gov/edgar/browse/?CIK=0000855658) |
| MTSI | $291.33 (10-14) | n/r | ROIC 9.77%, GM 56.5%, rev +28% | C, D | [MTSI](https://www.sec.gov/edgar/browse/?CIK=0001493594) |
| RMBS | $92.11 (10-14) | ≈$9.9B (est.) | ROIC 16.20%, GM 79.47%, rev +17.2%; P/E 60 at screen mcap $14.4B, so ≈41x at current price (est.) | D (5y ROIC median not verified) | [RMBS](https://www.sec.gov/edgar/browse/?CIK=0000917273) |
| VICR | $245.35 (10-14) | $11.31B | ROIC 15.68% (8Q median 10.5%), GM 56.63%, P/E 76.57, EV/FCF 211.8; NI includes patent-litigation income | D (C on 5y median likely) | [VICR](https://www.sec.gov/edgar/browse/?CIK=0000751978) |
| NVEC | $104.17 (10-14) | $503.9M | ROIC 27.72%, GM 79.26%, P/E 27.97, TTM FCF −$13.3M (capex $30.1M), payout 107% | B (FCF), D | [NVEC](https://www.sec.gov/edgar/browse/?CIK=0000724910) |
| QRVO | $114.17 (10-05, feed stale) | $10.07B | Debt $1.55B vs cash $1.33B, D/E 0.45, ROIC 8.09%, P/E 26.12, rev −0.18% | B, C, D, E | [QRVO](https://www.sec.gov/edgar/browse/?CIK=0001604778) |
| BKTI | $66.14 (10-14) | $249.2M | ROIC 29.58% TTM but 5y median −3.58%; P/E 18.2 | A (<$300M), C | [BKTI](https://www.sec.gov/edgar/browse/?CIK=0000002186) |
| CTS | $55.29 (10-15) | $1.58B | ROIC 10.91%, GM 39.71%, P/E 22.89, EV/FCF 16.70, rev +8.53%, D/E 0.10 | C, E (TTM <10%; 3y not retrieved) | [CTS](https://www.sec.gov/edgar/browse/?CIK=0000026058) |
| SIMO (FPI) | $223.58 (10-14) | ≈$7.5B (est.) | FY25 EPS $0.91/ord. share (ADS = 4 ord.), so P/E ≈61x (est.); FY25 FCF $6.3M | D, B? (FCF trend) | [SIMO 20-F FY25](https://www.sec.gov/Archives/edgar/data/1329394/000119312526197184/0001193125-26-197184-index.htm) |
| HIMX (FPI) | $11.98 (10-14) | ≈$2.1B (est.) | FY25 GM 30.57%, rev −8.2%, EPS $0.13/ord. (ADS = 2), so P/E ≈48x (est.) | C, D, E | [HIMX 20-F FY25](https://www.sec.gov/Archives/edgar/data/1342338/000110465926035507/0001104659-26-035507-index.htm) |
| ACMR | $61.12 (10-14) | n/r | ROIC 6.02%, TTM FCF −$119.8M | B, C | [ACMR](https://www.sec.gov/edgar/browse/?CIK=0001680062) |
| AMKR | $44.82 (10-14) | n/r | GM 15.51%, TTM FCF −$172.4M | B, C | [AMKR](https://www.sec.gov/edgar/browse/?CIK=0001047127) |
| ITRI | $84.42 (10-14) | $3.79B (screen, stale) | ROIC 8.57%, D/E 0.97 (screen), rev −5.69% | B, C, E | [ITRI](https://www.sec.gov/edgar/browse/?CIK=0000780571) |
| OSIS | $192.68 (10-14) | $3.48B (screen, stale) | GM 33.21%, ROIC 10.20% | C | [OSIS](https://www.sec.gov/edgar/browse/?CIK=0001039065) |
| NOVT | $140.07 (10-14) | n/r | ROIC 4.79%, P/E 99 (screen) | C, D | [NOVT](https://www.sec.gov/edgar/browse/?CIK=0001076930) |
| CEVA | $29.23 (10-14) | n/r | ROIC −3.86% | C, D | [CEVA](https://www.sec.gov/edgar/browse/?CIK=0001173489) |
| ALGM | $32.36 (10-15) | n/r | ROIC 4.33%, GM 47.18% | C, D | [ALGM](https://www.sec.gov/edgar/browse/?CIK=0000866291) |
| MKSI | $228.52 (10-15) | ≈$15B (borderline) | ROIC 8.52%; leveraged (term loans) | A?, B, C | [MKSI](https://www.sec.gov/edgar/browse/?CIK=0001049502) |
| FN | $385.20 (10-15) | n/r | GM 11.99% | C | [FN](https://www.sec.gov/edgar/browse/?CIK=0001408710) |
| VSH | $28.76 (10-15) | n/r | GM 20.93%, ROIC 1.82%, FCF negative | B, C | [VSH](https://www.sec.gov/edgar/browse/?CIK=0000103730) |
| MPWR | $1,243.11 (10-14) | ≈$60B (est.) | ROIC 21.24% | A | [MPWR](https://www.sec.gov/edgar/browse/?CIK=0001280452) |
| TSEM (FPI) | $209.16 (10-14) | ≈$23B (est.) | net cash | A | [TSEM](https://www.sec.gov/edgar/browse/?CIK=0000928876) |
| Screen-only (stale screen values) | | | SLAB (loss, GM 60.6%), AMBA (loss), SYNA (loss, D/E 0.90), VECO (P/E 199), AEIS (P/E 68, D/E 0.87), PI (loss), SMTC (P/E 76, D/E 0.66), SWKS (ROE 5%, P/E 32), LFUS (loss), KN (P/E 52), BELFA (P/E 68), IPGP (P/E 181), PDFS (P/E 288), AXTI, MXL, INDI, NTGR, ADTN (losses), SONO (P/E 29, ROE 14%), VREX (GM 34%), CGNX (P/E 65), ZBRA (D/E 0.81), ENS (GM 30.5%) | C and/or D (B for SYNA/AEIS/SMTC/ZBRA/ADTN) | MetricDuck screen_companies, 2026-10-15 |

- Adjacent, out of cluster: **GNTX** (auto-dimming mirrors and automotive electronics) screened ROIC 16.98%, GM 35.00%, P/E 13.29, D/E 0.00 (screen, stale). It is an auto supplier, not in this cluster, but worth flagging to the cluster that covers auto/industrials. — MetricDuck screen 2026-10-15

### Inferences
- The 2026 AI capex rally has re-rated almost every clean-balance-sheet semicap name (KLIC +104% 1y, FORM +232%, COHU +183%, VICR +356%) above the P/E ≤25 gate. The strict screen therefore returns quality-but-ex-growth compounders (CRUS, LOGI), not AI beneficiaries.
- Relaxing Gate E to "TTM YoY ≥5% with a named driver" would make CRUS and LOGI pass all five gates. Relaxing Gate D to "EV/FCF ≤20 only" would make NSSC pass. The coordinator should apply any relaxation the same way across all five clusters.

### Gaps
- Not individually retrieved (most likely outside the size range, unprofitable or leveraged; unverified): WOLF, NVTS, ENTG, TER, COHR, LITE, CRDO, ALAB, SMCI, PSTG, NTAP, AAOI, TTMI, SANM, PLXS, KE, DGII, CALX, EXTR, VIAV, AEHR, INTT, QUIK, ADEA, IMMR, DAKT, CRSR, ARLO.
- FPI valuation (CAMT, NVMI, SIMO, HIMX, TSEM) is my estimate from price × MetricDuck share counts and the ADS ratios I assumed (SIMO 1 ADS = 4 ord., HIMX 1 ADS = 2 ord.). The ADS ratios are from memory and not verified in this session.
- IDCC ROIC and gross margin are not served by MetricDuck (licensing filer), and its 3-yr revenue CAGR was not retrieved.

## For the top 3–6, does the forensic check confirm the balance sheet? (debt/lease notes, commitments, contingencies, pension, internal controls, auditor)

### Takeaway
**Yes for CRUS and LOGI. Both are genuinely debt-free, net cash after leases, with clean ICFR attestations and no auditor change.** CRUS carries $354M of unconditional (operating) wafer purchase commitments and 91% Apple concentration. LOGI's only debt-like item is a $61.8M pension deficit (immaterial). OLED's balance sheet is also clean, but its unfunded executive retirement plan ($58.6M) is about 13% of net cash and heavy inventory is a flag. NSSC was not forensically verified beyond the overview.

### Cited Findings
**CRUS (Cirrus Logic), 10-K FY26 (FYE 2026-03-28) and 10-Q Q1 FY27 (2026-06-27)**
- Total debt $0; cash & equivalents $810.7M; cash + ST investments $891.3M; current ratio 7.58x; equity $2.19B; goodwill $435.9M + intangibles $19.2M = 20.8% of equity (est.). — [CRUS 10-Q Q1 FY27](https://www.sec.gov/Archives/edgar/data/772406/000077240626000037/0000772406-26-000037-index.htm)
- Operating lease liability $134.0M (current $19.9M + non-current $114.1M); undiscounted payments $169.9M. Net cash incl. leases ≈ $757M (est.). — [CRUS 10-K FY26 XBRL](https://www.sec.gov/Archives/edgar/data/772406/000077240626000018/crus-20260328.htm#f-693)
- GlobalFoundries Capacity Reservation Agreement: $60M non-refundable fee (balance $6.7M) and $195M wafer prepayment (balance $14.7M). Remaining GF wafer purchase obligation is about $180M. Total unconditional purchase commitments are $354.2M, of which $322.2M is due in FY27. That is about 47% of net cash incl. leases, so it is >10% material by the protocol rule, but it is ordinary-course inventory purchasing, not financing. A new GF capacity reservation for calendar 2027–28 was signed in Q1 FY27 (terms not reviewed). — [CRUS 10-K FY26 commitments note](https://www.sec.gov/Archives/edgar/data/772406/000077240626000018/0000772406-26-000018-index.htm); [CRUS Q1 FY27 earnings 8-K](https://www.sec.gov/edgar/browse/?CIK=0000772406)
- ICFR effective at 2026-03-28; Ernst & Young LLP issued the attestation; Item 9 "Changes in and Disagreements with Accountants": "None." MetricDuck material weakness flag: No. Pension footnote is about 61 words (de minimis). — [CRUS 10-K FY26 Item 9A / Item 9](https://www.sec.gov/Archives/edgar/data/772406/000077240626000018/0000772406-26-000018-index.htm)
- Customer concentration: Apple 91% of FY26 revenue (89% FY25, 87% FY24); top 10 customers 96%; Foxconn 39% of receivables. Ship-to China $1.07B of FY26 revenue (about 54%, est.; contract-manufacturer ship-to, end customer Apple). — [CRUS 10-K FY26 XBRL concentration](https://www.sec.gov/Archives/edgar/data/772406/000077240626000018/crus-20260328.htm#f-442)

**LOGI (Logitech), 10-K FY26 (FYE 2026-03-31) and 10-Q Q1 FY27 (2026-06-30)**
- No borrowings tagged. Senior unsecured revolver of $750M (+$250M accordion) is undrawn ($0 outstanding at 2026-03-31); other credit lines capacity $149M, none drawn. Cash $1,749.7M; current ratio 2.31x; equity $2.35B; goodwill $465.0M + intangibles $10.8M = 20.2% of equity (est.). — [LOGI 10-K FY26 XBRL](https://www.sec.gov/Archives/edgar/data/1032975/000103297526000021/logi-20260331.htm#f-1288); [LOGI 10-Q Q1 FY27](https://www.sec.gov/Archives/edgar/data/1032975/000103297526000050/0001032975-26-000050-index.htm)
- Operating lease liability $88.2M, so net cash incl. leases ≈ $1,661M (est.). — [LOGI 10-K FY26 XBRL](https://www.sec.gov/Archives/edgar/data/1032975/000103297526000021/logi-20260331.htm#f-1549)
- Defined-benefit pensions underfunded by $61.8M (FY25 $57.7M), about 3.7% of net cash, so immaterial. Warranty reserve $50.2M. Legal: ordinary-course claims, none deemed material. Indemnifications: no material accrual. — [LOGI 10-K FY26 XBRL f-779](https://www.sec.gov/Archives/edgar/data/1032975/000103297526000021/logi-20260331.htm#f-779); [commitments note](https://www.sec.gov/Archives/edgar/data/1032975/000103297526000021/0001032975-26-000021-index.htm)
- ICFR effective at 2026-03-31, audited by KPMG LLP; no Q4 ICFR changes; MetricDuck material weakness flag: No. — [LOGI 10-K FY26 Item 9A](https://www.sec.gov/Archives/edgar/data/1032975/000103297526000021/0001032975-26-000021-index.htm)
- Customer concentration: three customers at 14%, 18% and 12% of FY26 revenue (largest 18%, below the 30% flag); China 12% of revenue. — [LOGI 10-K FY26 XBRL concentration](https://www.sec.gov/Archives/edgar/data/1032975/000103297526000021/logi-20260331.htm#f-443)
- Anomaly: FY26 interest expense of $48.2M (FY25 $55.0M) despite no borrowings. Its source was not identified in this session, so it is flagged for follow-up. — [LOGI 10-K FY26](https://www.sec.gov/Archives/edgar/data/1032975/000103297526000021/0001032975-26-000021-index.htm)

**OLED (Universal Display), 10-K FY25 and 10-Q Q2-26**
- No borrowings; cash + ST investments $471.3M (long-term investments excluded); current ratio 8.50x; equity $1.68B; goodwill $15.5M + intangibles $96.2M = 6.6% of equity (est.). Operating lease liability $24.2M, so net cash incl. leases ≈ $447M (est.). — [OLED 10-Q Q2-26](https://www.sec.gov/Archives/edgar/data/1005284/000119312526326123/0001193125-26-326123-index.htm); [OLED 10-K FY25 XBRL](https://www.sec.gov/Archives/edgar/data/1005284/000119312526059371/oled-20251231.htm#F_683caf11-1434-429b-ab2e-5f663d48e762)
- Unfunded defined-benefit plan (SERP): obligation $58.6M, funded status −$58.6M. That is ≈13% of net cash incl. leases (material by the >10% rule) but 3.5% of equity. Inventory purchase commitments to PPG are $40.7M. Change-of-control cash payments apply to 5 executives and 9 senior employees. — [OLED 10-K FY25 XBRL](https://www.sec.gov/Archives/edgar/data/1005284/000119312526059371/oled-20251231.htm#F_a727de53-0a91-41dd-84fa-74f0a5b7a6b7); [commitments note](https://www.sec.gov/Archives/edgar/data/1005284/000119312526059371/0001193125-26-059371-index.htm)
- MetricDuck material weakness flag: No; Item 9A says controls are effective and the auditor attestation is in Item 8 (auditor name not read in this session). — [OLED 10-K FY25 Item 9A](https://www.sec.gov/Archives/edgar/data/1005284/000119312526059371/0001193125-26-059371-index.htm)
- Customer A was 43% of FY25 revenue (FY24 43%, FY23 36%), above the 30% flag; 96% of revenue is from outside North America. — [OLED 10-K FY25 XBRL](https://www.sec.gov/Archives/edgar/data/1005284/000119312526059371/oled-20251231.htm#F_536ac578-c95d-461c-9d8d-2ec7478fdc04)

**Distortion check (NI vs OCF over 3 years, SBC, share count, working capital)**
- CRUS: FY24–26 NI $1,020.5M vs OCF $1,516.7M (OCF/NI 1.49, est.). SBC FY26 $81.8M = 4.1% of revenue. Diluted shares −4.4% YoY (FY26). Q1 FY27 inventory +9.1% QoQ ($240.9M→$262.7M) vs revenue +2.5% QoQ, a mild flag. Q2 FY27 gross margin gets a one-time benefit from GF wafers bought under prior agreements. FY26 NI +25% vs operating income +12%; the tax driver was not verified. — [CRUS 10-K FY26](https://www.sec.gov/Archives/edgar/data/772406/000077240626000018/0000772406-26-000018-index.htm); [CRUS Q1 FY27 call (issuer-published transcript)](https://viewer.metricduck.com/?doc=/filings/0000772406/0000772406-26-000036/transcript.html)
- LOGI: FY24–26 NI $1,954.8M vs OCF $3,024.9M (1.55x, est.). SBC FY26 $112.4M = 2.3% of revenue. Diluted shares −3.0%. **Q1 FY27 includes $61M of one-off tariff refunds**, which lifted GM by 780bp YoY to 49.5%. Ex-refund TTM P/E ≈19–20x (est.). AR +32% QoQ is seasonal. — [LOGI Q1 FY27 earnings 8-K (via MetricDuck)](https://www.sec.gov/edgar/browse/?CIK=0001032975)
- OLED: FY23–25 NI $667.2M vs OCF $619.3M (0.93x, est.). SBC FY25 $28.2M = 4.3% of revenue. Shares −2.7% YoY. Inventory $249.6M = 41% of TTM revenue (turnover 0.59x), a flag. Q2-26 materials revenue was hit by unfavorable cumulative catch-up adjustments. — [OLED 10-Q Q2-26](https://www.sec.gov/Archives/edgar/data/1005284/000119312526326123/0001193125-26-326123-index.htm)
- NSSC: FY26 GAAP NI includes a $16M litigation settlement (non-recurring), and Q4 gross margin includes about 600bp of tariff-refund benefit (one-off). — [NSSC 10-K FY26 / Q4 release](https://www.sec.gov/Archives/edgar/data/69633/000110465926100081/0001104659-26-100081-index.htm)

### Ranked table (finalists and best fails; decimals; prices 2026-10-14 unless marked)
| rank | score | ticker | price | price_date | mkt_cap_m | net_cash_incl_leases_m | current_ratio | de | fcf_pos_years_of_5 | intang_pct_equity | roic_ttm | roic_5y_median | gross_margin | top_customer_pct | moat_quality | ev_owner_fcf | pe | rev_growth_3y | rev_growth_ttm | driver | red_flags | gates_passed | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 80 | CRUS | 108.34 | 2026-10-14 | 5430 | 757 | 7.58 | 0.00 | 5 | 0.208 | 0.1913 | 0.1624 | 0.5278 | 0.91 | narrow | 9.3 | 12.79 | 0.017 | 0.0625 | moderate | Apple 91% of revenue; China ship-to ~0.54; $354M purchase commitments (0.47 of net cash, operating); Q2 FY27 guide −4% YoY | A,B,C,D | NEAR MISS (E) |
| 2 | 74 | LOGI | 101.16 | 2026-10-14 | 14480 | 1661 | 2.31 | 0.00 | 5 | 0.202 | 0.3299 | 0.2658 | 0.4513 | 0.18 | narrow | 14.1 | 18.40 | 0.022 | 0.0663 | weak | $61M tariff refund in TTM; supplier incident up to −$200M Q3 sales; mcap near $15B cap; unexplained $48M interest expense | A,B,C,D | NEAR MISS (E) |
| 3 | 63 | NSSC | 35.96 | 2026-10-15 | 1290 | ~138 (leases not checked) | 4.9 (screen) | 0.00 | 5 | n/r | 0.2194 | n/r (8Q med 0.2455) | 0.5921 | n/r | narrow | n/r (EV/FCF 19.39) | 29.82 | n/r | 0.1139 | moderate | $16M litigation charge; tariff refund in Q4 GM; prior restatement/material weakness history not re-verified | A,B,C,E | NEAR MISS (D) |
| 4 | 63 | OLED | 74.95 | 2026-10-14 | 3470 | 447 | 8.50 | 0.00 | 5 | 0.066 | 0.0988 | 0.1321 | 0.7533 | 0.43 | wide | 15.6 | 18.08 | 0.018 | -0.0832 | moderate | Customer A 43%; SERP −$58.6M (0.13 of net cash); inventory 41% of revenue; 2026 guide cut to low end | A,B,D(TTM) | FAIL (C,E) |
| 5 | 52 | PLAB | 28.36 | 2026-10-14 | 1650 | ~669 (pre-lease; part attributable to NCI, unverified) | 4.94 (screen) | 0.00 | n/r | n/r | 0.1038 | 0.1170 | 0.3365 | n/r | narrow | n/r (EV/FCF 8.88) | 9.95 | n/r | 0.0125 | weak | Heavy capex (TTM $198M); China revenue $221M; JV minority interests | A,B?,D | FAIL (C,E) |
| 6 | 45 | IDCC | 325.86 | 2026-10-14 | 8410 | ~723 (pre-lease) | n/r | 0.32 | n/r | n/r | n/a | n/a | n/a | n/r | wide | n/r (EV/FCF 13.86) | 27.79 | n/r | -0.1166 | moderate | Convertible debt $389M; lumpy licensing revenue; China 0.37 of FY25 revenue | A,C? | FAIL (B,D,E) |

Notes on columns: ev_owner_fcf = EV / (TTM FCF − last-FY SBC) (est.). CRUS: 4,540/(571.0−81.8); LOGI: 12,740/(1,017−112.4); OLED: 2,990/(220.0−28.2). Normalized (5-yr average) EV/FCF (est.): CRUS ≈12.4x (avg FCF $366.5M), LOGI ≈18.2x (avg $700.4M), OLED ≈24.5x (avg $122.2M; fails). Own 5-yr medians (MetricDuck): CRUS P/E 17.63 / EV/FCF 11.92 (now cheaper than both); LOGI P/E 20.21 / EV/FCF 14.11 (modestly cheaper); OLED P/E 32.23 / EV/FCF 44.11 (much cheaper; de-rated on growth). n/r = not retrieved.

### Inferences
- CRUS is the cleanest balance sheet and the cheapest quality name in the cluster (EV/FCF ~8x, net cash ≈14% of market cap). The risk is not financial but commercial: a single customer that designs its own silicon.
- LOGI's balance sheet is bulletproof on every test. Its TTM earnings are flattered by one-off tariff refunds, and the supplier incident makes Q3 FY27 (Dec-26 quarter) a known down quarter.
- OLED's balance sheet would pass Gate B except that the protocol's >10% materiality rule catches the SERP. The real problem is falling TTM ROIC and revenue.

### Gaps
- OLED auditor name and any auditor change in the last 2 years: not read (the attestation sits in Item 8). Same for LOGI and CRUS beyond the FY26 10-K: I read Item 9 for CRUS ("None") but not the prior year's.
- NSSC forensic items (leases, auditor, current material weakness status, distributor concentration) were not checked. NSSC had an inventory restatement and a material weakness in fiscal 2023 per my prior knowledge; this is unverified in this session and must be confirmed before relying on its Gate B pass.
- Going-concern search: none of the finalists showed any going-concern signal in MetricDuck indexes, but I did not run a dedicated text search.
- CRUS's 2027–28 GF agreement amounts and LOGI's interest-expense source were not quantified.

## What is the structural growth driver for each, and what is the main thesis-killer?

### Takeaway
None of the finalists has a strong AI-linked structural driver; that is exactly why they are cheap. CRUS is diversifying into high-performance mixed-signal (PC, power, camera). LOGI relies on gaming and video collaboration. OLED relies on OLED penetration into IT panels. NSSC relies on recurring cellular service revenue. Each thesis-killer is concentration- or cycle-specific.

### Cited Findings
- **CRUS**, driver (moderate): the High-Performance Mixed-Signal segment was $210.7M in Q1 FY27, +26% YoY, vs Audio $249.0M, +3.8%. Management says power products silicon is delivered, one product is shipping in tablets, and a high-performance analog front-end is sampling in Q3/Q4 2026 with market entry in calendar 2028 (issuer-published transcript). **Thesis-killer:** Apple (91% of revenue) in-sourcing audio, haptics or power ICs, or losing sockets; Q2 FY27 guide is −4% YoY; FY27 PC revenue expectations were lowered on memory/component shortages. — [CRUS Q1 FY27 call](https://viewer.metricduck.com/?doc=/filings/0000772406/0000772406-26-000036/transcript.html); [CRUS overview](https://www.sec.gov/edgar/browse/?CIK=0000772406)
- **LOGI**, driver (weak–moderate): Q1 FY27 Gaming $354.2M (+12%), Pointing Devices $227.3M (+16%), Video Collaboration $185.3M (+11%); APAC FY26 revenue +15.3%. **Thesis-killer:** mature PC-peripheral demand (FY22 revenue $5.48B vs FY26 $4.84B), tariff policy (the refunds are a one-off), and a semiconductor supplier incident expected to cut Q3 sales by up to $200M. — [LOGI Q1 FY27 release (via MetricDuck)](https://www.sec.gov/edgar/browse/?CIK=0001032975)
- **OLED**, driver (moderate): new Gen-8.6 IT OLED fabs ramping toward mass production, which management sees as a 2026 H2/2027 benefit; work on next-generation blue phosphorescent materials continues (issuer-published transcript). **Thesis-killer:** customer concentration (Customer A 43%), material ASP/volume pressure (materials revenue −25.3% YoY in Q2-26), iridium cost volatility, and further delays to commercial blue. — [OLED Q2-26 call](https://viewer.metricduck.com/?doc=/filings/0001005284/0001193125-26-326113/transcript.html)
- **NSSC**, driver (moderate): recurring service revenue +13.0% in FY26 at >90% gross margin. **Thesis-killer:** litigation ($16M settlement in Q3 FY26), dependence on US security distribution (US is 99% of revenue), and a hardware cycle. — [NSSC 10-K FY26 / Q4 release](https://www.sec.gov/Archives/edgar/data/69633/000110465926100081/0001104659-26-100081-index.htm)
- For context, the strong AI drivers in this cluster (advanced packaging/HBM: KLIC, CAMT, FORM, ONTO, COHU; AI power: VICR, MPWR; timing: SITM; memory interface: RMBS) all trade at 38–90x TTM P/E or fail ROIC, so none clears Gate D. — MetricDuck overviews cited in section 1

### Inferences
- If the coordinator wants an AI-exposed name with a near-bulletproof balance sheet, the closest are RMBS (ROIC 16.2%, GM 79.5%, +17% growth) and KLIC (net cash, +44% growth), but both fail valuation by a wide margin. They are watch-list candidates for a pullback, not screen passes.

### Gaps
- No consensus estimates were used (MetricDuck carries none); growth drivers come from management commentary (issuer-published transcripts), not independent data.
