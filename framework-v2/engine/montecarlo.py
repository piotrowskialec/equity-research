"""Core Monte Carlo for growth-type models: python3 -m engine.montecarlo <TICKER | coverage/<T> | model.json>

v2.1, added 2026-12-02. Promotes the one-off coverage/SBC/monte_carlo.py (2026-12-01) into the engine, driven by the
model's own "mc_config" block, with numpy and the standard library only (the one-off needed scipy, which is not in
requirements.txt). Deterministic: N paths from numpy.random.default_rng(seed) (seed 42 unless the model says
otherwise) in a fixed draw order, so two runs write byte-identical files.

Per path:
  1. Correlated drivers. mc_config.drivers gives each driver's marginal ("triangular": low/mode/high;
     "truncnorm": mean/sd/low/high) and the model field it replaces (growth_y1, growth_y3, margin_y3, multiple_y3,
     share_change). Standard normals are correlated by the Cholesky factor of mc_config.correlation and mapped through
     each marginal's inverse CDF (a Gaussian copula). A matrix that is not positive definite is refused.
  2. The engine's own growth model (engine.growth.project) values the path: same cash build-up, buybacks at the
     modelled price and glide paths as the deterministic run.
  3. Independent shocks: FX (yearly log change ~ N(0, fx_vol); every USD value scales by exp(-sum), a yen business
     reported in dollars) and a stochastic contingent liability (lognormal with median = fmv_config base and 95th
     percentile = fmv_config p95; omitted when the model has none).
  4. Year-3 price = (engine price - reserve / year-3 shares) x FX; warrants exercised by the treasury stock method
     when that price is above the strike. FMV_0 = engine.fmv.waterfall on the path (EBIT margin mapped from the path's
     FCF margin along the scenarios' fmv_config ebit margins), with the same conditional dilution.
Outputs (coverage/<T>/monte_carlo_summary.json and monte_carlo_paths.csv): year-3 price and FMV_0 distributions (P5,
P10, P25, P50, mean, P75, P90, P95, CVaR 5%), P(FMV_0 > price), P(3-year IRR >= hurdle), P(loss > 25%), Spearman
sensitivity, one-at-a-time swings, the reconciliation with the engine and a CALIBRATION WARNING whenever the
deterministic Base case sits outside the 40th-60th percentile of the simulated year-3 prices (or of FMV_0).
Research only, not advice.
"""
import csv
import io
import json
import math
import pathlib
import sys
from statistics import NormalDist

import numpy as np

from . import fmv, growth
from .__main__ import model_path, run
from .common import HORIZON, load_config

STD = NormalDist()
CALIBRATION_BAND = (40.0, 60.0)
MAPS = {"g1": "growth_y1", "g3": "growth_y3"}


# ---------------------------------------------------------------------------------------------- distributions
def norm_cdf(x):
    return 0.5 * (1.0 + math.erf(x / math.sqrt(2.0)))


def norm_ppf(u):
    return STD.inv_cdf(min(max(u, 1e-15), 1 - 1e-15))


def ppf(spec, u):
    """Inverse CDF of a driver's marginal at the uniforms u (numpy array)."""
    kind = spec["dist"]
    if kind == "triangular":
        a, m, b = spec["low"], spec["mode"], spec["high"]
        fc = (m - a) / (b - a)
        return np.where(u < fc, a + np.sqrt(u * (b - a) * (m - a)), b - np.sqrt((1 - u) * (b - a) * (b - m)))
    if kind == "truncnorm":
        mu, sd, lo, hi = spec["mean"], spec["sd"], spec["low"], spec["high"]
        pa, pb = norm_cdf((lo - mu) / sd), norm_cdf((hi - mu) / sd)
        return np.array([mu + sd * norm_ppf(pa + x * (pb - pa)) for x in u])
    raise ValueError(f"unknown distribution {kind!r} (use triangular or truncnorm)")


def describe(x):
    x = np.asarray(x, dtype=float)
    q = np.percentile(x, [5, 10, 25, 50, 75, 90, 95])
    m, sd = float(np.mean(x)), float(np.std(x, ddof=1))
    m2, m3 = float(np.mean((x - m) ** 2)), float(np.mean((x - m) ** 3))
    tail = x[x <= q[0]]
    return {"mean": m, "std": sd, "skewness": m3 / m2 ** 1.5 if m2 > 0 else 0.0,
            "p5": float(q[0]), "p10": float(q[1]), "p25": float(q[2]), "p50": float(q[3]),
            "p75": float(q[4]), "p90": float(q[5]), "p95": float(q[6]),
            "cvar_5pct": float(tail.mean()) if tail.size else float(q[0])}


