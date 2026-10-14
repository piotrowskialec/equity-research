"""Paper-trading book: forward-tracks research trade plans with hypothetical fills.

Research only. Nothing is sent to a broker. This is the stage between "passed the risk
gates" and "trusted": it measures how plans behave on data that did not exist when they
were written, so the weekly review can compare live results with the backtest's claims.

Fills use the latest observed price (a snapshot, not an executable quote) plus the cost
model's trade cost. A stop is filled at the observed price, which can be worse than the
stop level: gaps are part of the record.
"""
import json
import re
from pathlib import Path

import pandas as pd

from desk.execution import CostModel

ROOT = Path(__file__).resolve().parent.parent
BOOK = ROOT / "research" / "paper" / "book.csv"
COLUMNS = ["id", "plan_date", "asset", "direction", "entry_low", "entry_high", "stop", "t1", "t2", "time_stop",
           "units", "risk_pct", "status", "opened_at", "entry_price", "t1_hit", "closed_at", "exit_price",
           "exit_reason", "r_multiple", "last_price", "last_marked_at", "unrealized_r", "enter_after"]
OPEN_STATES = ("pending", "open")
TEXT = ["id", "plan_date", "asset", "direction", "time_stop", "status", "opened_at", "closed_at",
        "exit_reason", "last_marked_at", "t1_hit", "enter_after"]


def load(path=BOOK):
    path = Path(path)
    text = {c: object for c in TEXT}
    if not path.exists():
        return pd.DataFrame(columns=COLUMNS).astype(text)
    book = pd.read_csv(path, dtype=text)
    for c in COLUMNS:  # books written before a column existed
        if c not in book:
            book[c] = "" if c in TEXT else float("nan")
    return book


def _utc(x):
    t = pd.Timestamp(x)
    return t.tz_localize("UTC") if t.tzinfo is None else t.tz_convert("UTC")


def save(book, path=BOOK):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    book[COLUMNS].to_csv(path, index=False)


def _enter_after(plan):
    """Earliest UTC time a plan may fill: `enter_after`, else a timestamp at the start of
    monitor_levels['enter_after'] (e.g. "2026-10-14T12:30Z CPI"); blank if none."""
    raw = plan.get("enter_after") or (plan.get("monitor_levels") or {}).get("enter_after") or ""
    m = re.match(r"\s*(\d{4}-\d{2}-\d{2}T\d{2}:\d{2}(:\d{2})?Z?)", str(raw))
    return m.group(1) if m else ""


def add_plans(plans_file, path=BOOK):
    """Add each active plan in a trade_plans.json file as 'pending'; skip ids already booked.
    A plan with `supersedes: <id>` marks that earlier, still-pending row 'superseded'."""
    data = json.loads(Path(plans_file).read_text())
    plans = data if isinstance(data, list) else data.get("plans", [])
    book = load(path)
    known = set(book["id"].astype(str))
    rows = []
    for p in plans:
        old = str(p.get("supersedes", ""))
        if old and str(p.get("status", "active")).lower() == "active":
            hit = (book["id"].astype(str) == old) & (book["status"] == "pending")
            book.loc[hit, ["status", "exit_reason"]] = ["superseded", f"replaced by {p['id']}"]
        if str(p.get("id")) in known or str(p.get("status", "active")).lower() != "active":
            continue
        rows.append({"id": str(p["id"]), "plan_date": p.get("plan_date", ""), "asset": p["asset"],
                     "direction": p["direction"], "entry_low": p["entry_low"], "entry_high": p["entry_high"],
                     "stop": p["stop"], "t1": p["t1"], "t2": p.get("t2", p["t1"]), "time_stop": p.get("time_stop", ""),
                     "units": p.get("units", ""), "risk_pct": p.get("risk_pct", ""), "status": "pending", "t1_hit": False,
                     "enter_after": _enter_after(p)})
    if rows:
        book = pd.concat([book, pd.DataFrame(rows)], ignore_index=True)
    save(book, path)
    return book


def _r(direction, entry, stop, price):
    risk = (entry - stop) if direction == "long" else (stop - entry)
    move = (price - entry) if direction == "long" else (entry - price)
    return move / risk if risk > 0 else float("nan")


def update(prices, timestamp, model=CostModel(), path=BOOK):
    """Apply one set of observed prices ({asset: price}) at `timestamp` (UTC ISO string)."""
    book = load(path)
    ts = _utc(timestamp)
    slip = model.trade_bps() / 1e4
    for i, row in book.iterrows():
        if row["status"] not in OPEN_STATES or row["asset"] not in prices:
            continue
        px, long_ = float(prices[row["asset"]]), row["direction"] == "long"
        expired = bool(row["time_stop"]) and str(row["time_stop"]) != "nan" and ts.normalize() > _utc(row["time_stop"])
        if row["status"] == "pending":
            gate = str(row.get("enter_after") or "")
            if gate and gate != "nan" and ts < _utc(gate):
                continue  # not allowed to fill before its gating event (e.g. a data release)
            beyond_stop = px <= row["stop"] if long_ else px >= row["stop"]
            if beyond_stop:
                book.loc[i, ["status", "closed_at", "exit_reason"]] = ["cancelled", timestamp, "stop level reached before entry"]
            elif expired:
                book.loc[i, ["status", "closed_at", "exit_reason"]] = ["expired", timestamp, "time stop before entry"]
            elif row["entry_low"] <= px <= row["entry_high"]:
                fill = px * (1 + slip) if long_ else px * (1 - slip)
                book.loc[i, ["status", "opened_at", "entry_price"]] = ["open", timestamp, fill]
            continue
        entry = float(row["entry_price"])
        hit_t1 = px >= row["t1"] if long_ else px <= row["t1"]
        if hit_t1:
            book.loc[i, "t1_hit"] = True
        reason = None
        if (px <= row["stop"]) if long_ else (px >= row["stop"]):
            reason = "stop"
        elif (px >= row["t2"]) if long_ else (px <= row["t2"]):
            reason = "target 2"
        elif expired:
            reason = "time stop"
        if reason:
            fill = px * (1 - slip) if long_ else px * (1 + slip)
            book.loc[i, ["status", "closed_at", "exit_price", "exit_reason", "r_multiple"]] = [
                "closed", timestamp, fill, reason, _r(row["direction"], entry, row["stop"], fill)]
        book.loc[i, ["last_price", "last_marked_at", "unrealized_r"]] = [
            px, timestamp, _r(row["direction"], entry, row["stop"], px) if not reason else 0.0]
    save(book, path)
    return book


def summary(path=BOOK):
    """Closed-trade statistics in R multiples, plus what is still open (superseded rows excluded)."""
    book = load(path)
    book = book[book["status"] != "superseded"]
    closed = book[book["status"] == "closed"]
    r = pd.to_numeric(closed["r_multiple"], errors="coerce").dropna()
    return {"plans": int(len(book)), "pending": int((book["status"] == "pending").sum()),
            "open": int((book["status"] == "open").sum()), "closed": int(len(r)),
            "win_rate": float((r > 0).mean()) if len(r) else None,
            "avg_r": float(r.mean()) if len(r) else None, "total_r": float(r.sum()) if len(r) else None}
