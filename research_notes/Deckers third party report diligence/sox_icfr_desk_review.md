# DECK ICFR desk review: SOX-testing framework adapted for an outside investor (coordinator, 2026-10-16)

**Scope and limits.** We cannot see DECK's internal controls, sample transactions or interview control owners. This review replaces "samples" with (a) the public evidence of control operation (KPMG ICFR opinion, management's Item 9A, absence of restatements) and (b) analytical tests on 7 quarters of SEC XBRL data (`deck_statements_variance_controls.md`, `deck_analytics.py`). Primary evidence: `controls_audit_legal.md`. This is not audit or legal advice.

## Control matrix (key risk areas, FY26 to Q1 FY27)

| # | Risk area | Key control (expected) | Type | Assertions | Risk | Public evidence | Analytical test | Result |
|---|---|---|---|---|---|---|---|---|
| R1 | Wholesale returns, chargebacks, markdowns | Monthly reserve estimate from return history, customer agreements and sell-through; reviewed by controller | IT-dependent manual | V, A, E | **High** (KPMG critical audit matter) | KPMG CAM on the wholesale return liability; unqualified opinion 5/22/26 | Wholesale return liability $63.9M at 3/31/26 vs $47.2M at 3/31/25 (+35%) vs total FY26 revenue +9.8% (FY26 wholesale-only growth not pulled; Q1 FY27 wholesale +2.2%) | **Watch:** the reserve grew far faster than sales. That is consistent with conservative reserving or with rising partner returns/markdown support. The direction is conservative (it lowers revenue), so not a deficiency |
| R2 | Revenue cut-off at the Q2/Q3 peak | Shipping-date and transfer-of-control review at period end | Automated + manual | E, C | Medium | No restatement; no comment letters | DSO by same quarter: Q3 FY26 16d vs Q3 FY25 15d; Q1 FY27 34d vs Q1 FY26 36d; AR growth − revenue growth ≤ +6.5pp | Pass |
| R3 | Inventory valuation (excess/obsolete, tariff capitalisation) | Quarterly aged-inventory and lower of cost or NRV review | Manual | V | Medium | Inventory flagged as a critical estimate; no impairment disclosed | Inventory growth − COGS growth: +1.3 / −9.1 / −9.1pp in the last 3 quarters (same quarter YoY); 6/30/26 inventory −4.9% YoY | Pass |
| R4 | Income tax and uncertain positions | Tax provision review; uncertain-tax-position roll-forward | Manual | V, P | Medium | Unrecognised tax benefits $26.3M (from $21.2M); exams ongoing | Immaterial vs $1.0B net income (2.6%) | Pass |
| R5 | Tariff refund (IEEPA, ~$120M gross) and tariff class actions | Gain-contingency recognition only when realised; legal contingency assessment (ASC 450) | Manual | E, P | **Medium, new in FY27** | No receivable recognised; no accrual for the class actions | n/a (event-driven) | **Open:** test the booking when refunds arrive. Recognising one early would inflate gross margin by ~$120M gross (~2pp of annual GM) |
| R6 | Share repurchases and equity | Board authorisation; treasury reconciliation to the transfer agent | Manual | E, A, P | Low | $3.5B new authorisation 5/20/26; cash-flow and share counts tie | Shares outstanding −8.0% YoY ties to $1.23B TTM buybacks (11.8M fewer shares → implied avg ~$104/share; FY26 disclosed avg $102.43) | Pass. Policy note: buybacks at 110% of TTM FCF |
| R7 | Leases | Lease-inception review; ASC 842 measurement | Manual | C, V | Low | Liability $375.2M at 3/31/26; $472.3M at 6/30/26 | +$97M in one quarter → new or renewed leases (likely retail/DC); disclosure check needed | Watch (immaterial vs $1.6B cash) |
| R8 | Financial close and reporting | Account reconciliations; disclosure committee; CFO/CEO sub-certifications | Manual | All | Low | Item 9A effective at 3/31/26 and 6/30/26; filings on time (10-K 52–58 days); stable CFO (Fasching) | Q1 FY27 cash-flow lines leave $225M in "other operating" (payables/accruals) untagged in MetricDuck: a data-coverage gap, not a control finding | Pass |
| R9 | ITGC (ERP access, change management) | User-access reviews, SoD, change approval | Automated | All | Medium (not observable) | Covered by KPMG's integrated audit; no IT-related weakness disclosed | n/a | Reliance on the auditor only |
| R10 | Entity-level and audit independence | Audit-committee oversight; auditor rotation | Manual | — | Low–Medium | KPMG auditor since 1992 (34 yrs); ratification 9.4% against on 9/14/26; proxy unread (fees, committee) | n/a | **Observation:** long tenure plus an above-normal against-vote. Not a deficiency, but a governance point to raise |

## Sample-equivalent coverage
- Periodic controls (quarterly close): 7 of 7 quarters tested analytically (the SOX guide recommends 2 of 4 for quarterly controls), plus the annual ICFR opinion.
- Transaction-level controls (revenue, returns): not testable from outside. Reliance is on KPMG's integrated audit and the CAM procedures.

## Deficiency evaluation
- **Exceptions found:** none rise to a deficiency on public evidence.
- **Classification:** no deficiency, significant deficiency or material weakness identified. KPMG and management both conclude ICFR is effective; there are no restatements, no 4.01 auditor changes and no late filings.
- **Open items / watch-list (ranked):**
  1. Return reserve growth (R1): re-test at the Q2 FY27 10-Q. If the reserve keeps growing far faster than wholesale revenue, it signals sell-through stress at partners before revenue shows it.
  2. Tariff refund accounting (R5) and the two class actions.
  3. Auditor tenure (R10): read the 2026 proxy for fees and committee composition.
  4. Q2 lease jump (R7) disclosure.
- **Suggested remediation / engagement (investor-level):** ask on the Q2 call about return-reserve drivers by channel, the tariff-refund recognition policy, and whether the audit committee plans an auditor tender.
