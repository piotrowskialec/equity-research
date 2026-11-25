"""Biotech: value each drug by its chance of reaching market, plus cash, minus burn.

Value of one drug = peak sales x sales multiple x (1 - royalties) x chance of approval
                    / (1 + r) ^ years to approval  -  development cost still to spend after year 3.
Company value at year 3 = cash at year 3 (after burn and any raise; a shortfall is subtracted, as if
raised at fair value) + sum of drug values, floored at zero.

The catalyst splits the key drug into success / fail. The two branches always average back to the
drug's unconditional value (chance after success = chance now / chance of success), so a better or
worse chance entered for a drug moves the value in the right direction.

Default pass rates per stage are industry averages. Source: BIO, Informa Pharma Intelligence
and QLS, "Clinical Development Success Rates 2011-2020" (2021): Phase 1 -> 2: 52.0%,
Phase 2 -> 3: 28.9%, Phase 3 -> filing: 57.8%, filing -> approval: 90.6%. Multiplying them gives
the chance of approval from each stage (Phase 1: 7.9%, Phase 2: 15.1%, Phase 3: 52.4%).
Oncology runs lower than average. Check the report before relying on these; override per drug
when you have better evidence.
"""
from datetime import date

from .common import HORIZON, load_config

# Single source: config/framework.yaml (biotech_defaults). Edit the numbers there, not here.
_DEFAULTS = load_config()["biotech_defaults"]
PASS_RATE = {**_DEFAULTS["pass_rate"], "approved": 1.0}
DEFAULT_DISCOUNT_RATE = _DEFAULTS["discount_rate"]
DEFAULT_SALES_MULTIPLE = _DEFAULTS["sales_multiple"]
NEXT_STAGE = {"phase1": "phase2", "phase2": "phase3", "phase3": "filed", "filed": "approved", "approved": "approved"}


def _chance_of_approval(stage):
    p = 1.0
    while stage != "approved":
        p *= PASS_RATE[stage]
        stage = NEXT_STAGE[stage]
    return p


CHANCE_OF_APPROVAL = {k: _chance_of_approval(k) for k in PASS_RATE}


def chance_now(d):
    """Chance of approval from today: the drug's own evidence-based figure, else the industry average."""
    return d.get("chance", CHANCE_OF_APPROVAL[d["stage"]])


def drug_value(d, rate, years_ahead=0.0, chance=None):
    """Risk-adjusted value ($M) of one drug, seen from `years_ahead` years in the future.

    Development cost after year 3 (cost_after_year3_mn, at face value) is subtracted whenever the
    drug is still in the model. A failed key drug drops out with its cost. Other drugs pay it in
    full, ignoring the chance they stop early: a conservative choice.
    """
    p = chance if chance is not None else chance_now(d)
    years_left = max(d["years_to_approval"] - years_ahead, 0.0)
    gross = d["peak_sales_mn"] * d.get("sales_multiple", DEFAULT_SALES_MULTIPLE) * (1 - d.get("royalty", 0.0)) * p / (1 + rate) ** years_left
    return gross - d.get("cost_after_year3_mn", 0.0)


def runway_quarters(cash_mn, burn_per_year_mn):
    return float("inf") if burn_per_year_mn <= 0 else cash_mn / (burn_per_year_mn / 4)


def project(c):
    """Scenarios at the 3-year horizon are built from the outcome of the main catalyst.

    c["catalyst"]: {"drug": name, "success_prob": optional override}
    Success: that drug moves one stage on. Failure: its value goes to zero.
    Each outcome is then shifted by c["market"] (scenario multipliers on all drug values).
    """
    rate, shares = c.get("discount_rate", DEFAULT_DISCOUNT_RATE), c["shares_mn"]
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
    if not 0 < p_success <= 1:
        raise ValueError("catalyst success chance must be in (0, 1]")
    # After success the key drug's chance rises so that success x fail averages back to today's chance.
    chance_after_success = min(chance_now(key) / p_success, 1.0)

    def pipeline(outcome):
        total = 0.0
        for d in drugs.values():
            if d is key:
                if outcome == "fail":
                    continue          # program stops: no value, no further cost
                total += drug_value(d, rate, HORIZON, chance_after_success)
            else:
                total += drug_value(d, rate, HORIZON)
        return total

    scenarios = {}
    for mname, m in c.get("market", {"Base": {"prob": 1.0, "drug_value_multiplier": 1.0}}).items():
        for outcome, p in (("success", p_success), ("fail", 1 - p_success)):
            # A cash shortfall is subtracted (as if raised at fair value); the share can't go below zero.
            value = max(cash_h + pipeline(outcome) * m["drug_value_multiplier"], 0.0)
            scenarios[f"{outcome} / {mname}"] = {"prob": p * m["prob"], "price": value / total_shares, "divs": 0.0}

    facts = {"cash_at_horizon_mn": cash_h, "runway_quarters_now": runway_quarters(c["cash_mn"], burn),
             "catalyst_success_chance": p_success, "shares_at_horizon_mn": total_shares,
             "needs_cash_before_horizon": cash_h < 0, "chance_after_success": chance_after_success}
    return scenarios, facts


def warnings(c, scenarios, facts):
    out = []
    if facts["needs_cash_before_horizon"]:
        out.append(f"CRITICAL: runs out of cash before year 3 (short {-facts['cash_at_horizon_mn']:.0f}M). The shortfall "
                   "is subtracted as if raised at fair value; real raises come at a discount. Enter planned_raise_mn "
                   "and raise_price.")
    if chance_now({d["name"]: d for d in c["drugs"]}[c["catalyst"]["drug"]]) > facts["catalyst_success_chance"] + 1e-12:
        out.append("CRITICAL: the key drug's chance of approval is higher than its chance of passing the catalyst.")
    for d in c["drugs"]:
        if d["stage"] != "approved" and "cost_after_year3_mn" not in d:
            out.append(f"{d['name']}: development cost after year 3 not entered (value overstated if trials continue).")
        if "chance" in d and "chance_source" not in d:
            out.append(f"CRITICAL: {d['name']}: chance of approval overridden without chance_source.")
    try:
        date.fromisoformat(c.get("catalyst", {}).get("date", ""))
    except ValueError:
        out.append("CRITICAL: catalyst date missing or not YYYY-MM-DD.")
    return out
