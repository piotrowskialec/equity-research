"""Banks, insurers, brokers, asset managers: value from book value and return on equity.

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
            div = eps * payout
            # share_change < 0 (buybacks at book) spreads the same book over fewer shares.
            tbv = (tbv + eps - div) / (1 + s.get("share_change", 0.0))
            divs += div
            ptb = interp(c["price"] / tbv0, s["price_to_book_y3"], t, 0, HORIZON)
            rows.append({"scenario": name, "year": t, "roe": round(roe, 4), "eps": round(eps, 2),
                         "dividend": round(div, 2), "tangible_book": round(tbv, 2),
                         "price_to_book": round(ptb, 2), "price": round(tbv * ptb, 2)})
        scenarios[name] = {"prob": s["prob"], "price": tbv * s["price_to_book_y3"], "divs": divs}
    return scenarios, rows
