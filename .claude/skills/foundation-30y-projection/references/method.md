# Method notes: lessons from the VEEV, DHR and LONN memos (Oct 2026)

Read this before computing owner FCF. Each section records a mistake that was actually made, or nearly made, and why the fix matters.

## 1. Price: use the end-of-day feed, not news snippets
The first Veeva pass used $301.63 from a news site. MetricDuck's end-of-day close was $297.35. Every multiple and every implied growth rate moves with the price.
- **Order of preference:** MetricDuck `get_stock_price` → exchange close quoted by a dated news report → aggregator.
- **Non-US listings** (no MetricDuck): take the close explicitly labelled as the exchange close (e.g. "SIX-Schlusskurs"). List the alternatives you saw in the memo header.
- **Pricing date:** use the same date for every company you compare.

## 2. Owner FCF: what it is and why
Owner FCF = cash a shareholder could take out of the business while keeping it running and growing at the modelled rate.

| Adjustment | Why | Example |
|---|---|---|
| **Deduct stock-based compensation** | SBC is a real cost paid in shares. Ignoring it overstated Veeva's FCF by ~$0.5bn (14% of revenue) and understated the growth the price requires (9.6% → 14.6%) | VEEV |
| **Strip after-tax interest income on cash** when you also add the cash to the valuation (via negative net debt) | Otherwise the cash pile is counted twice. A debt-free company's "interest expense" line in XBRL is often interest *income*; check the filing | VEEV: $267m × (1 − 21%) |
| **Add back after-tax interest expense** for leveraged companies and value against EV including net debt | Keeps the FCF unlevered so it matches EV; the debt is subtracted once, in the price formula | DHR |
| **Pro-forma acquisitions/disposals** | Trailing FCF can contain only weeks of a big acquisition (DHR/Masimo) or a business being sold (LONN/CHI) | DHR +$0.28bn Masimo run-rate; LONN CDMO-only perimeter |
| **Capex-heavy companies: build bottom-up** | Reported FCF is depressed by growth capex. Build EBITDA − capex − unlevered cash tax − working capital − SBC from guidance, then let the margin path rise as capex intensity falls | LONN: 33.5% EBITDA − 17% capex → ~10% owner-FCF margin |
| **Don't annualise a seasonal half** | H1 FCF can be inflated by capex timing | LONN H1-26 FCF of 426m was not doubled |

Always state the result as a share of revenue, and cross-check it against the last full year of reported FCF.

## 3. Net debt and non-operating assets
- **Net debt:** total debt (plus leases if found) − cash − short-term investments. Negative means net cash.
- **Pro forma:** adjust for deals that have closed, or are signed and close within ~3 months. Disclose the bridge line by line (see the LONN memo §3).
- **Retained stakes:** credit them conservatively as `non_operating_assets_bn`.
- **Missing items:** if leases, pensions or hybrids weren't found, say EV may be understated.

## 4. Scenarios: calibrating them
- **Base case to management's goal.** Tie the base case to a public, dated company target and check the model hits it. VEEV's $6bn 2030 run-rate goal was hit in FY2031; LONN's 10–13% organic CMD target was too. If the base case beats management's own target, justify it.
- **Default probabilities:** 10 / 20 / 50 / 20 (severe bear / bear / base / bull).
- **Margins:** set the year-10 margin from first principles (target EBITDA margin − steady-state capex − tax − working capital), not from a gut number.
- **Exit multiples compress.** Base year-10 is typically 23–26x owner FCF, falling to 17–18x by year 30, unless there is a reason otherwise. Always print the base-case **exit-multiple sensitivity**; it tells the reader whether the verdict depends on the multiple (DHR: no; LONN: yes).
- **Flag aggressive tails.** If the 30-year bull revenue exceeds ~15–20x today, flag it as an upper bound with no TAM evidence.

## 5. Currency and hurdle rates
- **USD names:** fair value at 9% and 10%.
- **Low-rate currencies** (CHF ~0.6%, EUR, JPY): also report 8%. Explain that a CHF 8% hurdle carries a risk premium similar to a USD 10–11% hurdle.
- **USD-based investors:** note that historical CHF appreciation could add ~1–2%/yr unhedged. This is an assumption, not a forecast, and it adds volatility.
- **Kelly:** when the 10-yr outcomes rarely fall below the risk-free rate, Kelly hits the 100% cap. Say it is not meaningful and size by judgment: 2–5% for quality compounders, ≤1% for binary names.

## 6. Verdict vocabulary
| Verdict | When |
|---|---|
| **FOUNDATION BUY** | Price ≤ the 10%-hurdle fair value and the thesis is intact |
| **FOUNDATION WATCH** | Price within ~15% above the 9%-hurdle fair value. Accumulate in tranches at fair-value levels |
| **PASS** | Price well above fair value (e.g. DHR at +38–51%), or the base case cannot clear a 10% hurdle even with no multiple compression |

## 7. Tranche plan pattern
Four 25% tranches, each tied to a price *and*, where useful, a fundamental check:
- Tranche 1 at ≈ the 9% fair value (or the 8% fair value in low-rate currencies).
- Tranche 2 after the next results, if growth meets a stated threshold.
- Tranche 3 at the 10% fair value.
- Tranche 4 ~10% below that.

Note the 52-week low to show whether the levels are reachable.

## 8. Exit triggers
Three measurable triggers (growth floor, margin or FCF floor, leverage or competitive event) plus an **ethics gate** specific to the company. Examples: data privacy for software; environmental legacy for chemical manufacturing; product safety or enforcement for devices.

## 9. Common data traps seen
- **XBRL gaps:** capex is sometimes untagged (VEEV after FY2020). Use the historical level as an estimate and label it.
- **Missing quarter:** TTM SBC or interest may need one estimated quarter. Label it.
- **Basis breaks:** a business moved to discontinued operations (LONN/CHI) breaks the multi-year table. Mark the break in a "Basis note" column.
- **Wrong names:** subagent briefs can carry wrong names (a CEO name was wrong once). Verify names from two sources.
- **Missing primary sources:** when primary PDFs can't be opened, every figure is a search extract. Put a data-quality warning box at the top of the memo.
- **Stock-comp metric id:** in MetricDuck it is `stock_comp` (TTM available), not `stock_based_comp`.
- **Screen-level ranking:** headline FCF yield misranks high-SBC software (PATH 5.9% headline vs ~2.6% owner). Rank candidates on owner FCF before choosing which name gets a memo. See also `docs/lessons-learned.md`.