def spearman(a, b):
    ra = np.argsort(np.argsort(a, kind="stable"), kind="stable").astype(float)
    rb = np.argsort(np.argsort(b, kind="stable"), kind="stable").astype(float)
    return float(np.corrcoef(ra, rb)[0, 1])


def percentile_of(x, v):
    """Share of x at or below v, in percent."""
    return float(np.mean(np.asarray(x) <= v + 1e-12) * 100)


# ---------------------------------------------------------------------------------------------- one path
def _base(model):
    # dividend_payout_of_fcf added 2026-12-02 (GNTX): without it a dividend payer's paths kept the cash it pays out.
    return {k: model[k] for k in ("price", "shares_mn", "net_debt_mn", "revenue0_mn", "fcf0_mn",
                                  "dividend_payout_of_fcf") if k in model}


def project_path(base, inputs):
    """The engine's growth model on one path: (year-3 price, rows, dividends paid per share over the 3 years)."""
    c = {**base, "scenarios": {"P": {"prob": 1.0, **inputs}}}
    scen, rows = growth.project(c)
    return max(scen["P"]["price"], 0.0), rows, scen["P"].get("divs", 0.0)


def ebit_map(model):
    """(fcf margins, ebit margins) along the scenarios, sorted, for mapping a path's FCF margin to an EBIT margin."""
    fc = model["fmv_config"]
    pts = sorted((model["scenarios"][n]["margin_y3"], fc["scenarios"][n]["ebit_margin_y3"]) for n in model["scenarios"])
    return [p[0] for p in pts], [p[1] for p in pts]


def value_path(model, base, inputs, fx=1.0, reserve=0.0, haircut=None, ke=None, emap=None):
    """(year-3 value, FMV_0, warrants exercised, year-3 row, value at constant FX, value after FX) for one set of
    driver values. The year-3 value is the engine's basis: the year-3 price plus the dividends paid over the 3 years
    (0 for a company that pays none, so SBC's paths are unchanged)."""
    fc = model.get("fmv_config")
    p_const, rows, divs = project_path(base, inputs)
    y3 = rows[-1]
    war = (fc or {}).get("warrants") or {}
    p_fx = max(p_const - reserve / y3["shares_mn"], 0.0) * fx
    exercised = bool(war) and p_fx > war["strike"]          # warrants follow the price, not the dividends
    price_y3 = ((p_fx * y3["shares_mn"] + war["strike"] * war["count_mn"]) / (y3["shares_mn"] + war["count_mn"])
                if exercised else p_fx) + divs * fx
    p_const, p_fx = p_const + divs, p_fx + divs * fx
    fmv0 = None
    if fc:
        emap = emap or ebit_map(model)
        ke = ke if ke is not None else fmv.ke_of(fc)[0]
        w = fmv.waterfall(fc, shares=model["shares_mn"], fcfs=[r["fcf_mn"] for r in rows], revenue3=y3["revenue_mn"],
                          multiple3=inputs["multiple_y3"],
                          ebit_margin3=float(np.interp(inputs["margin_y3"], *emap)),
                          y3_price=p_fx, ke=ke, haircut=fc["cash_haircut"] if haircut is None else haircut,
                          reserve=reserve, fx=fx)
        fmv0 = w["fmv0"]
    return price_y3, fmv0, exercised, y3, p_const, p_fx


