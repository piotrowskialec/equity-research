"""REITs, infrastructure and regulated utilities: value from AFFO per share. Added 2026-11-28.

AFFO (adjusted funds from operations) is the cash a real-asset company earns after maintenance capex, per share.
Inputs (all per share, so net debt is not subtracted again: P/AFFO is an equity multiple):
  affo_per_share0      trailing-twelve-month AFFO per share, from the company's own reconciliation
  payout_ratio         dividends as a share of AFFO (required: there is no default)
  net_debt_to_ebitda   leverage (required); above 7.0 needs an explicit "leverage_note"
  nav_per_share        optional: net asset value per share, for the price / NAV discount
  scenarios: prob, affo_growth_y1, affo_growth_y3, price_to_affo_y3, optional share_change

Definitions, so every number can be worked out by hand:
  - affo_growth_y1 / affo_growth_y3 are the growth of TOTAL AFFO (the whole company's, including whatever new
    equity or retained cash buys), interpolated in a straight line for year 2 as in the growth model.
  - share_change is the yearly change in share count (+0.03 = 3% more shares each year, -0.01 = 1% fewer).
    Per-share AFFO grows by (1 + total growth) / (1 + share_change) - 1. So issuing 3% more shares to buy assets
    that lift total AFFO 3% leaves AFFO per share flat; a buyback lifts it. The cash cost of a buyback (or the
    proceeds of an issue) must already be in the total AFFO growth input: it is not charged twice.
  - The dividend paid in year t is payout_ratio x AFFO per share in year t (none from negative AFFO), counted
    at the horizon, not reinvested (as in the other models).
  - Year-3 price = year-3 AFFO per share x price_to_affo_y3 (a trailing multiple, like the growth model's
    FCF x multiple). The yearly rows interpolate P/AFFO from today's to year 3's.
  - Year-3 total value = year-3 price + 3 years of dividends; common.summarize and common.decide do the rest.
"""
from .common import HORIZON, interp

MAX_LEVERAGE = 7.0


def project(c):
    a0 = c["affo_per_share0"]
    if a0 <= 0:
        raise ValueError("real_asset model needs positive affo_per_share0")
    payout = c.get("payout_ratio", 0.0)
    p0 = c["price"] / a0
    scenarios, rows = {}, []
    for name, s in c["scenarios"].items():
        affo, divs, shares = a0, 0.0, 1.0
        sc = s.get("share_change", 0.0)
        for t in range(1, HORIZON + 1):
            g = interp(s["affo_growth_y1"], s["affo_growth_y3"], t, 1, HORIZON)
            affo *= (1 + g) / (1 + sc)
            shares *= 1 + sc
            div = max(affo, 0.0) * payout
            divs += div
            pa = interp(p0, s["price_to_affo_y3"], t, 0, HORIZON)
            rows.append({"scenario": name, "year": t, "affo_growth_total": round(g, 4),
                         "affo_per_share": round(affo, 4), "dividend": round(div, 4),
                         "price_to_affo": round(pa, 2), "price": round(affo * pa, 2),
                         "share_count_index": round(shares, 4), "price_to_affo_start": round(p0, 2)})
        scenarios[name] = {"prob": s["prob"], "price": affo * s["price_to_affo_y3"], "divs": divs}
    return scenarios, rows


def warnings(c, scenarios, rows):
    out = []
    if "payout_ratio" not in c:
        out.append("CRITICAL: payout_ratio missing; enter dividends / AFFO from the filings (there is no default).")
    elif c["payout_ratio"] > 1.0:
        out.append(f"CRITICAL: payout_ratio {c['payout_ratio']:.0%} of AFFO: the dividend is not covered by AFFO "
                   "(paid from debt, asset sales or new shares).")
    for name, s in c["scenarios"].items():
        if s["price_to_affo_y3"] <= 0:
            out.append(f"CRITICAL: {name}: price_to_affo_y3 must be positive")
    lev = c.get("net_debt_to_ebitda")
    if lev is None:
        out.append("CRITICAL: net_debt_to_ebitda missing; leverage decides a real-asset company's Bad case.")
    elif lev > MAX_LEVERAGE and not str(c.get("leverage_note", "")).strip():
        out.append(f"CRITICAL: net debt / EBITDA {lev:.1f}x is above {MAX_LEVERAGE:.0f}x with no leverage_note "
                   "(say why it is safe: maturities, fixed-rate share, covenants, regulated recovery).")
    nav = c.get("nav_per_share")
    if nav:
        bad = min(scenarios.values(), key=lambda s: s["price"])
        if bad["price"] > nav:
            out.append(f"NOTE: the worst scenario's year-3 price {bad['price']:.2f} is above today's NAV {nav:.2f}: "
                       "check the Bad case's P/AFFO.")
    return out
