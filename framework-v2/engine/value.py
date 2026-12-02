"""Fair value today, compared with the market price: the one thing this system measures.

    python3 -m engine <TICKER | coverage/<T> | model.json> [--write]

FAIR VALUE PER SHARE TODAY (FV)
    FV = V3 / (1 + Ke)^3 + adjustments per share
    V3 = the company's value per share in 3 years (year-3 price plus the dividends paid on the way), from the engine
         model for its type: growth (FCF after stock pay x multiple), financial (tangible book x P/TBV),
         real_asset (AFFO x P/AFFO) or biotech (drug outcomes). The model's scenarios say what V3 can be.
    Ke = the cost of equity = risk-free rate + beta x equity risk premium + any premiums the model names
         (config/framework.yaml holds the market inputs; a model may set "beta" and "premiums" with a note).
    adjustments = optional one-off items in $M today (e.g. a haircut on cash a controlling holder keeps), per share.
So FV is the price today that would earn exactly the cost of equity if the model's 3-year value comes true.

MONTE CARLO (every company, the same way; seed 42, 10,000 paths)
    The analyst's scenarios (Bad -> Strong) are a ladder: each sits in the middle of its probability band and inputs
    are interpolated in a straight line between neighbours (clamped at Bad and Strong, the plausible extremes). Each
    path draws one position on the ladder for every input; the inputs move together through one common factor with
    correlation `monte_carlo.input_correlation` (1 = all inputs move with the scenario, 0 = each on its own). Each path
    is valued by the engine's own model. Optional shocks a model can switch on: "fx_vol" (a business reported in another
    currency), "contingent" (a cost that can't be estimated: lognormal, median_mn and p95_mn), "warrants" (exercised by
    the treasury method when the year-3 price is above the strike). Biotech: the engine's discrete drug outcomes.

THE ANSWER
    Fair value percentiles, the chance the stock is worth more than its price P(FV > price), the upside to the median
    fair value, which inputs move fair value most, and one verdict:
        UNDERVALUED     P(FV > price) >= verdict.undervalued_probability
        OVERVALUED      P(FV > price) <= verdict.overvalued_probability
        FAIRLY VALUED   in between
Research only, not advice.
"""
import copy
import json
import math
import pathlib
from statistics import NormalDist

import numpy as np

from . import biotech, financials, growth, real_assets
from .common import HORIZON, load_config

MODELS = {"growth": growth, "financial": financials, "biotech": biotech, "real_asset": real_assets}
STD = NormalDist()
MODEL_LEVEL = ("dividend_payout_of_fcf",)          # model-level inputs some models read; kept on every path


# ------------------------------------------------------------------------------------------------ cost of equity
def cost_of_equity(c, cfg):
    """(Ke, parts): risk-free + beta x ERP + the model's premiums."""
    v = cfg["valuation"]
    beta = c.get("beta", v["beta"])
    premiums = c.get("premiums", {}) or {}
    parts = {"risk_free_rate": v["risk_free_rate"], "beta": beta, "equity_risk_premium": v["equity_risk_premium"],
             **{f"premium_{k}": float(x) for k, x in premiums.items()}}
    ke = v["risk_free_rate"] + beta * v["equity_risk_premium"] + sum(float(x) for x in premiums.values())
    return ke, parts


def adjustments_per_share(c):
    adj = c.get("adjustments") or []
    if adj and not c.get("shares_mn"):
        raise ValueError("adjustments need shares_mn in the model")
    return sum(a["amount_mn"] for a in adj) / c["shares_mn"] if adj else 0.0


# ------------------------------------------------------------------------------------------------ one value
def _value_y3(c, scen_name):
    """(V3, year-3 price, shares at year 3) for one scenario of a model, from the engine model for its type."""
    scenarios, detail = MODELS[c["type"]].project(c)
    s = scenarios[scen_name]
    price = max(s["price"], 0.0)
    shares = c.get("shares_mn")
    if c["type"] == "growth":
        shares = [r for r in detail if r["scenario"] == scen_name][-1]["shares_mn"]
    return price + s.get("divs", 0.0), price, shares


