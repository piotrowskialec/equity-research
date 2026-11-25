#!/usr/bin/env python3
"""Implied earnings-move score for the 2026-11-24 Finviz screen (25 names).

Run from framework-v2/:
    python3 screens/2026-11-24-finviz-implied-move/implied_move_score.py

Inputs (same folder):
  stocks.csv               price, recent closes, 60-day daily RMS, estimated next earnings date
  option_closes.csv        Massive daily option closes, at-the-money call and put per expiry
  hist_earnings_moves.csv  past earnings moves, close before -> close after the release date

Method
1. Straddle per expiry = ATM call + put (Massive last daily close).
   - A leg whose last trade is older than 2026-11-24 is moved by delta 0.5 for the stock's change since.
   - A missing leg is filled by put-call parity at r = 4%, no dividends. The row is flagged.
2. Move to expiry m = engine.earnings.implied_move(S, C, P) = straddle / S (the average absolute move;
   before 2026-11-25 this was 0.8 x straddle / S, which understated every move by 20%).
3. Earnings-only move: take the expiry just before the estimated event as the "normal" variance per day,
   then  m_event^2 = m_post^2 - (m_pre^2 / N_pre) x (N_post - 1)   (N = trading days from 2026-11-24).
4. Score = implied earnings move / average absolute past earnings move.
   Below 0.8: options price a smaller move than history. Above 1.2: options price a bigger one.
   Past moves use a 2-day window (close before -> close after), which adds about one normal day of noise.
Research only. Not a trading signal: the engine's own note says edge needs evidence the move will differ.
"""
import csv, math, os, sys
from datetime import date, timedelta

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.abspath(os.path.join(HERE, "..", "..")))
from engine.earnings import implied_move  # noqa: E402

ASOF = date(2026, 11, 24)
R = 0.04
HOLIDAYS = {date(2026, 11, 26), date(2026, 12, 25), date(2027, 1, 1), date(2027, 1, 18), date(2027, 2, 15)}
PAIRS = {  # ticker: (pre-event expiry, post-event expiry); None = no expiry before / after the event
    "MU": ("2026-12-11", "2026-12-18"), "PATH": ("2026-11-27", "2026-12-04"),
    "INFY": ("2026-12-18", "2027-01-15"), "SKHY": ("2027-01-15", "2027-02-19"),
    "NXT": ("2027-01-15", "2027-02-19"), "LOGI": ("2027-01-15", "2027-03-19"),
    "SNDK": ("2027-01-15", "2027-02-19"), "CTSH": ("2027-01-15", "2027-03-19"),
    "TROW": ("2027-01-15", "2027-03-19"), "FRSH": ("2027-01-15", "2027-02-19"),
    "ZM": ("2027-02-19", "2027-03-19"), "ETOR": ("2027-01-15", "2027-02-19"),
}
NEAR_ONLY = {"INOD": "2026-12-18", "RELY": "2026-12-18", "XZO": "2026-12-18", "MNTN": "2027-01-15"}


def d(s):
    return date.fromisoformat(s)


def tdays(a, b):
    n, x = 0, a
    while x < b:
        x += timedelta(days=1)
        if x.weekday() < 5 and x not in HOLIDAYS:
            n += 1
    return n


def load(name):
    with open(os.path.join(HERE, name)) as f:
        return list(csv.DictReader(f))


stocks = {r["ticker"]: r for r in load("stocks.csv")}
hist = {r["ticker"]: [float(x) for x in r["moves_pct_close_before_to_close_after"].split()] for r in load("hist_earnings_moves.csv")}
legs = {}
for r in load("option_closes.csv"):
    legs[(r["underlying"], r["expiry"], r["type"])] = r


def close_on(tk, day):
    s = stocks[tk]
    key = {"2026-11-19": "close_2026_11_19", "2026-11-20": "close_2026_11_20",
           "2026-11-23": "close_2026_11_23", "2026-11-24": "price_2026_11_24"}.get(day)
    v = s.get(key, "") if key else ""
    return float(v) if v else None


def straddle(tk, exp):
    """Returns (straddle, quality notes) or (None, reason)."""
    S = float(stocks[tk]["price_2026_11_24"])
    T = (d(exp) - ASOF).days / 365
    notes, val = [], {}
    for typ in ("C", "P"):
        row = legs.get((tk, exp, typ))
        if not row or not row["close"]:
            val[typ] = None
            continue
        px, when = float(row["close"]), row["bar_date"]
        if when != "2026-11-24":
            s_then = close_on(tk, when)
            if s_then is None:
                notes.append(f"{typ} stale {when}, stock close that day not on file: unadjusted")
            else:
                px += (0.5 if typ == "C" else -0.5) * (S - s_then)
                notes.append(f"{typ} stale {when}: delta-adjusted")
        if int(row["volume"] or 0) < 5:
            notes.append(f"{typ} thin ({row['volume']} contracts)")
        val[typ] = px
        K = float(row["strike"])
    if val["C"] is None and val["P"] is None:
        return None, "no trades in either leg"
    K = float((legs.get((tk, exp, "C")) or legs.get((tk, exp, "P")))["strike"])
    fwd = S - K * math.exp(-R * T)
    if val["C"] is None:
        val["C"] = val["P"] + fwd; notes.append("C from put-call parity")
    if val["P"] is None:
        val["P"] = val["C"] - fwd; notes.append("P from put-call parity")
    if val["P"] <= 0 or val["C"] <= 0:
        return None, "parity gave a negative leg: data inconsistent"
    return (val["C"], val["P"], S), "; ".join(notes)


