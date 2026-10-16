# Healthcare / Consumer / Communication — Bulletproof Balance Sheet Screen (DRAFT, in progress)

_Interim save 2026-10-16. Raw screen log below; forensic sections to follow._

```
Prices 2026-10-14 close (MetricDuck overview). TTM thru 6/30/26 unless noted.
PRDO $33.55 mcap 2.10B EV1.37B PE12.0 EV/FCF6.26 ROIC15.36 (8Q med 14.40) rev TTM 858.6M +11.68% opm24.6 FCF218M cash734M debt none-tagged equity1.03B shares -3.66% CIK1046568. GM n/a (no COGS tag). Q2: CTU legal fees up.
LRN $82.55 mcap3.42B EV2.88B PE10.43 EV/FCF6.66 ROIC17.41 (8Q med17.53) GM37.75 rev FY6/26 2.518B +4.7% NI338M FCF433M debt418M(converts) cash958M eq1.63B D/E0.26 shares-4.69% Q4 GenEd rev -9.7% CIK1157408
CRVL $80.40 mcap4.07B PE35.65 EV/FCF33.5 GM~26% (Q1FY27) rev983.7M +7.1% cash256M -> FAIL GM, P/E. classified Financials.
IRMD $89.83 mcap1.15B PE49.7 EV/FCF43.4 ROIC21.4 GM75.9 rev86.3M +11.2% cash59M debt0 -> FAIL D (valuation)
UFPT $291.10 mcap2.25B PE31.1 GM28.5 ROIC13.9 debt117M cash9M -> FAIL B (net debt), C(GM), D
YETI $40.51 mcap2.96B PE17.4 ROIC19.85 GM59.2 rev1.94B +6.24% debt100.8M cash59.8M(7/4/26 seasonal) D/E0.17 -> FAIL B (cash<debt ex leases), E (growth 6%); Q2 GM included $42.6M IEEPA tariff refunds (one-off)
INMD $14.28 FPI; cash+inv $501.1M 6/30/26; no debt; Q2 rev flat, GAAP OPM 13% vs 24%; US rev FY25 -18.8% -> FAIL E (growth), ROIC TTM not computable (FPI); valuation withheld
LOPE $160.23 mcap4.20B EV3.93B PE19.3 EV/FCF16.2 ROIC24.9 (8Q med 26.1) rev1.14B +6.97% opm24.5 FCF242.6M cash274.5M debt none-tagged eq669.5M shares -7.08% -> growth TTM 7% FAIL E unless 3y CAGR>=8; GM n/a
STRA $80.97 mcap1.80B PE13.2 ROIC7.54 rev +3.5% -> FAIL C,E
ATGE->CVSA (Covista) $129.48 mcap4.41B PE18.0 EV/FCF11.9 ROIC14.15 GM57.3 rev1.954B +9.3% debt663M cash406M D/E0.46 -> FAIL B
HIMS $27.72 mcap6.47B loss, D/E4.21 -> FAIL B,C,D (also compounded GLP-1 / pharmacy)
DOCS $29.92 mcap5.38B EV4.69B PE33.25 ROIC14.29 (8Q med 18.45) GM88.1 rev655.6M +11.2% cash688M no debt; Q1FY27 NI -54% -> FAIL C(ROIC TTM<15), D(P/E)
LMAT $82.62 mcap1.89B EV1.68B PE28.6 EV/FCF22.8 ROIC10.44 GM72.9 rev262.4M +11.85% debt169M(converts) cash376M D/E0.40 -> FAIL B(D/E),C(ROIC),D
Strict screen (all sectors) passes in-cluster: LULU(IND tag) 12.67B PE8.93 ROIC22.9 GM56.1 CR2.19; YETI; IPAR(MAT tag) 3.58B PE21.35 ROIC16.4 GM63.8 CR3.31 D/E.16; CARG 3.05B PE17.3 ROIC51 GM92; FIZZ 2.96B PE16.9 ROIC26.4 GM36.2 CR2.39; YELP 1.35B PE11.5 ROIC16.1 GM89.7 CR1.75 D/E.16; EVER 838M PE7.3 ROIC47.8; NUTX 1.17B PE6.5 ROIC53; SBC 316M PE6.4; MTCH 8.75B N/M equity; pharma HRMY SLNO ZVRA RIGL PBYI excluded; retail FIVE DDS URBN excluded.
Valuation-only fails (PE25-60): WING 4.54B PE39 neg equity; IRMD.
ROIC 8-15%: SHOO 3.08B ROIC11.3 PE21.5; OLLI/ASO/AEO retail; LEGH; CYH.
LULU $94.09 mcap10.03B EV8.64B PE7.70 EV/FCF6.38 ROIC22.87 GM56.1 rev11.09B +1.74% cash1.39B debt0 (leases big) Q2 comps -9%, $134.5M tariff refunds in GM -> FAIL E; B likely (leases)
IPAR $114.47 mcap3.67B PE21.9 EV/FCF15.5 ROIC16.4 GM63.8 rev1.50B +2.9% debt142.8M cash41.6M -> FAIL B (net debt), E
CARG $30.02 mcap2.68B EV2.56B PE16.05 EV/FCF8.12 ROIC51.2 (8Q med 37.8) GM92.3 rev967.3M +13.9% FCF315M cash122M debt0 eq264M shares-9.72% buyback369M; 6mo GAAP NI cont ops -11% -> candidate, check leases
FIZZ $33.54 mcap3.14B PE17.95 EV/FCF18.7 ROIC26.4 GM36.2 rev1.18B -1.8% cash107M debt0 special div $304M 7/30/26 -> FAIL E
YELP $19.45 mcap1.07B PE9.15 EV/FCF3.93 ROIC16.1 (8Q med18.7) GM89.7 rev1.47B +1.5% debt100M (cash tag shows 0 - data issue) shares-13.9% -> FAIL E
EVER $20.61 mcap726M EV534M PE6.46 EV/FCF5.61 ROIC47.8 GM97.7 rev755M +22.75% FCF95M cash192M debt0; NI 114M > op income (~83M) => likely tax VA release -> check 5y ROIC/FCF
NUTX $196.91 mcap1.35B PE7.56 EV/FCF4.31 ROIC53.4 GM51.3 rev846.7M +6.9% cash205M debt39.7M D/E0.10; Q2 rev -13.6% (prior IDR arbitration windfall), contract services exp cut $52.3M "may not be sustainable"; shares +3.77%; history of losses 2022-24 -> FAIL C (5y median), E; surprise-billing/IDR dependence; CMS/No Surprises Act
SBC $5.23 mcap536M PE10.9 EV/FCF6.3 ROIC16.25 GM71.9 rev175M -6.9% cash185M debt38M -> FAIL E (rev declining); Japan aesthetic clinic franchisor; related-party (founder) concentration
CROX $117.54 mcap5.65B PE10.1 ROIC24.5 GM57.5 rev4.05B -2.0% debt1.31B cash170M D/E0.94 -> FAIL B,E
CELH $27.17 mcap6.88B PE116 ROIC7.4 D/E0.56 rev+82.9% (Alani Nu acq) -> FAIL B,C,D
BOOT $112.86 mcap3.42B PE14.2 EV/FCF28.1 ROIC12.4 GM38.5 rev2.34B +17.65% cash139M; leases large (stores) -> FAIL B(leases), C, D(EV/FCF); also retail
SHOO $44.74 mcap3.27B PE22.3 EV/FCF15.2 ROIC11.3 GM46.1 rev2.74B +18.2% (Kurt Geiger acq) debt124.8M cash tag 0 -> FAIL C, B(goodwill post-acq likely)
ATRC $57.30 ROIC2.0 GM76.3 rev569.6M +13.9% net cash -> FAIL C, D (barely profitable)
TMDX $75.52 mcap2.62B PE16.6 EV/FCF33.1 ROIC11.1 GM58.7 rev668.5M +25.8% debt474M(converts) cash473M D/E0.92 -> FAIL B,C,D; NI boosted (likely tax VA release: NI 151.7M vs opm12%)
MMSI $87.16 mcap5.20B PE35.6 ROIC6.5 debt736M D/E0.44 -> FAIL B,C,D
NVCR $13.84 ROIC -20% loss-making -> FAIL C,D
NRC $20.43 mcap452M PE82 D/E13.75 equity6.6M rev flat -> FAIL B,C,D,E
PGNY $27.84 mcap2.15B PE28.7 EV/FCF10.75 ROIC14.7 GM24.6 rev1.31B +5.5% (11% ex lost client) cash237M -> FAIL C(GM), D(PE), E
OMCL $35.39 ROIC2.58 GM44.8 rev1.25B +8.45% -> FAIL C,D
NEOG $12.13 ROIC -0.17 rev -0.3% -> FAIL B(goodwill/debt from 3M merger),C,D,E
MEDP $616.63 mcap17.21B -> FAIL A (size); PE35.5
CNMD $44.93 ROIC3.98 rev+3.4% -> FAIL B(debt),C,D,E
ICUI $162.69 ROIC2.64 rev -9% -> FAIL B,C,D,E
HQY $89.87 mcap7.45B PE32.2 ROIC8.6 debt931M D/E0.47 -> FAIL B,C,D
BLFS $38.61 ROIC0.99 rev102.8M +25.4% -> FAIL C,D
ARHS $9.30 ROIC7.63 GM39.7 rev1.41B +5.4% (retail/furniture, big leases) -> FAIL B(leases),C,E
CAVA $51.59 ROIC4.83 GM(restaurant-level as reported)24.6 rev1.37B +26.8% -> FAIL C,D; leases
SHAK $68.77 ROIC2.82 FCF -11.7M rev1.55B +17.3% -> FAIL B(FCF, leases),C,D
DUOL $139.73 mcap6.53B EV5.35B PE15.8 (NI 410.8M incl. tax VA release; op margin 13.7%) EV/FCF13.1 (pre-SBC) ROIC14.98 (8Q med10.1) GM72.7 rev1.15B +29.4% cash1.18B no debt tagged shares+2.05% -> FAIL C (ROIC TTM<15, 5y median<12: losses 2021-22), D normalized P/E
TRIP $8.93 ROIC1.5 rev -1.6% -> FAIL C,D,E
CARS $9.91 ROIC5.75 rev+1.1% -> FAIL C,E (+debt)
ZD $57.42 ROIC3.37 GM84.9 rev-0.7% -> FAIL C,E (+converts, goodwill heavy)
IRDM $45.78 ROIC6.83 rev+3.3% -> FAIL B (debt ~$1.8B+),C,E
ANGI $6.11 ROIC-15.8 rev-8.8% -> FAIL C,D,E
WING $122.90 mcap~4.54B PE39 neg equity (securitized debt) -> FAIL B,D
ITGR $126.61 GM25.7 ROIC5.5 rev+2.7% -> FAIL B (debt),C,E
DECK $82.82 mcap11.32B EV9.72B PE11.65 EV/FCF8.70 ROIC35.6 GM57.8 rev5.53B +7.85% FCF1.12B cash1.60B debt none-tagged eq2.30B shares-7.96% inventory 807.6M vs 487.0M prior qtr -> candidate
PODD $133.93 mcap9.29B ROIC16.1 GM71.1 rev3.05B +29.4%; carries convertible/term debt -> check B
TXRH $166.64 mcap10.93B ROIC16.6 rev6.23B +9.9%; restaurant GM <35% & large operating leases -> FAIL B(leases),C(GM)
IDXX mcap 41.73B -> FAIL A
```