def fair_value(c, cfg, v3, price3=None, shares3=None, fx=1.0, contingent_mn=None):
    """FV today from a year-3 value: warrants (treasury method above the strike), FX, discount, adjustments, reserve."""
    ke, _ = cost_of_equity(c, cfg)
    war = c.get("warrants")
    if war and price3 is not None and shares3 and price3 * fx > war["strike"]:
        diluted = (price3 * fx * shares3 + war["strike"] * war["count_mn"]) / (shares3 + war["count_mn"])
        v3 = v3 * fx - price3 * fx + diluted
    else:
        v3 = v3 * fx
    reserve = c["contingent"]["median_mn"] if contingent_mn is None and c.get("contingent") else (contingent_mn or 0.0)
    return v3 / (1 + ke) ** HORIZON + adjustments_per_share(c) - (reserve / c["shares_mn"] if reserve else 0.0)


def scenario_table(c, cfg):
    """Each scenario: chance, V3 and fair value today, Bad first (lowest V3)."""
    scenarios, _ = MODELS[c["type"]].project(c)
    rows = []
    for name, s in scenarios.items():
        v3, p3, sh = _value_y3(c, name)
        rows.append({"scenario": name, "prob": s["prob"], "value_y3": v3,
                     "fair_value": fair_value(c, cfg, v3, p3, sh)})
    return sorted(rows, key=lambda r: r["value_y3"])


# ------------------------------------------------------------------------------------------------ monte carlo
def ladder(c, cfg):
    """{input: (positions, values)} for every numeric scenario input, scenarios ordered Bad -> Strong by V3."""
    order = [r["scenario"] for r in scenario_table(c, cfg)]
    probs = [c["scenarios"][n]["prob"] for n in order]
    pos, acc = [], 0.0
    for p in probs:
        pos.append(acc + p / 2)
        acc += p
    keys = [k for k in c["scenarios"][order[0]] if k != "prob"
            and all(isinstance(c["scenarios"][n].get(k), (int, float)) for n in order)]
    return order, {k: (pos, [float(c["scenarios"][n][k]) for n in order]) for k in keys}


def _norm_cdf(x):
    return 0.5 * (1.0 + np.vectorize(math.erf)(x / math.sqrt(2.0)))


def simulate(c, cfg=None, n=None, seed=None):
    """Fair value distribution for one model. Returns a dict (see `summary`)."""
    cfg = cfg or load_config()
    mc = cfg["monte_carlo"]
    n = n or mc["paths"]
    seed = mc["seed"] if seed is None else seed
    rho = c.get("input_correlation", mc["input_correlation"])
    rng = np.random.default_rng(seed)
    price = c["price"]
    base = {k: v for k, v in c.items() if k != "scenarios"}
    fx_vol = c.get("fx_vol", 0.0)
    drivers, draws = [], {}

    if c["type"] == "biotech":                       # discrete drug outcomes: sample them by their chances
        scenarios, _ = biotech.project(c)
        names = list(scenarios)
        p = np.array([scenarios[k]["prob"] for k in names])
        idx = rng.choice(len(names), size=n, p=p / p.sum())
        v3s = [(max(scenarios[names[i]]["price"], 0.0) + scenarios[names[i]].get("divs", 0.0),
                max(scenarios[names[i]]["price"], 0.0), c.get("shares_mn")) for i in idx]
    else:
        order, lad = ladder(c, cfg)
        drivers = list(lad)
        common = rng.standard_normal(n)
        own = rng.standard_normal((n, len(drivers)))
        u = _norm_cdf(math.sqrt(rho) * common[:, None] + math.sqrt(1 - rho) * own)
        for j, k in enumerate(drivers):
            draws[k] = np.interp(u[:, j], *lad[k])
        v3s = []
        for i in range(n):
            inputs = {k: float(draws[k][i]) for k in drivers}
            m = {**base, "scenarios": {"P": {**c["scenarios"][order[-1]], **inputs, "prob": 1.0}}}
            v3s.append(_value_y3(m, "P"))
    fx = np.exp(-rng.normal(0.0, fx_vol, (n, HORIZON)).sum(axis=1)) if fx_vol else np.ones(n)
    cont = c.get("contingent")
    if cont:
        sigma = math.log(cont["p95_mn"] / cont["median_mn"]) / STD.inv_cdf(0.95)
        reserves = cont["median_mn"] * np.exp(sigma * rng.standard_normal(n))
    else:
        reserves = np.zeros(n)
    fv = np.array([fair_value(c, cfg, v3, p3, sh, float(fx[i]), float(reserves[i]))
                   for i, (v3, p3, sh) in enumerate(v3s)])
    return summary(c, cfg, fv, drivers, draws, reserves if cont else None, n, seed, rho)


