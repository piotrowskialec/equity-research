# Discrepancy triage: triage-input.csv as of 2026-11-27

*tools/discrepancy.py triage; r_f 4.85%. Score = expectations gap (35) + Gate-4 asymmetry fit (25) + inflection and catalyst (20) + owner alignment (20). A pass tag means worth the engine's time, never a rating. Research only, not advice.*

| Rank | Ticker | Facet | Type | Score | Expect. | Asym. | Infl. | Owner | Tag | Reasons / evidence |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | JKHY | B | compounder | 57.8 | 27.8 | 25.0 | 0.0 | 5.0 | CORE_PASS | owner FCF yield 5.4% + growth 7.5% = 12.9% vs 15% | dd -36% needs 2.37x asymmetry | SUE n/a; no positive 8-K; no dated catalyst | insider buying not measured; stock pay 1.2% of revenue |
| 2 | DECK | B | compounder | 40.0 | 35.0 | 0.0 | 0.0 | 5.0 | FLAGGED | missing metric: drawdown_5y, adv_20d_mn || owner FCF yield 8.8% + growth 6.3% = 15.1% vs 15% | n/a | SUE n/a; no positive 8-K; no dated catalyst | insider buying not measured; stock pay 0.8% of revenue |
| 3 | GNTX | B | compounder | 40.0 | 35.0 | 0.0 | 0.0 | 5.0 | FLAGGED | missing metric: drawdown_5y, adv_20d_mn || owner FCF yield 10.1% + growth 7.7% = 17.8% vs 15% | n/a | SUE n/a; no positive 8-K; no dated catalyst | insider buying not measured; stock pay 1.5% of revenue |
| 4 | NFLX | B | compounder | 40.0 | 35.0 | 0.0 | 0.0 | 5.0 | FLAGGED | missing metric: drawdown_5y, adv_20d_mn || owner FCF yield 4.4% + growth 14.6% = 19.1% vs 15% | n/a | SUE n/a; no positive 8-K; no dated catalyst | insider buying not measured; stock pay 1.1% of revenue |
| 5 | MTDR | H | cyclical | 38.9 | 0.0 | 23.9 | 0.0 | 15.0 | FLAGGED | missing metric: fcf_after_sbc_5y_avg_mn, ttm_margin, median_margin_5y || n/a | dd -42% needs 2.64x asymmetry | SUE n/a; no positive 8-K; no dated catalyst | cluster buying: 9 insiders, $1,257,800; stock pay 0.5% of revenue |
| 6 | PCTY | B | compounder | 33.9 | 32.7 | 0.0 | 0.0 | 1.3 | FLAGGED | missing metric: drawdown_5y, adv_20d_mn || owner FCF yield 3.7% + growth 10.6% = 14.3% vs 15% | n/a | SUE n/a; no positive 8-K; no dated catalyst | insider buying not measured; stock pay 8.0% of revenue |
| 7 | AOS | B | compounder | 29.6 | 1.2 | 23.5 | 0.0 | 5.0 | CORE_PASS | owner FCF yield 6.0% + growth -0.7% = 5.3% vs 15% | dd -43% needs 2.69x asymmetry | SUE n/a; no positive 8-K; no dated catalyst | insider buying not measured; stock pay 0.4% of revenue |
| 8 | DHR | B | compounder | 18.6 | 13.6 | 0.0 | 0.0 | 5.0 | FLAGGED | missing metric: drawdown_5y, adv_20d_mn || owner FCF yield 3.4% + growth 5.5% = 8.9% vs 15% | n/a | SUE n/a; no positive 8-K; no dated catalyst | insider buying not measured; stock pay 1.3% of revenue |
| 9 | GRBK | D | cyclical | 5.0 | 0.0 | 0.0 | 0.0 | 5.0 | FLAGGED | missing metric: fcf_after_sbc_5y_avg_mn, ttm_margin, median_margin_5y, drawdown_5y, adv_20d_mn || n/a | n/a | SUE n/a; no positive 8-K; no dated catalyst | insider buying not measured; stock pay 0.5% of revenue |
| 10 | ALVO | H | biotech | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | FLAGGED | missing metric: market_cap_mn, net_cash_mn, runway_quarters, catalyst_date, drawdown_5y, adv_20d_mn || n/a | n/a | SUE n/a; no positive 8-K; no dated catalyst | insider buying not measured |
| 11 | COHQ | H | special_situation | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | FLAGGED | missing metric: liquid_value_pct or stub_discount, drawdown_5y, market_cap_mn, adv_20d_mn || n/a | n/a | SUE n/a; no positive 8-K; no dated catalyst | insider buying not measured |
| 12 | FOXA | B | compounder | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | FLAGGED | missing metric: fcf_after_sbc_ttm_mn, ttm_revenue_growth, drawdown_5y, adv_20d_mn || n/a | n/a | SUE n/a; no positive 8-K; no dated catalyst | insider buying not measured |

12 row(s): 2 CORE_PASS, 0 SMALL_CAP_PASS, 10 FLAGGED. Log every judged name with `python3 tools/discovery.py add`.
