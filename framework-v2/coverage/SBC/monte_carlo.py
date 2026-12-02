#!/usr/bin/env python3
"""Monte Carlo robustness layer for the SBC 3-year engine valuation.

    cd framework-v2 && python3 coverage/SBC/monte_carlo.py

Reproducible: N = 10,000 paths, numpy.random.default_rng(42), fixed draw order. Reads
coverage/SBC/model.json (base inputs) and config/framework.yaml (hurdles). Every path is valued with
the engine's own growth model (engine.growth.project), so cash build-up, buybacks at the modelled price
and the margin / multiple glide paths are identical to the deterministic run. On top of the engine it
adds three things the scenarios hold fixed: USD/JPY translation, the $11.50 warrants and a continuous
spread of inputs.

Drivers (calibration and sources: coverage/SBC/sources.md):
  g1, g3        revenue growth in year 1 and year 3 (year 2 interpolated, as in the engine); triangular,
                anchored to the engine scenarios (Bad -15% / Strong +20% in year 1) and FY2025's -15.5%
  margin_y3     year-3 FCF margin after stock pay; truncated normal, mean set to the engine's
                probability-weighted 20.0%, bounds 6%-32% (FY2025 13.4%, 9M 2026 32.5%)
  multiple_y3   year-3 EV / FCF after stock pay; truncated normal, mean = the engine's weighted 8.6x,
                bounds 4.0x (the 2026-05-18 trough was 4.48x EV / net income) to 15x (below the LSEG
                peer forward P/E average of 17.4: control, related-party pricing and illiquidity discount)
  share_change  yearly net share change; truncated normal, -0.5% mean (2025 buyback yield 1.13%), -2%..+1%
  fx            yearly USD/JPY log change ~ N(0, 8.97%) (Massive C:USDJPY realized volatility,
                2024-12-02..2026-11-30); every USD value (operations and cash) scales by exp(-sum)
The first five are drawn as correlated standard normals (Cholesky factor of CORR below: a weak year 1
comes with lower margins and a lower multiple) and mapped through each marginal's inverse CDF
(a Gaussian copula). FX is drawn independently.
Warrants: 12,134,375 at $11.50, expiring about October 2029 (10-Q Note 15); exercised by the treasury
method whenever the year-3 USD price is above $11.50.
Output: coverage/SBC/monte_carlo_summary.json and coverage/SBC/monte_carlo_paths.csv.
Research only, not advice.
"""
import json
import pathlib
import sys

import numpy as np
import pandas as pd
from scipy import stats

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent.parent
sys.path.insert(0, str(ROOT))

from engine import growth  # noqa: E402
from engine.__main__ import run  # noqa: E402
from engine.common import HORIZON, load_config  # noqa: E402

N = 10_000
SEED = 42
FX_VOL = 0.0897                      # Massive C:USDJPY realized annual volatility (sources.md, FX)
WARRANTS_MN, STRIKE = 12.134375, 11.50
DRIVERS = ["g1", "g3", "margin_y3", "multiple_y3", "share_change"]
CORR = np.array([
    # g1    g3    margin mult  shares
    [1.00, 0.60, 0.60, 0.40, 0.00],   # g1
    [0.60, 1.00, 0.50, 0.40, 0.00],   # g3
    [0.60, 0.50, 1.00, 0.30, -0.30],  # margin_y3 (more cash -> more buybacks, i.e. a lower share change)
    [0.40, 0.40, 0.30, 1.00, 0.00],   # multiple_y3
    [0.00, 0.00, -0.30, 0.00, 1.00],  # share_change
])


def triangular(lo, mode, hi):
    return stats.triang(c=(mode - lo) / (hi - lo), loc=lo, scale=hi - lo)


def truncnorm(mu, sd, lo, hi):
    return stats.truncnorm((lo - mu) / sd, (hi - mu) / sd, loc=mu, scale=sd)


