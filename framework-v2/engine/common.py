"""Shared helpers for every model: the horizon, the settings file, scenario checks and straight-line paths.

Settings come from config/framework.yaml, the single source for the market inputs of the cost of equity, the Monte
Carlo and the verdict thresholds.
"""
import os
from datetime import date, datetime

import yaml

try:
    from zoneinfo import ZoneInfo
    NY = ZoneInfo("America/New_York")
except Exception:  # no tz database: fall back to the container date (UTC)
    NY = None

HORIZON = 3  # years
CONFIG_PATH = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "config", "framework.yaml")


def ny_today():
    """Today's date in New York, where our markets are (the container clock is UTC)."""
    if NY is None:
        return date.today()
    return datetime.now(NY).date()


def load_config(path=CONFIG_PATH):
    with open(path) as fh:
        cfg = yaml.safe_load(fh)
    if cfg["horizon_years"] != HORIZON:
        raise ValueError("config horizon_years and engine HORIZON disagree")
    return cfg


def validate_scenarios(scenarios):
    """Every chance in 0-1, and the chances add to 1."""
    for k, s in scenarios.items():
        if not 0 <= s["prob"] <= 1:
            raise ValueError(f"scenario {k!r} has probability {s['prob']}, outside 0-1")
    total_p = sum(s["prob"] for s in scenarios.values())
    if abs(total_p - 1) > 1e-6:
        raise ValueError(f"scenario probabilities sum to {total_p:.4f}, not 1")


def interp(a, b, t, t0, t1):
    """Straight line from a at t0 to b at t1."""
    if t1 == t0:
        return b
    return a + (b - a) * (t - t0) / (t1 - t0)
