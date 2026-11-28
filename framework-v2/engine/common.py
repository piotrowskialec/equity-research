"""Shared maths for every company type: turn scenarios into one answer, then one decision.

A scenario is (probability, price at the horizon, dividends paid per share over the horizon).
Settings come from config/framework.yaml, the single source for targets and limits.
"""
import math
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
    """Today's date in New York, where our markets are. The container clock is UTC, so after 7pm
    New York (8pm in summer) date.today() is already tomorrow (rule 45). Added 2026-11-28."""
    if NY is None:
        return date.today()
    return datetime.now(NY).date()


def load_config(path=CONFIG_PATH):
    with open(path) as fh:
        cfg = yaml.safe_load(fh)
    if cfg["investor"]["horizon_years"] != HORIZON:
        raise ValueError("config horizon_years and engine HORIZON disagree")
    return cfg


def validate_scenarios(scenarios):
    for k, s in scenarios.items():
        if not 0 <= s["prob"] <= 1:
            raise ValueError(f"scenario {k!r} has probability {s['prob']}, outside 0-1")
    total_p = sum(s["prob"] for s in scenarios.values())
    if abs(total_p - 1) > 1e-6:
        raise ValueError(f"scenario probabilities sum to {total_p:.4f}, not 1")


def summarize(price_now, scenarios, years=HORIZON, buy_return=0.15, trim_return=0.05):
    """Expected return, worst case, and the buy / trim prices.

    scenarios: {name: {"prob": p, "price": price at horizon, "divs": dividends per share}}
    buy_return / trim_return: required annual return to buy / below which to trim.
    """
    validate_scenarios(scenarios)
    if price_now <= 0:
        raise ValueError("price must be positive")

    # Value at the horizon per scenario: price plus dividends (dividends counted at the horizon,
    # not reinvested: a small understatement). A share can't be worth less than zero.
    end = {k: max(s["price"], 0.0) + s.get("divs", 0.0) for k, s in scenarios.items()}
    expected_end = sum(scenarios[k]["prob"] * v for k, v in end.items())

    # Average of log returns: penalizes big losses (what compounding actually feels).
    log_mean = sum(scenarios[k]["prob"] * math.log(max(v, 1e-9) / price_now) for k, v in end.items())

    worst = min(end, key=end.get)
    return {
        "expected_value_at_horizon": expected_end,
        # Price-free summaries used for the buy window: the compounded return at price p is
        # (geometric_mean_end / p) ** (1/years) - 1, and the worst case is worst_end / p - 1.
        "geometric_mean_end": math.exp(sum(scenarios[k]["prob"] * math.log(max(v, 1e-9)) for k, v in end.items())),
        "worst_end": end[worst],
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


def history_years(c):
    """Years of price history behind worst_drawdown_2y, or None if drawdown_since is missing or bad."""
    try:
        return (date.fromisoformat(c["price_date"]) - date.fromisoformat(c["drawdown_since"])).days / 365.25
    except (KeyError, TypeError, ValueError):
        return None


def _history_gate(c, result, t):
    """(passed, reason) for gate 4: bad case vs the real worst fall, on enough history."""
    dd = c.get("worst_drawdown_2y")
    if dd is None:
        return False, "MISSING worst_drawdown_2y in model.json"
    need = t.get("drawdown_history_years", 5)
    yrs = history_years(c)
    if yrs is None:
        return False, "MISSING or bad drawdown_since (first close behind worst_drawdown_2y)"
    listed = c.get("listed_on")
    young = False
    if listed:
        try:
            young = (date.fromisoformat(c["drawdown_since"]) - date.fromisoformat(listed)).days <= 31
        except (TypeError, ValueError):
            return False, "bad listed_on date"
    if yrs < need - 0.02 and not young:
        return False, (f"drawdown measured on {yrs:.1f} years of prices (since {c['drawdown_since']}); "
                       f"need {need} or since listing")
    ok = result["worst_total_return"] <= dd + 1e-9
    return ok, (f"bad case {result['worst_total_return']:.0%} vs real worst 2-year drawdown {dd:.0%} "
                f"({yrs:.1f} years of prices)")


def buy_window(c, result, cfg, years=HORIZON):
    """The prices at which the three price-dependent gates pass together, at these scenario values.

    high: the lower of buy-below (gate 2) and the highest price that still compounds at the floor (gate 3);
    low: the lowest price at which the Bad case is still at least as bad as the real drawdown (gate 4:
    worst_end / low - 1 = worst_drawdown_2y). Below `low` the Bad case would have to be rebuilt.
    Added 2026-11-26: AII and NMIH showed "near buy level" although no price could pass every gate.
    Scenario values move a little with price (buybacks at market price), so re-run at the price.
    The "no window" text also gives the Bad case's fall at the top of the return range, so a report
    can quote it from the engine (added 2026-11-26: the NMIH report computed "-32%" by hand).
    """
    t = cfg["targets"]
    high = min(result["buy_below"],
               result["geometric_mean_end"] / (1 + t["min_compounded_return_per_year"]) ** years)
    dd = c.get("worst_drawdown_2y")
    if dd is None or dd <= -1:
        return {"low": None, "high": high, "exists": False, "why": "MISSING worst_drawdown_2y"}
    low = result["worst_end"] / (1 + dd)
    if low > high:
        fall_at_high = result["worst_end"] / high - 1
        return {"low": low, "high": high, "exists": False,
                "why": (f"no price passes every price gate: the Bad case is as bad as the real drawdown only at "
                        f"{low:.2f} or above, but the return gates need {high:.2f} or below "
                        f"(at {high:.2f} the Bad case is a {fall_at_high:.0%} fall vs the real {dd:.0%}); "
                        "rebuild the Bad case or accept WATCH")}
    return {"low": low, "high": high, "exists": True,
            "why": f"a price from {low:.2f} to {high:.2f} passes the price gates (other gates permitting)"}


def decide(c, result, warnings, cfg, today=None):
    """BUY only if every gate passes; otherwise WATCH, with the reasons.

    Gates (all from config/framework.yaml):
      1. price is dated and no older than out_of_date_days
      2. price at or below buy-below (expected return >= buy_return_per_year)
      3. compounded return >= min_compounded_return_per_year (blocks long-shot bets whose
         average looks good only because of a rare big win)
      4. the bad case is at least as bad as the stock's real worst 2-year drawdown, measured on
         at least drawdown_history_years of prices (model field "drawdown_since": first close used;
         "listed_on" for younger stocks). Added 2026-11-25: three models used 2 years only and
         understated the real fall (ACGL, AX, NMIH).
      5. no critical model warning
      6. no analyst hold (model field "hold_reason", e.g. a sum-of-parts check still to do)
      7. an event within 30 days of the price date has its options-implied move recorded
         (model fields "next_event_date" and "implied_move"); an event dated before the price
         date fails: its outcome must be recorded and the next event dated (added 2026-11-28:
         a past event with a stale implied_move used to pass)
    Also returns the size limit (capped for "small_cap": true models) and what the worst case would cost the
    portfolio.
    """
    t, lim = cfg["targets"], cfg["limits"]
    today = today or ny_today()  # New York date, not UTC (fixed 2026-11-28)
    if isinstance(today, str):  # fixed 2026-11-25: a string silently failed the freshness gate
        today = date.fromisoformat(today)
    gates = []

    pd = c.get("price_date")
    try:
        age = (today - date.fromisoformat(pd)).days
        gates.append(("price fresh", age <= t["out_of_date_days"], f"price dated {pd}, {age} days old"))
    except (TypeError, ValueError):
        gates.append(("price fresh", False, "MISSING or bad price_date"))

    gates.append(("price at or below buy-below", c["price"] <= result["buy_below"],
                  f"price {c['price']:.2f} vs buy-below {result['buy_below']:.2f} "
                  f"(expected {result['expected_return_per_year']:.1%}/yr vs {t['buy_return_per_year']:.0%})"))

    gates.append(("compounded return high enough",
                  result["compounded_return_per_year"] >= t["min_compounded_return_per_year"],
                  f"compounded {result['compounded_return_per_year']:.1%}/yr vs "
                  f"{t['min_compounded_return_per_year']:.0%} floor"))

    gates.append(("bad case at least as bad as history",) + _history_gate(c, result, t))

    hold = c.get("hold_reason")
    gates.append(("no analyst hold", not hold, hold or "none"))

    ev = c.get("next_event_date")
    try:
        days_to_event = (date.fromisoformat(ev) - date.fromisoformat(pd)).days
        if days_to_event < 0:
            gates.append(("implied move known before a near event", False,
                          f"event {ev} already passed ({-days_to_event} days before price_date); "
                          "record outcome and update next_event_date"))
        elif days_to_event <= 30 and c.get("implied_move") is None:
            gates.append(("implied move known before a near event", False,
                          f"event {ev} is {days_to_event} days after the price date; implied_move MISSING"))
        else:
            gates.append(("implied move known before a near event", True,
                          f"event {ev}, {days_to_event} days out"
                          + (f", implied move {c['implied_move']:.1%}" if c.get("implied_move") is not None else "")))
    except (TypeError, ValueError):
        gates.append(("implied move known before a near event", False, "MISSING or bad next_event_date"))

    critical = [w for w in warnings if w.startswith("CRITICAL")]
    gates.append(("no critical model warning", not critical, "; ".join(critical) or "none"))

    single = bool(c.get("single_event", c["type"] == "biotech"))
    max_size = lim["max_per_single_event_company"] if single else lim["max_per_company"]
    # Small-Cap Discrepancy Tier (added 2026-11-28): a model with "small_cap": true ($200M-$500M market value,
    # $1M-$5M average daily trading) is capped at max_per_small_cap_company. Omitted means False, so no existing
    # model's size changes. It changes no gate.
    small = bool(c.get("small_cap", False))
    if small:
        max_size = min(max_size, lim.get("max_per_small_cap_company", max_size))
    rating = "BUY" if all(ok for _, ok, _ in gates) else "WATCH"
    return {"rating": rating, "gates": gates, "single_event": single, "small_cap": small, "max_size": max_size,
            "portfolio_loss_at_worst": max_size * result["worst_total_return"],
            "buy_window": buy_window(c, result, cfg)}


def interp(a, b, t, t0, t1):
    """Straight line from a at t0 to b at t1."""
    if t1 == t0:
        return b
    return a + (b - a) * (t - t0) / (t1 - t0)