def _rank(a):
    return np.argsort(np.argsort(a, kind="stable"), kind="stable").astype(float)


def summary(c, cfg, fv, drivers, draws, reserves, n, seed, rho):
    price = c["price"]
    ke, parts = cost_of_equity(c, cfg)
    q = np.percentile(fv, [10, 25, 50, 75, 90])
    p_under = float(np.mean(fv > price))
    vcfg = cfg["verdict"]
    verdict = ("UNDERVALUED" if p_under >= vcfg["undervalued_probability"] else
               "OVERVALUED" if p_under <= vcfg["overvalued_probability"] else "FAIRLY VALUED")
    sens = {k: float(np.corrcoef(_rank(draws[k]), _rank(fv))[0, 1]) if np.ptp(draws[k]) > 0 else 0.0
            for k in drivers}
    if reserves is not None:
        sens["contingent cost"] = float(np.corrcoef(_rank(reserves), _rank(fv))[0, 1])
    table = scenario_table(c, cfg)
    weighted = sum(r["prob"] * r["fair_value"] for r in table)
    warnings = MODELS[c["type"]].warnings(c, *MODELS[c["type"]].project(c))
    return {
        "ticker": c["ticker"], "name": c.get("name", c["ticker"]), "type": c["type"],
        "price": price, "price_date": c.get("price_date"),
        "fair_value": {"p10": float(q[0]), "p25": float(q[1]), "p50": float(q[2]), "mean": float(np.mean(fv)),
                       "p75": float(q[3]), "p90": float(q[4]), "scenario_weighted": weighted},
        "p_undervalued": p_under,
        "upside_to_median": float(q[2]) / price - 1,
        "verdict": verdict,
        "cost_of_equity": ke, "cost_of_equity_parts": parts,
        "adjustments_per_share": adjustments_per_share(c),
        "scenarios": table,
        "drivers": dict(sorted(sens.items(), key=lambda kv: -abs(kv[1]))),
        "monte_carlo": {"paths": n, "seed": seed, "input_correlation": rho,
                        "shocks": [s for s, on in (("fx", bool(c.get("fx_vol"))), ("contingent", bool(c.get("contingent"))),
                                                   ("warrants", bool(c.get("warrants")))) if on]},
        "warnings": warnings,
        "hold_reason": c.get("hold_reason"),
    }


def at_price(c, price, price_date):
    """A copy of the model re-priced (the board values every name at the latest close)."""
    d = copy.deepcopy(c)
    d["price"], d["price_date"] = price, price_date
    return d


# ------------------------------------------------------------------------------------------------ output
def _r(o, nd=4):
    if isinstance(o, float):
        return round(o, nd) if math.isfinite(o) else None
    if isinstance(o, dict):
        return {k: _r(v, nd) for k, v in o.items()}
    if isinstance(o, list):
        return [_r(v, nd) for v in o]
    return o