def grade(notes, date_basis):
    g = 0
    g += notes.count("parity") + notes.count("stale") + notes.count("thin")
    if date_basis.startswith("MISSING"):
        g += 2
    return "A" if g == 0 else "B" if g <= 2 else "C" if g <= 4 else "D"


out = []
for tk in stocks:
    s = stocks[tk]
    h = hist.get(tk)
    hem = sum(abs(x) for x in h) / len(h) if h else None
    row = {"ticker": tk, "sector": s["sector"], "price": s["price_2026_11_24"], "next_event_est": s["next_event_est"],
           "implied_event_move_pct": "", "move_band_low": "", "move_band_high": "", "near_term_implied_move_pct": "",
           "hist_avg_abs_move_pct": f"{hem:.1f}" if hem else "MISSING", "score_implied_vs_hist": "", "read": "", "quality": "", "notes": ""}
    if tk in PAIRS:
        pre, post = PAIRS[tk]
        a, na = straddle(tk, pre)
        b, nb = straddle(tk, post)
        if a is None or b is None:
            row["notes"] = f"pre {pre}: {na if a is None else 'ok'} | post {post}: {nb if b is None else 'ok'}"
            row["quality"] = "n/a"
        else:
            m_pre, m_post = implied_move(a[2], a[0], a[1]), implied_move(b[2], b[0], b[1])
            n_pre, n_post = tdays(ASOF, d(pre)), tdays(ASOF, d(post))
            ev2 = m_post ** 2 - (m_pre ** 2 / n_pre) * (n_post - 1)
            S = float(s["price_2026_11_24"])
            row["near_term_implied_move_pct"] = f"{100*m_pre:.1f} (to {pre})"
            notes = "; ".join(x for x in (na, nb) if x)
            if ev2 <= 0:
                row["notes"] = (notes + "; " if notes else "") + "post-event straddle does not exceed normal variance: no event premium visible"
                row["implied_event_move_pct"] = "0.0"
            else:
                iem = math.sqrt(ev2)
                row["implied_event_move_pct"] = f"{100*iem:.1f}"
                row["move_band_low"] = f"{S*(1-iem):.2f}"
                row["move_band_high"] = f"{S*(1+iem):.2f}"
                if hem:
                    sc = 100 * iem / hem
                    row["score_implied_vs_hist"] = f"{sc:.2f}"
                    row["read"] = "options cheaper than history" if sc < 0.8 else "options richer than history" if sc > 1.2 else "in line with history"
                row["notes"] = notes
            row["quality"] = grade(notes, s["event_date_basis"])
    elif tk in NEAR_ONLY:
        exp = NEAR_ONLY[tk]
        a, na = straddle(tk, exp)
        if a:
            row["near_term_implied_move_pct"] = f"{100*implied_move(a[2], a[0], a[1]):.1f} (to {exp})"
        row["notes"] = (na or "") + ("; " if na else "") + "no listed expiry spans the next earnings date yet"
        row["quality"] = "n/a"
    else:
        reason = {"AII": "no listed options", "MKTX": "pending cash takeover: ICE pays $167/share, close expected H1 2027 (ICE release 2026-07-30); $165.42 = 0.95% spread; earnings move not meaningful",
                  "SEIC": "no trades in the January ATM legs", "CRUS": "no trades in 3 of 4 ATM legs", "HCI": "no trades in 3 of 4 ATM legs",
                  "SII": "no trades in the ATM legs", "MIAX": "no trades in the ATM legs", "SLDE": "single stale leg; parity gave a negative put",
                  "ITRN": "two single-contract trades, inconsistent with parity; next date unknown"}.get(tk, "not computed")
        row["notes"], row["quality"] = reason, "n/a"
    out.append(row)

with open(os.path.join(HERE, "implied_move_scores.csv"), "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(out[0].keys()))
    w.writeheader(); w.writerows(out)

for r in out:
    print(f"{r['ticker']:5} {r['implied_event_move_pct']:>5} {r['hist_avg_abs_move_pct']:>6} {r['score_implied_vs_hist']:>5} {r['quality']:>3}  {r['near_term_implied_move_pct']:<22} {r['notes'][:110]}")