# ---------------------------------------------------------------------------------------------- simulation
def simulate(model, cfg=None, n=None, seed=None):
    """The full simulation. Returns (summary dict, paths as a list of dicts)."""
    if model.get("type") != "growth" or "mc_config" not in model:
        raise ValueError(f"{model.get('ticker')}: the core Monte Carlo needs a growth model with an mc_config block")
    cfg = cfg or load_config()
    mc, fc = model["mc_config"], model.get("fmv_config")
    n = n or mc.get("iterations", 10_000)
    seed = mc.get("seed", 42) if seed is None else seed
    order = mc["correlation"]["order"]
    corr = np.array(mc["correlation"]["matrix"], dtype=float)
    if corr.shape != (len(order), len(order)) or not np.allclose(corr, corr.T):
        raise ValueError("mc_config.correlation must be a symmetric matrix matching its order")
    chol = np.linalg.cholesky(corr)                   # raises LinAlgError if not positive definite
    hurdle, floor = cfg["targets"]["buy_return_per_year"], cfg["targets"]["min_compounded_return_per_year"]
    price0 = model["price"]
    base = _base(model)

    rng = np.random.default_rng(seed)
    z = rng.standard_normal((n, len(order))) @ chol.T          # draw order as in the 2026-12-01 one-off
    u = np.array([[norm_cdf(v) for v in row] for row in z])
    draws = {d: ppf(mc["drivers"][d], u[:, i]) for i, d in enumerate(order)}
    fx_logs = rng.normal(0.0, mc.get("fx_vol", 0.0), (n, HORIZON))
    fx_factor = np.exp(-fx_logs.sum(axis=1))
    cl = (fc or {}).get("contingent_liability") or {}
    if cl.get("base_mn") and cl.get("p95_mn"):
        sigma = math.log(cl["p95_mn"] / cl["base_mn"]) / STD.inv_cdf(0.95)
        reserves = cl["base_mn"] * np.exp(sigma * rng.standard_normal(n))
    else:
        sigma, reserves = None, np.zeros(n)

    ke = fmv.ke_of(fc)[0] if fc else None
    emap = ebit_map(model) if fc else None
    field = {d: MAPS.get(d, mc["drivers"][d].get("maps_to", d)) for d in order}
    # Inputs no driver draws keep the base scenario's value (2026-12-02: a partial mc_config raised KeyError).
    base_name = (fc or {}).get("base_scenario", "Expected")
    if base_name not in model["scenarios"]:
        base_name = next(iter(model["scenarios"]))
    fixed = {k: v for k, v in model["scenarios"][base_name].items() if k != "prob"}
    paths = []
    for i in range(n):
        inputs = {**fixed, **{field[d]: float(draws[d][i]) for d in order}}
        p3, f0, ex, y3, p_const, p_fx = value_path(model, base, inputs, float(fx_factor[i]), float(reserves[i]),
                                                   ke=ke, emap=emap)
        paths.append({"path": i + 1, **{d: float(draws[d][i]) for d in order}, "fx_factor": float(fx_factor[i]),
                      "reserve_mn": float(reserves[i]), "revenue_y3_mn": y3["revenue_mn"], "fcf_y3_mn": y3["fcf_mn"],
                      "net_debt_y3_mn": y3["net_debt_mn"], "shares_y3_mn": y3["shares_mn"],
                      "price_y3_const_fx": p_const, "price_y3_fx": p_fx, "warrants_exercised": int(ex),
                      "price_y3": p3, "fmv0": f0 if f0 is not None else float("nan"),
                      "cagr_3y": (max(p3, 1e-9) / price0) ** (1 / HORIZON) - 1})

    p3 = np.array([p["price_y3"] for p in paths])
    cagr = np.array([p["cagr_3y"] for p in paths])
    f0 = np.array([p["fmv0"] for p in paths]) if fc else None

    scen, detail, r = run(model, cfg)
    # The engine's year-3 value per scenario: price plus dividends (summarize's basis), so the calibration compares like
    # with like for a dividend payer (fixed 2026-12-02).
    scen_prices = {row["scenario"]: row["price"] + scen[row["scenario"]].get("divs", 0.0)
                   for row in detail if row["year"] == HORIZON}
    base_price = scen_prices.get(base_name)
    pct_price = percentile_of(p3, base_price) if base_price is not None else None
    calibration = {"band": list(CALIBRATION_BAND), "base_scenario": base_name,
                   "base_price_y3": base_price, "base_price_percentile": pct_price, "warnings": []}
    if pct_price is not None and not CALIBRATION_BAND[0] <= pct_price <= CALIBRATION_BAND[1]:
        calibration["warnings"].append(
            f"CALIBRATION WARNING: the deterministic {base_name} case's year-3 price ({base_price:.2f}) sits at "
            f"percentile {pct_price:.1f} of the simulated year-3 prices, outside the {CALIBRATION_BAND[0]:.0f}-"
            f"{CALIBRATION_BAND[1]:.0f} band: the {base_name} case is not the middle outcome")
    if fc and "fmv" in r:
        fb = r["fmv"]["fmv0_base"]
        pct_f = percentile_of(f0, fb)
        calibration.update({"base_fmv0": fb, "base_fmv0_percentile": pct_f})
        if not CALIBRATION_BAND[0] <= pct_f <= CALIBRATION_BAND[1]:
            calibration["warnings"].append(
                f"CALIBRATION WARNING: the deterministic {base_name} FMV_0 ({fb:.2f}) sits at percentile "
                f"{pct_f:.1f} of the simulated FMV_0, outside the {CALIBRATION_BAND[0]:.0f}-"
                f"{CALIBRATION_BAND[1]:.0f} band")

    sens_targets = {"price_y3": p3} | ({"fmv0": f0} if fc else {})
    drivers = order + ["fx_factor"] + (["reserve_mn"] if sigma is not None else [])
    col = {d: np.array([p[d] for p in paths]) for d in drivers}
    sens = {t: {d: spearman(col[d], v) for d in drivers} for t, v in sens_targets.items()}
    ranking = sorted(drivers, key=lambda d: -abs(sens["price_y3"][d]))

    med = {d: float(np.median(draws[d])) for d in order}
    med_inputs = {**fixed, **{field[d]: med[d] for d in order}}
    p_med = value_path(model, base, med_inputs, ke=ke, emap=emap)[0]
    swing = {}
    for d in order:
        lo_v, hi_v = np.percentile(draws[d], [10, 90])
        lo = value_path(model, base, {**med_inputs, field[d]: float(lo_v)}, ke=ke, emap=emap)[0]
        hi = value_path(model, base, {**med_inputs, field[d]: float(hi_v)}, ke=ke, emap=emap)[0]
        swing[d] = {"p10_input": float(lo_v), "p90_input": float(hi_v), "price_at_p10": lo, "price_at_p90": hi,
                    "range": abs(hi - lo)}

    probs = {
        "p_price_y3_above_current": float(np.mean(p3 > price0)),
        "p_irr_at_or_above_hurdle": float(np.mean(cagr >= hurdle)),
        "p_cagr_at_or_above_compounded_floor": float(np.mean(cagr >= floor)),
        "p_loss_more_than_25pct": float(np.mean(p3 < 0.75 * price0)),
        "p_loss_more_than_50pct": float(np.mean(p3 < 0.50 * price0)),
        "p_loss_at_least_real_drawdown": float(np.mean(p3 / price0 - 1 <= model.get("worst_drawdown_2y", -1.0))),
    }
    if fc:
        probs["p_fmv0_above_price"] = float(np.mean(f0 > price0))
    vs_price = None
    if fc:
        factor = ((1 + ke) / (1 + hurdle)) ** HORIZON
        vs_price = {"price": price0, "buy_below_factor": factor,
                    **{k: {"fmv0": float(v), "margin_of_safety": 1 - price0 / float(v), "buy_below": float(v) * factor}
                       for k, v in (("p50", np.median(f0)), ("mean", np.mean(f0)))}}
    summary = {
        "ticker": model["ticker"], "price": price0, "price_date": model.get("price_date"), "horizon_years": HORIZON,
        "engine": "engine/montecarlo.py (v2.1)", "iterations": n, "seed": seed,
        "value_basis": "year-3 price plus dividends paid over the 3 years (the engine's basis); price_y3 below is that value",
        "rng": f"numpy.random.default_rng({seed})",
        "hurdle_return_per_year": hurdle, "compounded_floor_per_year": floor,
        "inputs": {d: mc["drivers"][d] for d in order} | {"fx_vol": mc.get("fx_vol", 0.0)},
        "input_sample_means": {d: float(np.mean(draws[d])) for d in order} | {"fx_factor": float(fx_factor.mean())},
        "correlation_matrix": {"order": order, "matrix": corr.tolist()},
        "contingent_liability": ({"distribution": "lognormal", "median_mn": cl["base_mn"], "p95_mn": cl["p95_mn"],
                                  "sigma": sigma, "sample_mean_mn": float(reserves.mean()),
                                  "share_at_or_above_bear": (float(np.mean(reserves >= cl["bear_mn"]))
                                                             if cl.get("bear_mn") else None),
                                  "label": cl.get("label", "")} if sigma is not None else None),
        "warrants": ({**fc["warrants"], "share_of_paths_exercised": float(np.mean([p["warrants_exercised"]
                                                                                    for p in paths]))}
                     if fc and fc.get("warrants") else None),
        "ke": ke,
        "price_y3": describe(p3),
        "cagr_3y": describe(cagr),
        "fmv0": describe(f0) if fc else None,
        "fmv0_vs_price": vs_price,
        "probabilities": probs,
        "spearman": sens,
        "sensitivity_ranking": ranking,
        "one_at_a_time_swing": {"price_all_medians": p_med, "drivers": swing},
        "calibration": calibration,
        "reconciliation": {
            "engine_rating": r["decision"]["rating"],
            "engine_scenario_prices_y3": scen_prices,
            "engine_expected_value_y3": r["expected_value_at_horizon"],
            "engine_expected_return_per_year": r["expected_return_per_year"],
            "engine_compounded_return_per_year": r["compounded_return_per_year"],
            "engine_buy_below": r["buy_below"],
            "engine_fmv0_base": r.get("fmv", {}).get("fmv0_base"),
            "engine_fmv0_weighted": r.get("fmv", {}).get("fmv0_weighted"),
            "mc_percentile_of_engine_scenarios": {k: percentile_of(p3, v) for k, v in scen_prices.items()},
            "mc_buy_below_equivalent": float(np.mean(p3) / (1 + hurdle) ** HORIZON),
            "mc_compounded_return_per_year": float(np.exp(np.mean(np.log(np.clip(p3, 1e-9, None) / price0))
                                                          / HORIZON) - 1),
        },
    }
    return summary, paths


