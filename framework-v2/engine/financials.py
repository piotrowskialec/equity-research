"""Banks, insurers, brokers and lenders: value from tangible book value and return on it.

Inputs roe_y1 / roe_y3 are returns on TANGIBLE equity (net income / tangible book). Using return
on total equity for a company with goodwill understates earnings. Capital-light financials
(asset managers, exchanges) belong in the growth model.


Free cash flow means little for a bank, so the model grows tangible book value per share
by the earnings it keeps, and prices it in year 3 at a price / tangible-book multiple.
A fair multiple for a steady bank is (ROE - g) / (r - g); use it to sanity-check the input.
"""
from .common import HORIZON, interp


def fair_price_to_book(roe, required_return, growth):
    """The price / book a company earning `roe` deserves if it grows at `growth` forever."""
    if required_return <= growth:
        raise ValueError("required return must exceed growth")
    return (roe - growth) / (required_return - growth)


def project(c):
    tbv0 = c["tangible_book_per_share"]
    payout = c.get("payout_ratio", 0.3)        # dividends as a share of earnings
    scenarios, rows = {}, []
    for name, s in c["scenarios"].items():
        tbv, divs = tbv0, 0.0
        for t in range(1, HORIZON + 1):
            roe = interp(s["roe_y1"], s["roe_y3"], t, 1, HORIZON)
            eps = roe * tbv
            div = max(eps, 0.0) * payout     # no dividend is paid out of a loss
            ptb = interp(c["price"] / tbv0, s["price_to_book_y3"], t, 0, HORIZON)
            # Buybacks (share_change < 0) or issuance (> 0) happen at that year's market price,
            # not at book: buying back above book shrinks tangible book per share.
            # Fixed 2026-11-24; the old formula divided book by (1 + share_change), which
            # raised book per share even for a buyback at book. See docs/lessons-learned.md.
            sc = s.get("share_change", 0.0)
            tbv_pre = tbv + eps - div
            tbv = (tbv_pre + sc * ptb * tbv_pre) / (1 + sc)
            divs += div
            rows.append({"scenario": name, "year": t, "roe": round(roe, 4), "eps": round(eps, 2),
                         "dividend": round(div, 2), "tangible_book": round(tbv, 2),
                         "price_to_book": round(ptb, 2), "price": round(tbv * ptb, 2)})
        scenarios[name] = {"prob": s["prob"], "price": tbv * s["price_to_book_y3"], "divs": divs}
    return scenarios, rows


def warnings(c, scenarios, rows):
    out = []
    if "payout_ratio" not in c:
        out.append("CRITICAL: payout_ratio missing; the engine would assume 30%, an invented number. Enter it from the filings.")
    for name, s in c["scenarios"].items():
        if s["price_to_book_y3"] <= 0:
            out.append(f"CRITICAL: {name}: price / book must be positive")
        if min(s["roe_y1"], s["roe_y3"]) < 0 and c.get("payout_ratio", 0.3) > 0:
            out.append(f"{name}: loss years pay no dividend (payout applied to profits only)")
    return out
