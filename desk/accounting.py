"""Back office for the hypothetical paper account: double-entry journal, trial balance,
financial statements and reconciliation.

Research only. The account is notional (reference equity from config/desk.yaml); every
entry is derived from the paper book (desk/paper.py), so the books can be rebuilt at any
time and checked against it. Conventions: securities are carried at cost with a separate
mark-to-market adjustment account; trading costs are expensed; longs only (the profile
allows shorts solely as hedges, which the paper book does not yet carry).
"""
import pandas as pd

from desk.execution import CostModel

CHART = {
    "1000": ("Cash", "asset"),
    "1200": ("Securities at cost", "asset"),
    "1210": ("Mark-to-market adjustment", "asset"),
    "3000": ("Contributed capital", "equity"),
    "4000": ("Realized gains (losses)", "income"),
    "4100": ("Unrealized gains (losses)", "income"),
    "5000": ("Trading costs", "expense"),
}


def _je(rows, date, ref, memo, lines):
    for acct, debit, credit in lines:
        rows.append({"date": date, "ref": ref, "account": acct, "account_name": CHART[acct][0],
                     "debit": float(debit), "credit": float(credit), "memo": memo})


def journal(book, equity=100_000.0, opened="2026-10-13", model=CostModel()):
    """Journal entries implied by the paper book. The book records fill prices that already
    include the trade cost; entries split each fill into the reference price and the cost."""
    rows = []
    _je(rows, opened, "JE-0001", "Notional capital for the paper account",
        [("1000", equity, 0.0), ("3000", 0.0, equity)])
    slip = model.trade_bps() / 1e4
    n = 1
    for _, r in book.iterrows():
        if r["direction"] != "long" or pd.isna(r.get("entry_price")) or r["status"] not in ("open", "closed"):
            continue
        units = float(r["units"])
        fill = float(r["entry_price"])
        ref_px = fill / (1 + slip)
        cost_in = units * (fill - ref_px)
        n += 1
        _je(rows, str(r["opened_at"])[:10], f"JE-{n:04d}", f"Buy {units:g} {r['asset']} (plan {r['id']})",
            [("1200", units * ref_px, 0.0), ("5000", cost_in, 0.0), ("1000", 0.0, units * fill)])
        if r["status"] == "closed":
            exit_fill = float(r["exit_price"])
            exit_ref = exit_fill / (1 - slip)
            cost_out = units * (exit_ref - exit_fill)
            gain = units * (exit_ref - ref_px)
            n += 1
            _je(rows, str(r["closed_at"])[:10], f"JE-{n:04d}", f"Sell {units:g} {r['asset']} ({r['exit_reason']})",
                [("1000", units * exit_fill, 0.0), ("5000", cost_out, 0.0), ("1200", 0.0, units * ref_px),
                 ("4000", 0.0, gain) if gain >= 0 else ("4000", -gain, 0.0)])
        elif not pd.isna(r.get("last_price")):
            mtm = units * (float(r["last_price"]) - ref_px)
            n += 1
            _je(rows, str(r["last_marked_at"])[:10], f"JE-{n:04d}",
                f"Mark {r['asset']} to {float(r['last_price']):g} (reverses next period)",
                [("1210", mtm, 0.0), ("4100", 0.0, mtm)] if mtm >= 0 else [("4100", -mtm, 0.0), ("1210", 0.0, -mtm)])
    return pd.DataFrame(rows, columns=["date", "ref", "account", "account_name", "debit", "credit", "memo"])


def trial_balance(je):
    tb = je.groupby(["account", "account_name"], as_index=False)[["debit", "credit"]].sum()
    tb["balance"] = tb["debit"] - tb["credit"]
    return tb


def statements(je):
    """Income statement, balance sheet and cash flow from the journal."""
    bal = trial_balance(je).set_index("account")["balance"]
    g = lambda a: float(bal.get(a, 0.0))
    realized, unrealized, costs = -g("4000"), -g("4100"), g("5000")
    net = realized + unrealized - costs
    income = pd.Series({"Realized gains (losses)": realized, "Unrealized gains (losses)": unrealized,
                        "Trading costs": -costs, "Net income (loss)": net})
    assets = {"Cash": g("1000"), "Securities at cost": g("1200"), "Mark-to-market adjustment": g("1210")}
    total_assets = sum(assets.values())
    balance = pd.Series({**assets, "Total assets": total_assets, "Contributed capital": -g("3000"),
                         "Retained earnings (net income)": net, "Total equity": -g("3000") + net})
    cash_moves = je[je["account"] == "1000"]
    capital = cash_moves[cash_moves["ref"] == "JE-0001"]
    trading = cash_moves[cash_moves["ref"] != "JE-0001"]
    cash_flow = pd.Series({"Net cash from trading (buys and sells, incl. costs)": float((trading.debit - trading.credit).sum()),
                           "Net cash from capital contributed": float((capital.debit - capital.credit).sum()),
                           "Ending cash": g("1000")})
    return {"income": income, "balance": balance, "cash_flow": cash_flow,
            "balanced": abs(total_assets - (-g("3000") + net)) < 0.01 and abs(je.debit.sum() - je.credit.sum()) < 0.01}


def reconcile(book, je, plans):
    """Three-way reconciliation: paper book vs journal (positions at cost) vs trade plans.
    Returns reconciling items with a category: timing, adjustment required, or investigate."""
    items = []
    open_rows = book[book["status"] == "open"]
    book_cost = sum(float(r.units) * float(r.entry_price) for r in open_rows.itertuples())
    gl_cost = float(trial_balance(je).set_index("account")["balance"].get("1200", 0.0))
    costs_in = je[(je.account == "5000") & je.memo.str.startswith("Buy")]
    open_costs = sum(costs_in[costs_in.memo.str.contains(f"plan {pid}", regex=False)].debit.sum() for pid in open_rows.id)
    diff = round(book_cost - gl_cost - open_costs, 2)
    if abs(diff) > 0.01:
        items.append({"item": "Open positions at cost: book vs GL 1200", "amount": diff, "category": "investigate"})
    active = {p["id"] for p in plans if str(p.get("status", "")).lower() == "active"}
    booked = set(book["id"].astype(str))
    for pid in sorted(active - booked):
        items.append({"item": f"Active plan {pid} missing from the paper book", "amount": 0.0, "category": "adjustment required"})
    for pid in sorted(booked - {p["id"] for p in plans}):
        items.append({"item": f"Book row {pid} has no plan in this file (earlier plan date)", "amount": 0.0, "category": "timing"})
    for r in book[book["status"] == "pending"].itertuples():
        items.append({"item": f"{r.asset} plan {r.id} pending entry (no fill yet)", "amount": 0.0, "category": "timing"})
    return pd.DataFrame(items, columns=["item", "amount", "category"])
