"""Biotech: value each drug by its chance of reaching market, plus cash, minus burn.

Value of one drug today = peak sales x sales multiple x (1 - royalties)
                          x chance of approval / (1 + r) ^ years to approval.
Company value = cash at the horizon (after burn and any raise) + sum of drug values.

Default pass rates per stage are industry averages. Source: BIO, Informa Pharma Intelligence
and QLS, "Clinical Development Success Rates 2011-2020" (2021): Phase 1 -> 2: 52.0%,
Phase 2 -> 3: 28.9%, Phase 3 -> filing: 57.8%, filing -> approval: 90.6%. Multiplying them gives
the chance of approval from each stage (Phase 1: 7.9%, Phase 2: 15.1%, Phase 3: 52.4%).
Oncology runs lower than average. Check the report before relying on these; override per drug
when you have better evidence.
"""
from .common import HORIZON

PASS_RATE = {"phase1": 0.520, "phase2": 0.289, "phase3": 0.578, "filed": 0.906, "approved": 1.0}
NEXT_STAGE = {"phase1": "phase2", "phase2": "phase3", "phase3": "filed", "filed": "approved", "approved": "approved"}


def _chance_of_approval(stage):
    p = 1.0
    while stage != "approved":
        p *= PASS_RATE[stage]
        stage = NEXT_STAGE[stage]
    return p


CHANCE_OF_APPROVAL = {k: _chance_of_approval(k) for k in PASS_RATE}


def drug_value(d, rate, years_ahead=0.0, chance=None):
    """Risk-adjusted value ($M) of one drug, seen from `years_ahead` years in the future."""
    p = chance if chance is not None else d.get("chance", CHANCE_OF_APPROVAL[d["stage"]])
    years_left = max(d["years_to_approval"] - years_ahead, 0.0)
    return d["peak_sales_mn"] * d.get("sales_multiple", 3.0) * (1 - d.get("royalty", 0.0)) * p / (1 + rate) ** years_left


def runway_quarters(cash_mn, burn_per_year_mn):
    return float("inf") if burn_per_year_mn <= 0 else cash_mn / (burn_per_year_mn / 4)


def project(c):
    """Scenarios at the 3-year horizon are built from the outcome of the main catalyst.

    c["catalyst"]: {"drug": name, "success_prob": optional override}
    Success: that drug moves one stage on. Failure: its value goes to zero.
    Each outcome is then shifted by c["market"] (scenario multipliers on all drug values).
    """
    rate, shares = c.get("discount_rate", 0.12), c["shares_mn"]
    burn = c["burn_per_year_mn"]
    raise_mn = c.get("planned_raise_mn", 0.0)
    raise_price = c.get("raise_price", c["price"])
    new_shares = raise_mn / raise_price if raise_mn else 0.0
    cash_h = c["cash_mn"] - burn * HORIZON + raise_mn
    total_shares = shares * (1 + c.get("share_change", 0.0)) ** HORIZON + new_shares

    drugs = {d["name"]: d for d in c["drugs"]}
    key = drugs[c["catalyst"]["drug"]]
    p_success = c["catalyst"].get("success_prob")
    if p_success is None:
        p_success = PASS_RATE[key["stage"]]

    def pipeline(outcome):
        total = 0.0
        for d in drugs.values():
            if d is key:
                if outcome == "fail":
                    continue
                total += drug_value(d, rate, HORIZON, CHANCE_OF_APPROVAL[NEXT_STAGE[d["stage"]]])
            else:
                total += drug_value(d, rate, HORIZON)
        return total

    scenarios = {}
    for mname, m in c.get("market", {"Base": {"prob": 1.0, "drug_value_multiplier": 1.0}}).items():
        for outcome, p in (("success", p_success), ("fail", 1 - p_success)):
            value = max(cash_h, 0.0) + pipeline(outcome) * m["drug_value_multiplier"]
            scenarios[f"{outcome} / {mname}"] = {"prob": p * m["prob"], "price": value / total_shares, "divs": 0.0}

    facts = {"cash_at_horizon_mn": cash_h, "runway_quarters_now": runway_quarters(c["cash_mn"], burn),
             "catalyst_success_chance": p_success, "shares_at_horizon_mn": total_shares,
             "needs_cash_before_horizon": cash_h < 0}
    return scenarios, facts
