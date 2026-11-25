"""Shared maths for every company type: turn scenarios into one answer.

A scenario is (probability, price at the horizon, dividends paid per share over the horizon).
"""
import math

HORIZON = 3  # years


def summarize(price_now, scenarios, years=HORIZON, buy_return=0.15, trim_return=0.05):
    """Expected return, worst case, and the buy / trim prices.

    scenarios: {name: {"prob": p, "price": price at horizon, "divs": dividends per share}}
    buy_return / trim_return: required annual return to buy / below which to trim.
    """
    total_p = sum(s["prob"] for s in scenarios.values())
    if abs(total_p - 1) > 1e-6:
        raise ValueError(f"scenario probabilities sum to {total_p:.4f}, not 1")
    if price_now <= 0:
        raise ValueError("price must be positive")

    # Value at the horizon per scenario: price plus dividends (not reinvested).
    end = {k: max(s["price"], 0.0) + s.get("divs", 0.0) for k, s in scenarios.items()}
    expected_end = sum(scenarios[k]["prob"] * v for k, v in end.items())

    # Average of log returns: penalizes big losses (what compounding actually feels).
    log_mean = sum(scenarios[k]["prob"] * math.log(max(v, 1e-9) / price_now) for k, v in end.items())

    worst = min(end, key=end.get)
    return {
        "expected_value_at_horizon": expected_end,
        "expected_return_per_year": (expected_end / price_now) ** (1 / years) - 1,
        "compounded_return_per_year": math.exp(log_mean / years) - 1,
        "worst_scenario": worst,
        "worst_total_return": end[worst] / price_now - 1,
        "chance_of_loss": sum(scenarios[k]["prob"] for k, v in end.items() if v < price_now),
        "buy_below": expected_end / (1 + buy_return) ** years,
        "trim_above": expected_end / (1 + trim_return) ** years,
        "per_scenario_return_per_year": {
            k: (max(v, 1e-9) / price_now) ** (1 / years) - 1 for k, v in end.items()
        },
    }


def interp(a, b, t, t0, t1):
    """Straight line from a at t0 to b at t1."""
    if t1 == t0:
        return b
    return a + (b - a) * (t - t0) / (t1 - t0)