MARGINALS = {
    "g1": ("triangular(-20%, +10%, +25%)", triangular(-0.20, 0.10, 0.25)),
    "g3": ("triangular(-6%, +5%, +12%)", triangular(-0.06, 0.05, 0.12)),
    "margin_y3": ("truncated normal(20%, 6%) on [6%, 32%]", truncnorm(0.20, 0.06, 0.06, 0.32)),
    "multiple_y3": ("truncated normal(8.6x, 2.6x) on [4.0x, 15.0x]", truncnorm(8.6, 2.6, 4.0, 15.0)),
    "share_change": ("truncated normal(-0.5%, 0.6%) on [-2%, +1%]", truncnorm(-0.005, 0.006, -0.02, 0.01)),
}


def value_path(base, g1, g3, margin, mult, sc):
    """The engine's growth model on one path: (year-3 price, year-3 row)."""
    c = {**base, "scenarios": {"P": {"prob": 1.0, "growth_y1": g1, "growth_y3": g3, "margin_y3": margin,
                                     "multiple_y3": mult, "share_change": sc}}}
    scen, rows = growth.project(c)
    return max(scen["P"]["price"], 0.0), rows[-1]


def describe(x):
    q = np.percentile(x, [5, 10, 25, 50, 75, 90, 95])
    return {"mean": float(np.mean(x)), "std": float(np.std(x, ddof=1)), "skewness": float(stats.skew(x)),
            "p5": float(q[0]), "p10": float(q[1]), "p25": float(q[2]), "p50": float(q[3]),
            "p75": float(q[4]), "p90": float(q[5]), "p95": float(q[6])}


