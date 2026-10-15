# projection.py config schema

One JSON file per company, saved as `models/configs/<ticker>.json`, so a re-price is a one-line edit.

| Field | Type | Meaning |
|---|---|---|
| `ticker` | str | Display ticker, e.g. `"VEEV"` or `"LONN.SW"` |
| `currency` | str | Reporting/trading currency (`"USD"`, `"CHF"`…). All money fields use it |
| `price` | float | Close on the pricing date (prefer MetricDuck end-of-day for US names) |
| `shares_bn` | float | **Diluted** shares in billions, pro forma for announced buybacks or issuance |
| `net_debt_bn` | float | Debt + leases you can find − cash and short-term investments. **Negative = net cash.** Pro forma for closed or closing deals |
| `non_operating_assets_bn` | float | Assets not producing owner FCF (minority stakes, retained stakes in sold units). Use 0 if none; be conservative |
| `owner_fcf0_bn` | float | Year-0 **unlevered** owner FCF (see `method.md`) |
| `revenue0_bn` | float | Year-0 revenue on the same perimeter as `owner_fcf0_bn` |
| `first_projection_year` | int | Fiscal year of projection year 1 |
| `dividend_payout_of_fcf` | float | Dividends ÷ owner FCF today (0 if no dividend). Held constant |
| `terminal_growth` | float | Reverse-DCF terminal growth (3% USD; ~2.5% CHF/EUR) |
| `discount_rates` | list | Rates for the reverse-DCF table |
| `fair_value_hurdles` | list | Hurdles for fair value. USD: `[0.09, 0.10]`. Low-rate currencies: also add `0.08` (see `method.md`) |
| `risk_free` | float | 10-yr government yield in the trading currency (for Kelly) |
| `base_scenario` | str | Scenario name used for the sensitivity table (default `"Base"`) |
| `sensitivity_multiples` | list | Year-10 exit multiples to test, bracketing today's multiple |
| `scenarios` | object | Exactly four: `"Severe bear"`, `"Bear"`, `"Base"`, `"Bull"` |

Each scenario:

| Field | Meaning |
|---|---|
| `prob` | Probability. The four must sum to 1 (default 0.10 / 0.20 / 0.50 / 0.20) |
| `growth` | `[year1, year10, year30]` revenue growth, interpolated linearly |
| `margin10`, `margin30` | Owner-FCF margin in years 10 and 30, interpolated from today's margin |
| `mult10`, `mult30` | EV/owner-FCF exit multiple in years 10 and 30, interpolated from today's multiple |
| `share_change` | Annual share-count change (−0.01 = 1% net buyback) |

## Example (VEEV as priced 2026-10-14)

```json
{
  "ticker": "VEEV", "currency": "USD", "price": 297.35, "shares_bn": 0.165057,
  "net_debt_bn": -7.243, "non_operating_assets_bn": 0.0,
  "owner_fcf0_bn": 1.0055, "revenue0_bn": 3.6845, "first_projection_year": 2028,
  "dividend_payout_of_fcf": 0.0, "terminal_growth": 0.03,
  "discount_rates": [0.08, 0.09, 0.10, 0.11], "fair_value_hurdles": [0.09, 0.10], "risk_free": 0.04,
  "sensitivity_multiples": [20, 26, 32, 40],
  "scenarios": {
    "Severe bear": {"prob": 0.10, "growth": [0.08, 0.02, 0.01], "margin10": 0.20, "margin30": 0.20, "mult10": 14, "mult30": 11, "share_change": 0.005},
    "Bear":        {"prob": 0.20, "growth": [0.11, 0.05, 0.03], "margin10": 0.28, "margin30": 0.28, "mult10": 20, "mult30": 14, "share_change": -0.005},
    "Base":        {"prob": 0.50, "growth": [0.14, 0.09, 0.04], "margin10": 0.34, "margin30": 0.35, "mult10": 26, "mult30": 18, "share_change": -0.010},
    "Bull":        {"prob": 0.20, "growth": [0.17, 0.12, 0.05], "margin10": 0.38, "margin30": 0.40, "mult10": 31, "mult30": 20, "share_change": -0.015}
  }
}
```