## Interim forensic notes (2026-10-16)
- DECK: FY22-FY26 FCF 121.3M/456.4M/943.8M/958.4M/1,097.3M (5/5 positive); rev FY23 3,627.3M -> FY26 5,472.3M (3y CAGR 14.7%); ROIC FY22-26 27.4/28.0/34.0/36.8/35.9% (median 34.0%); GW+intang 29.6M vs equity 2,499.6M (1.2%); cash 6/30/26 1,602.6M; op lease liab 73.4M+399.0M=472.3M (10-Q 0000910521-26-000022); no borrowings, revolvers undrawn, covenants in compliance; MW: No; legal = ordinary-course IP/product liability; 10 largest customers 23.7% FY25. SBC FY26 44.8M. Inventory 807.6M at 6/30/26 vs 487.0M at 3/31 (seasonal UGG build; YoY compare needed).
- CARG: FCF FY21-25 90.6/250.2/100.0/180.3/288.9M (5/5); ROIC FY21-25 19.5/10.3/10.8/18.2/35.6% (median 18.2%); cash 122.1M vs op leases 9.8M+175.3M=185.1M -> net cash incl leases -63.0M => FAILS Gate B lease coverage. GW+intang 30.7M / equity 264.4M = 11.6%. CR 1.85. SBC FY25 50.4M.
- PRDO: FCF FY21-25 180.7/135.6/105.6/157.0/216.7M (5/5); rev FY22 695.2M -> FY25 846.1M (3y CAGR 6.8%, includes Aug-2024 University of St. Augustine acquisition); TTM 6/26 +11.68%; ROIC FY21-25 17.6/12.9/14.2/13.7/14.2 (median 14.2%), TTM 15.36%; cash+ST inv 734.0M (AFS debt securities 571.1M); op leases 8.5M+39.2M=47.7M; failed sale-leaseback financing liability 57.2M => debt-like total 104.9M; net cash incl leases ~629M; GW 265.7M + intang 77.9M = 343.6M vs equity 972.4M (FY25) = 35.3%; CR 5.06 (FY25). No COGS line (gross margin n/a; proxy est. only). Contingencies: two qui tam False Claims Act suits vs CTU (Fiorisce: credit-hour/LMS; Peters: incentive comp/misrepresentation for Title IV), DOJ declined to intervene in both, treble damages sought, no accrual/estimate; legal accrual 2.6M. (10-Q 0001193125-26-337926)
- LRN (FY ends 6/30): FCF FY22-26 197.1/198.8/276.5/431.0/433.2M (5/5); ROIC FY22-26 9.8/9.4/12.9/15.6/17.5 (median 12.9%); FY26 10-K 0001104659-26-090515: convertible/long-term debt 418.0M, finance lease (Banc of America Leasing) 116.9M, op lease 11.1M => debt incl leases 546.0M vs cash+ST 958M => net cash incl leases ~+412M; D/E debt-only 0.256 (MetricDuck 0.26), incl leases 0.335 => FAILS D/E <=0.25. Current assets 1,716.1M / current liabilities 288.9M = 5.94. Rev 3y CAGR FY23 ~1,837M (derived: FCF 198.8M / FCF margin 10.82%) -> FY26 2,518.1M = ~11.1%. SBC FY26 40.3M; buyback 188.7M FY26. A/R build: change in A/R -121.4M FY26, -102.2M FY25 (receivables growing faster than revenue: flag).
- LOPE: FCF FY21-25 284.2/185.6/199.1/252.7/238.6M (5/5); rev FY22 911.3M -> FY25 1,106.1M (3y CAGR 6.7%), TTM +6.97% => FAILS Gate E; ROIC FY21-25 15.8/19.7/25.2/24.6/23.0 (median 23.0%); 10-Q 0001104659-26-088674: op lease liab 104.2M vs cash+ST 274.5M => net cash incl leases ~+170M; CA 331.5M / CL 117.6M = 2.82; GW 160.8M + intang 147.3M = 308.1M / equity 669.5M = 46.0% (just under 50%); Grand Canyon University = 89.4% of revenue (1H26) => extreme one-customer concentration.
- DECK quarterly: 6/30/26 CA 2,922.0M / CL 1,063.6M = 2.75; inventory 807.6M vs 849.4M at 6/30/25 (-4.9% YoY vs Q1 rev +5.7%); A/R 378.3M vs 376.5M. Equity 2,301.7M. FY P/E history FY24 31.7x, FY25 17.4x, FY26 13.7x (FY22/23 values distorted by pre-split share data, discarded); 8Q median 25.4x.
- EVER: FCF FY21-25 4.3/-20.1/-6.7/62.5/90.3M (3/5 positive) => FAILS B; ROIC FY21-25 -23.6/-25.7/-55.8/27.8/39.1 (median -23.6%) => FAILS C; FY25 NI 99.3M includes -38.4M deferred tax (valuation allowance release) vs op income 58.3M.
- MW checks: DECK No (10-Q 0000910521-26-000022), PRDO No (10-Q 0001193125-26-211837; Q2 10-Q not yet indexed), LRN No (10-K 0001104659-26-090515), CARG No (10-Q 0001193125-26-338067).
- LRN FCF caveat: company-defined FY26 FCF = 257.2M after 78.8M capex incl. capitalized software/curriculum (earnings release 0001171843-26-005202) vs MetricDuck FCF 433.2M (PP&E capex only). Use company-defined for owner FCF. Lone Star Online Academy non-renewal and CEO succession discussed on Q4 call.