def main():
    model = json.loads((HERE / "model.json").read_text())
    cfg = load_config()
    hurdle = cfg["targets"]["buy_return_per_year"]
    floor = cfg["targets"]["min_compounded_return_per_year"]
    price0 = model["price"]
    base = {k: model[k] for k in ("price", "shares_mn", "net_debt_mn", "revenue0_mn", "fcf0_mn")}

    rng = np.random.default_rng(SEED)
    L = np.linalg.cholesky(CORR)                      # raises if CORR is not positive definite
    z = rng.standard_normal((N, len(DRIVERS))) @ L.T   # correlated standard normals
    u = stats.norm.cdf(z)
    draws = {d: MARGINALS[d][1].ppf(u[:, i]) for i, d in enumerate(DRIVERS)}
    fx_logs = rng.normal(0.0, FX_VOL, (N, HORIZON))   # yearly USD/JPY log changes (+ = weaker yen)
    fx_factor = np.exp(-fx_logs.sum(axis=1))

    rec = []
    for i in range(N):
        p_const, row = value_path(base, *(draws[d][i] for d in DRIVERS))
        p_fx = p_const * fx_factor[i]
        sh = row["shares_mn"]
        exercised = p_fx > STRIKE
        p_final = (p_fx * sh + STRIKE * WARRANTS_MN) / (sh + WARRANTS_MN) if exercised else p_fx
        rec.append((row["revenue_mn"], row["fcf_mn"], row["net_debt_mn"], sh, p_const, p_fx, exercised, p_final))
    df = pd.DataFrame({"path": np.arange(1, N + 1), **{d: draws[d] for d in DRIVERS}, "fx_factor": fx_factor})
    df[["revenue_y3_mn", "fcf_y3_mn", "net_debt_y3_mn", "shares_y3_mn", "price_y3_const_fx", "price_y3_fx",
        "warrants_exercised", "price_y3"]] = pd.DataFrame(rec)
    df["cagr_3y"] = (df["price_y3"].clip(lower=1e-9) / price0) ** (1 / HORIZON) - 1

    p3, cagr = df["price_y3"].to_numpy(), df["cagr_3y"].to_numpy()
    p5 = np.percentile(p3, 5)
    spearman = {}
    for d in DRIVERS + ["fx_factor"]:
        rho, pval = stats.spearmanr(df[d], df["price_y3"])
        spearman[d] = {"rho": float(rho), "p_value": float(pval)}
    ranking = sorted(spearman, key=lambda d: -abs(spearman[d]["rho"]))

    # One-at-a-time swing (tornado bars): each driver at its own P10 and P90, the others at their medians, FX = 1.
    med = {d: float(np.median(draws[d])) for d in DRIVERS}
    p_med, _ = value_path(base, *(med[d] for d in DRIVERS))
    swing = {}
    for d in DRIVERS:
        lo_v, hi_v = np.percentile(draws[d], [10, 90])
        lo_p, _ = value_path(base, *((lo_v if k == d else med[k]) for k in DRIVERS))
        hi_p, _ = value_path(base, *((hi_v if k == d else med[k]) for k in DRIVERS))
        swing[d] = {"p10_input": float(lo_v), "p90_input": float(hi_v), "price_at_p10": float(lo_p),
                    "price_at_p90": float(hi_p), "range": float(abs(hi_p - lo_p))}
    fx_lo, fx_hi = np.percentile(fx_factor, [10, 90])
    swing["fx_factor"] = {"p10_input": float(fx_lo), "p90_input": float(fx_hi), "price_at_p10": float(p_med * fx_lo),
                          "price_at_p90": float(p_med * fx_hi), "range": float(p_med * (fx_hi - fx_lo))}

    # Reconciliation with the deterministic engine run.
    _, detail, r = run(model)
    scen_prices = {row["scenario"]: row["price"] for row in detail if row["year"] == HORIZON}
    mean_inputs = {d: float(np.mean(draws[d])) for d in DRIVERS}
    p_at_mean, _ = value_path(base, *(mean_inputs[d] for d in DRIVERS))
    exp_price = scen_prices["Expected"]
    # Diagnostic: the engine's four scenarios move every input together (rank correlation 1). The same
    # marginals drawn comonotonically (one uniform per path; share change reversed, since Strong buys back
    # more), FX = 1 and no warrants, show how much of the MC-vs-engine gap is that assumption. Drawn after
    # the main paths, so it does not change them.
    u1 = rng.uniform(size=N)
    como = [value_path(base, *(MARGINALS[d][1].ppf(1 - u if d == "share_change" else u) for d in DRIVERS))[0]
            for u in u1]
    recon = {
        "engine_rating": r["decision"]["rating"],
        "engine_scenario_prices_y3": scen_prices,
        "engine_scenario_returns_per_year": r["per_scenario_return_per_year"],
        "engine_expected_value_y3": r["expected_value_at_horizon"],
        "engine_expected_return_per_year": r["expected_return_per_year"],
        "engine_compounded_return_per_year": r["compounded_return_per_year"],
        "engine_buy_below": r["buy_below"],
        "engine_base_case_price_y3": exp_price,
        "engine_base_case_irr": (exp_price / price0) ** (1 / HORIZON) - 1,
        "mc_mean_price_y3": float(np.mean(p3)),
        "mc_median_price_y3": float(np.median(p3)),
        "mc_mean_minus_engine_expected_value": float(np.mean(p3) - r["expected_value_at_horizon"]),
        "mc_median_minus_engine_base_case": float(np.median(p3) - exp_price),
        "mc_return_on_mean_price_per_year": float((np.mean(p3) / price0) ** (1 / HORIZON) - 1),
        "mc_median_cagr": float(np.median(cagr)),
        "mc_mean_cagr": float(np.mean(cagr)),
        "engine_model_at_mean_inputs_price_y3": float(p_at_mean),
        "mc_mean_price_const_fx_no_warrants": float(df["price_y3_const_fx"].mean()),
        "jensen_gap_const_fx": float(df["price_y3_const_fx"].mean() - p_at_mean),
        "mc_mean_fx_factor": float(fx_factor.mean()),
        "mc_mean_price_fx_no_warrants": float(df["price_y3_fx"].mean()),
        "warrant_effect_on_mean": float(np.mean(p3) - df["price_y3_fx"].mean()),
        "share_of_paths_warrants_exercised": float(df["warrants_exercised"].mean()),
        "comonotonic_mean_price_const_fx": float(np.mean(como)),
        "correlation_effect_on_mean": float(np.mean(como) - df["price_y3_const_fx"].mean()),
        "mc_percentile_of_engine_scenarios": {k: float(np.mean(p3 <= v) * 100) for k, v in scen_prices.items()},
        "mc_buy_below_equivalent": float(np.mean(p3) / (1 + hurdle) ** HORIZON),
        "mc_compounded_return_per_year": float(np.exp(np.mean(np.log(np.clip(p3, 1e-9, None) / price0)) / HORIZON) - 1),
    }

    summary = {
        "ticker": model["ticker"], "price": price0, "price_date": model["price_date"], "horizon_years": HORIZON,
        "projection_years": "year 1-3 from the TTM base to 2026-09-30 (engine years), i.e. about Dec 2026 - Nov 2029",
        "iterations": N, "seed": SEED, "rng": "numpy.random.default_rng(42)",
        "hurdle_return_per_year": hurdle, "compounded_floor_per_year": floor,
        "inputs": {d: MARGINALS[d][0] for d in DRIVERS} | {"fx": f"yearly log change N(0, {FX_VOL}) per year, independent"},
        "input_sample_means": {d: float(np.mean(draws[d])) for d in DRIVERS} | {"fx_factor": float(fx_factor.mean())},
        "correlation_matrix": {"order": DRIVERS, "matrix": CORR.tolist(),
                               "realized_spearman": df[DRIVERS].corr(method="spearman").round(4).values.tolist()},
        "warrants": {"count_mn": WARRANTS_MN, "strike": STRIKE, "share_of_paths_exercised": float(df["warrants_exercised"].mean())},
        "price_y3": describe(p3),
        "cagr_3y": describe(cagr),
        "probabilities": {
            "p_price_y3_above_current": float(np.mean(p3 > price0)),
            "p_cagr_at_or_above_hurdle": float(np.mean(cagr >= hurdle)),
            "p_cagr_at_or_above_compounded_floor": float(np.mean(cagr >= floor)),
            "p_loss_more_than_25pct": float(np.mean(p3 < 0.75 * price0)),
            "p_loss_more_than_50pct": float(np.mean(p3 < 0.50 * price0)),
            "p_loss_at_least_real_drawdown": float(np.mean(p3 / price0 - 1 <= model["worst_drawdown_2y"])),
        },
        "cvar_5pct": {"var_5pct_price": float(p5), "expected_shortfall_price": float(p3[p3 <= p5].mean()),
                      "expected_shortfall_return": float(p3[p3 <= p5].mean() / price0 - 1)},
        "spearman_vs_price_y3": spearman,
        "sensitivity_ranking": ranking,
        "one_at_a_time_swing": {"price_all_medians": float(p_med), "drivers": swing},
        "reconciliation": recon,
    }
    (HERE / "monte_carlo_summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    out = df.copy()
    out["warrants_exercised"] = out["warrants_exercised"].astype(int)
    out.round(6).to_csv(HERE / "monte_carlo_paths.csv", index=False, lineterminator="\n")

    pd.set_option("display.width", 120)
    print(f"SBC Monte Carlo: {N:,} paths, seed {SEED}, price {price0} on {model['price_date']}")
    print("\nYear-3 price:", {k: round(v, 3) for k, v in summary["price_y3"].items()})
    print("3-year CAGR:", {k: round(v, 4) for k, v in summary["cagr_3y"].items()})
    print("\nProbabilities:", {k: round(v, 4) for k, v in summary["probabilities"].items()})
    print("CVaR 5%:", {k: round(v, 4) for k, v in summary["cvar_5pct"].items()})
    print("\nSpearman vs year-3 price (ranked):")
    for d in ranking:
        print(f"  {d:14s} {spearman[d]['rho']:+.3f}")
    print("\nOne-at-a-time swing (others at medians, price", round(p_med, 3), "):")
    for d, s in sorted(swing.items(), key=lambda kv: -kv[1]["range"]):
        print(f"  {d:14s} {s['price_at_p10']:.2f} .. {s['price_at_p90']:.2f}")
    print("\nReconciliation:")
    for k, v in recon.items():
        print(f"  {k}: {v if not isinstance(v, float) else round(v, 4)}")
    print("\nWrote coverage/SBC/monte_carlo_summary.json and coverage/SBC/monte_carlo_paths.csv")


if __name__ == "__main__":
    main()