def _round(o, nd=6):
    if isinstance(o, float):
        return round(o, nd) if math.isfinite(o) else None
    if isinstance(o, dict):
        return {k: _round(v, nd) for k, v in o.items()}
    if isinstance(o, list):
        return [_round(v, nd) for v in o]
    return o


def write(folder, summary, paths):
    """monte_carlo_summary.json and monte_carlo_paths.csv, rounded so reruns are byte-identical."""
    folder = pathlib.Path(folder)
    (folder / "monte_carlo_summary.json").write_text(json.dumps(_round(summary), indent=2) + "\n")
    buf = io.StringIO()
    w = csv.DictWriter(buf, fieldnames=list(paths[0]), lineterminator="\n")
    w.writeheader()
    for p in paths:
        w.writerow({k: (f"{v:.6f}" if isinstance(v, float) else v) for k, v in p.items()})
    (folder / "monte_carlo_paths.csv").write_text(buf.getvalue())


def render(s):
    f = lambda x: "n/a" if x is None else f"{x:.2f}"  # noqa: E731
    L = [f"{s['ticker']} Monte Carlo (engine/montecarlo.py): {s['iterations']:,} paths, seed {s['seed']}, price "
         f"{s['price']} on {s['price_date']}"]
    for key, label in (("price_y3", "Year-3 price"), ("fmv0", "FMV_0")):
        d = s.get(key)
        if d:
            L.append(f"{label:13s} P5 {d['p5']:.2f} P10 {d['p10']:.2f} P25 {d['p25']:.2f} P50 {d['p50']:.2f} "
                     f"mean {d['mean']:.2f} P75 {d['p75']:.2f} P90 {d['p90']:.2f} P95 {d['p95']:.2f} "
                     f"CVaR 5% {d['cvar_5pct']:.2f}")
    L.append("Probabilities: " + ", ".join(f"{k} {v:.1%}" for k, v in s["probabilities"].items()))
    L.append("Spearman vs year-3 price: " + ", ".join(
        f"{d} {s['spearman']['price_y3'][d]:+.3f}" for d in s["sensitivity_ranking"]))
    c = s["calibration"]
    L.append(f"Calibration: {c['base_scenario']} year-3 price {f(c['base_price_y3'])} at percentile "
             f"{c['base_price_percentile']:.1f}"
             + (f"; FMV_0 {f(c.get('base_fmv0'))} at percentile {c['base_fmv0_percentile']:.1f}" if "base_fmv0" in c else ""))
    L += c["warnings"]
    return L


def main(argv):
    if len(argv) != 2:
        sys.exit("usage: python3 -m engine.montecarlo <TICKER | coverage/<TICKER> | model.json>")
    path = model_path(argv[1])
    model = json.loads(pathlib.Path(path).read_text())
    summary, paths = simulate(model)
    write(pathlib.Path(path).parent, summary, paths)
    for line in render(summary):
        print(line)
    folder = pathlib.Path(path).resolve().parent
    try:
        folder = folder.relative_to(pathlib.Path(__file__).resolve().parent.parent)
    except ValueError:
        pass
    print(f"Wrote {folder / 'monte_carlo_summary.json'} and {folder / 'monte_carlo_paths.csv'}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
