"""Variance analysis for the desk: what we expected against what happened.

- Macro surprises: each release's actual against consensus, flagged when material.
- Plan variance: each closed paper trade's realized R against the plan's expected R.
- Forecast accuracy: bias and mean absolute error of any expected/actual pairs.
- P&L bridge: paper-account P&L decomposed into price move and trading costs.
"""
import re

import numpy as np
import pandas as pd

# A surprise is material when it beats or misses consensus by at least this much
# (percentage points for rates, relative for levels).
MATERIAL_PP = 0.1
MATERIAL_REL = 0.10


def _num(x):
    m = re.search(r"-?\d+(\.\d+)?", str(x).replace(",", ""))
    return float(m.group()) if m else np.nan


def macro_surprises(macro_csv):
    """Actual vs consensus for every release with both, from the scanner's us_macro.csv."""
    df = pd.read_csv(macro_csv)
    cols = {c.lower(): c for c in df.columns}
    a, c = cols.get("actual"), cols.get("consensus")
    if a is None or c is None:
        return pd.DataFrame()
    df = df.assign(actual_n=df[a].map(_num), consensus_n=df[c].map(_num)).dropna(subset=["actual_n", "consensus_n"])
    pct = df[a].astype(str).str.contains("%")
    df["variance"] = df["actual_n"] - df["consensus_n"]
    df["variance_pct"] = np.where(pct, np.nan, df["variance"] / df["consensus_n"].abs().replace(0, np.nan))
    df["material"] = np.where(pct, df["variance"].abs() >= MATERIAL_PP, df["variance_pct"].abs() >= MATERIAL_REL)
    return df


def plan_variance(plans, book):
    """Expected R (from the plan's scenarios) against realized R for closed paper trades."""
    exp = {p["id"]: p.get("expected_r") for p in plans}
    closed = book[book["status"] == "closed"]
    rows = [{"id": r.id, "asset": r.asset, "expected_r": exp.get(r.id), "realized_r": float(r.r_multiple),
             "variance_r": float(r.r_multiple) - exp[r.id] if exp.get(r.id) is not None else np.nan,
             "exit_reason": r.exit_reason} for r in closed.itertuples()]
    return pd.DataFrame(rows, columns=["id", "asset", "expected_r", "realized_r", "variance_r", "exit_reason"])


def forecast_accuracy(expected, actual):
    """Bias (mean actual - expected) and MAE; consistent sign of bias means systematic error."""
    e, a = np.asarray(expected, float), np.asarray(actual, float)
    if len(e) == 0:
        return {"n": 0, "bias": np.nan, "mae": np.nan}
    err = a - e
    return {"n": int(len(e)), "bias": float(err.mean()), "mae": float(np.abs(err).mean())}


def pnl_bridge(je):
    """Waterfall from zero to net income: realized, unrealized, trading costs."""
    tb = je.groupby("account")[["debit", "credit"]].sum()
    g = lambda acct: float(tb.loc[acct, "credit"] - tb.loc[acct, "debit"]) if acct in tb.index else 0.0
    steps = [("Realized gains (losses)", g("4000")), ("Unrealized gains (losses)", g("4100")),
             ("Trading costs", g("5000"))]
    return pd.DataFrame(steps + [("Net income", sum(v for _, v in steps))], columns=["driver", "amount"])