def card(s, c=None):
    """The fair value card (markdown) for one company: generated, never typed by hand."""
    f, pct = s["fair_value"], lambda x: f"{x * 100:+.1f}%"
    ke = s["cost_of_equity_parts"]
    prem = "".join(f" + {k.removeprefix('premium_')} {v:.2%}" for k, v in ke.items() if k.startswith("premium_"))
    L = [f"# {s['name']} ({s['ticker']}): {s['verdict']}", "",
         f"**Price ${s['price']:.2f} ({s['price_date']}) vs fair value ${f['p50']:.2f}** (median of "
         f"{s['monte_carlo']['paths']:,} simulations; 80% range ${f['p10']:.2f} to ${f['p90']:.2f}).", "",
         f"- Chance the stock is worth more than its price: **{s['p_undervalued']:.0%}**",
         f"- Upside to the median fair value: **{pct(s['upside_to_median'])}**",
         f"- Scenario-weighted fair value: ${f['scenario_weighted']:.2f}", ""]
    if s.get("hold_reason"):
        L += [f"**Open eligibility question:** {s['hold_reason']}", ""]
    L += ["| Fair value | P10 | P25 | Median | Mean | P75 | P90 |", "|---|---|---|---|---|---|---|",
          f"| per share | ${f['p10']:.2f} | ${f['p25']:.2f} | ${f['p50']:.2f} | ${f['mean']:.2f} | ${f['p75']:.2f} | "
          f"${f['p90']:.2f} |", "",
          "## Scenarios (bad case first)", "",
          "| Scenario | Chance | Value in 3 years (price + dividends) | Fair value today |", "|---|---|---|---|"]
    L += [f"| {r['scenario']} | {r['prob']:.0%} | ${r['value_y3']:.2f} | ${r['fair_value']:.2f} |" for r in s["scenarios"]]
    L += ["", "## What moves fair value most", "", "| Input | Rank correlation with fair value |", "|---|---|"]
    L += [f"| {k} | {v:+.2f} |" for k, v in s["drivers"].items()] or ["| (discrete outcomes) | — |"]
    L += ["", "## How it is measured", "",
          f"- Fair value today = value in 3 years ÷ (1 + {s['cost_of_equity']:.2%})³"
          + (f" {'+' if s['adjustments_per_share'] >= 0 else '−'} adjustments ${abs(s['adjustments_per_share']):.2f} a share"
             if s["adjustments_per_share"] else "") + ".",
          f"- Cost of equity {s['cost_of_equity']:.2%} = risk-free {ke['risk_free_rate']:.2%} + beta {ke['beta']:.2f} × "
          f"equity risk premium {ke['equity_risk_premium']:.2%}{prem}.",
          f"- Monte Carlo: {s['monte_carlo']['paths']:,} paths, seed {s['monte_carlo']['seed']}, inputs drawn along the "
          f"scenario ladder with correlation {s['monte_carlo']['input_correlation']:.2f}"
          + (f"; shocks: {', '.join(s['monte_carlo']['shocks'])}" if s["monte_carlo"]["shocks"] else "") + "."]
    if c is not None:
        for a in c.get("adjustments") or []:
            L.append(f"- Adjustment: {a['label']} (${a['amount_mn']:,.2f}M).")
        if c.get("contingent"):
            L.append(f"- Contingent cost: {c['contingent']['label']} (median ${c['contingent']['median_mn']}M, "
                     f"P95 ${c['contingent']['p95_mn']}M).")
    if s["warnings"]:
        L += ["", "## Model warnings", ""] + [f"- {w}" for w in s["warnings"]]
    L += ["", f"Inputs: `coverage/{s['ticker']}/model.json`; every source: `coverage/{s['ticker']}/sources.md`. Scenario "
          "chances, multiples and the cost-of-equity inputs are judgment.", "",
          f"*Generated by `python3 terminal.py value {s['ticker']}`. Research, not personal financial advice.*", ""]
    return "\n".join(L)


def write(folder, s, c):
    folder = pathlib.Path(folder)
    (folder / "fair_value.json").write_text(json.dumps(_r(s), indent=2) + "\n")
    (folder / "fair_value.md").write_text(card(s, c))
