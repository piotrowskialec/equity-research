"""Options-implied move for one event, from daily at-the-money option closes. No network calls.

    python3 tools/implied_move.py INPUT.json            Markdown, ready for sources.md and calendar.csv
    python3 tools/implied_move.py INPUT.json --json     machine-readable JSON
    python3 tools/implied_move.py --template            print an input template
Exit codes: 0 ok, 1 bad input, 2 usage, 3 the input is a connector refusal (NOT_ENTITLED / NOT_AUTHORIZED).
    (INPUT "-" reads stdin)

Input (JSON; closes from Massive daily option bars, `/v2/aggs/ticker/O:.../range/1/day/...`, and the
contract reference `/v3/reference/options/contracts`; rule 20 and tools/connector_playbook.md):
    {"ticker": "XYZ", "spot": 50.0, "as_of": "2026-11-27", "event_date": "2026-12-12",
     "event_date_basis": "company release 2026-11-20"      ("MISSING..." costs two grade steps),
     "rate": 0.04,                                         (optional; for put-call parity, no dividends)
     "spot_closes": {"2026-11-25": 49.1},                  (stock closes on stale legs' trade dates)
     "hist_moves_pct": [6.1, -4.2, 8.0],                   (optional; past event moves, close before -> close after)
     "extra_holidays": ["2026-12-24"],                     (optional; added to the built-in calendar)
     "pre":  {"expiry": "2026-12-11", "call": LEG, "put": LEG}   (or null: no expiry before the event)
     "post": {"expiry": "2026-12-18", "call": LEG, "put": LEG}}
    LEG = {"close": 2.10, "bar_date": "2026-11-27", "volume": 40, "strike": 50.0}  (or null: no trade)

Method (the 2026-11-24 screen, screens/2026-11-24-finviz-implied-move/implied_move_score.py, made
reusable; engine/earnings.py for the move itself):
  1. Straddle per expiry = ATM call + put, last daily close.
     - A leg last traded before `as_of` is moved by delta 0.5 for the stock's change since
       (call + 0.5 x (S - S_then), put - 0.5 x (S - S_then)); without S_then it stays unadjusted (flagged).
     - Fewer than 5 contracts on the bar: flagged thin.
     - A missing leg is filled by put-call parity, C - P = S - K e^(-rT), and flagged.
     - A leg at or below zero after that: the expiry is unusable (data inconsistent).
  2. Move to expiry m = engine.earnings.implied_move(S, C, P) = straddle / S (average absolute move).
  3. Event-only move: m_event^2 = m_post^2 - (m_pre^2 / N_pre) x (N_post - 1), N = trading days
     after `as_of` up to each expiry (weekends and US market holidays skipped).
     m_event^2 <= 0 is the shock regime: the post-event straddle doesn't exceed normal variance (the
     near expiry is itself elevated, or the data is stale). The move is clamped to 0.0 and a warning
     printed; don't read it as "no move expected".
     Single-expiry fallback (no pre-event expiry): m_post is reported as an upper bound (it includes
     the normal days) and costs one grade step. Only a pre-event expiry: no event move, near-term only.
  4. Grade A-D: one step per parity fill, stale leg and thin leg, two if the event date is MISSING,
     one for the single-expiry fallback. A = 0, B <= 2, C <= 4, D more.
  5. With hist_moves_pct: score = event move / average absolute past move. Below 0.8 options price a
     smaller move than history; above 1.2 a bigger one.
Holidays are computed by NYSE's rules (New Year, MLK, Presidents, Good Friday, Memorial, Juneteenth,
Independence, Labor, Thanksgiving, Christmas; Saturday -> Friday, Sunday -> Monday, except a Saturday
New Year). Check the exchange's own calendar for one-off closures and add them as extra_holidays.
Added 2026-11-28. Research only: the implied move is what the market prices, not a forecast.
"""
import json
import math
import pathlib
import sys
from datetime import date, timedelta

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from engine.earnings import implied_move  # noqa: E402

DELTA = 0.5
THIN = 5
RATE = 0.04
TEMPLATE = {
    "ticker": "XYZ", "spot": 50.0, "as_of": "2026-11-27", "event_date": "2026-12-12",
    "event_date_basis": "MISSING: replace with the source of the date", "rate": RATE,
    "spot_closes": {"2026-11-25": 49.1}, "hist_moves_pct": [],
    "pre": {"expiry": "2026-12-11",
            "call": {"close": 1.2, "bar_date": "2026-11-27", "volume": 40, "strike": 50.0},
            "put": {"close": 1.1, "bar_date": "2026-11-25", "volume": 3, "strike": 50.0}},
    "post": {"expiry": "2026-12-18",
             "call": {"close": 2.6, "bar_date": "2026-11-27", "volume": 25, "strike": 50.0},
             "put": None},
}


# ---------------------------------------------------------------- calendar
def _easter(y):
    """Gregorian Easter Sunday (anonymous Gregorian algorithm)."""
    a, b, c = y % 19, y // 100, y % 100
    d, e = b // 4, b % 4
    f = (b + 8) // 25
    g = (b - f + 1) // 3
    h = (19 * a + b - d - g + 15) % 30
    i, k = c // 4, c % 4
    L = (32 + 2 * e + 2 * i - h - k) % 7
    m = (a + 11 * h + 22 * L) // 451
    month = (h + L - 7 * m + 114) // 31
    day = (h + L - 7 * m + 114) % 31 + 1
    return date(y, month, day)


def _nth_weekday(y, month, weekday, n):
    """n-th weekday (0 = Monday) of the month; n = -1 is the last one."""
    if n > 0:
        d = date(y, month, 1)
        d += timedelta(days=(weekday - d.weekday()) % 7)
        return d + timedelta(weeks=n - 1)
    d = date(y, month + 1, 1) - timedelta(days=1) if month < 12 else date(y, 12, 31)
    return d - timedelta(days=(d.weekday() - weekday) % 7)


def _observed(d, new_year=False):
    if d.weekday() == 5:          # Saturday -> Friday, but NYSE doesn't close for a Saturday New Year
        return None if new_year else d - timedelta(days=1)
    if d.weekday() == 6:          # Sunday -> Monday
        return d + timedelta(days=1)
    return d


def us_market_holidays(year):
    """Full-day NYSE closures in `year`, by the exchange's rules."""
    days = [
        _observed(date(year, 1, 1), new_year=True),
        _nth_weekday(year, 1, 0, 3),            # Martin Luther King Jr. Day
        _nth_weekday(year, 2, 0, 3),            # Washington's Birthday
        _easter(year) - timedelta(days=2),      # Good Friday
        _nth_weekday(year, 5, 0, -1),           # Memorial Day
        _observed(date(year, 6, 19)),           # Juneteenth (NYSE since 2022)
        _observed(date(year, 7, 4)),
        _nth_weekday(year, 9, 0, 1),            # Labor Day
        _nth_weekday(year, 11, 3, 4),           # Thanksgiving
        _observed(date(year, 12, 25)),
    ]
    return {d for d in days if d is not None}


def trading_days(a, b, extra=()):
    """Trading days after a, up to and including b (the 2026-11-24 screen's count)."""
    hol = set(extra)
    for y in range(a.year, b.year + 1):
        hol |= us_market_holidays(y)
    n, x = 0, a
    while x < b:
        x += timedelta(days=1)
        if x.weekday() < 5 and x not in hol:
            n += 1
    return n


# ---------------------------------------------------------------- maths
def _d(s, what):
    try:
        return date.fromisoformat(s)
    except (TypeError, ValueError):
        raise ValueError(f"{what}: bad or missing date {s!r}")


def straddle(spot, as_of, expiry, call, put, spot_closes=None, rate=RATE):
    """(call, put, notes) at `as_of`, or raises ValueError when the expiry can't be used.

    notes: list of flags ("C stale ...: delta-adjusted", "P thin (...)", "C from put-call parity").
    """
    spot_closes = spot_closes or {}
    exp = _d(expiry, "expiry")
    T = (exp - as_of).days / 365
    if T <= 0:
        raise ValueError(f"expiry {expiry} is not after as_of {as_of}")
    notes, val, strikes = [], {}, []
    for typ, leg in (("C", call), ("P", put)):
        if not leg or leg.get("close") in (None, ""):
            val[typ] = None
            continue
        px = float(leg["close"])
        when = leg.get("bar_date")
        wd = _d(when, f"{typ} bar_date")
        if wd > as_of:
            raise ValueError(f"{typ} bar_date {when} is after as_of {as_of}")
        if wd != as_of:
            s_then = spot_closes.get(when)
            if s_then is None:
                notes.append(f"{typ} stale {when}, stock close that day not given: unadjusted")
            else:
                px += (DELTA if typ == "C" else -DELTA) * (spot - float(s_then))
                notes.append(f"{typ} stale {when}: delta-adjusted")
        vol = int(leg.get("volume") or 0)
        if vol < THIN:
            notes.append(f"{typ} thin ({vol} contracts)")
        if leg.get("strike") in (None, ""):
            raise ValueError(f"{typ} leg has no strike")
        strikes.append(float(leg["strike"]))
        val[typ] = px
    if val["C"] is None and val["P"] is None:
        raise ValueError("no trades in either leg")
    K = strikes[0]                       # the call's strike when it traded, else the put's
    fwd = spot - K * math.exp(-rate * T)
    if val["C"] is None:
        val["C"] = val["P"] + fwd
        notes.append("C from put-call parity")
    if val["P"] is None:
        val["P"] = val["C"] - fwd
        notes.append("P from put-call parity")
    if val["C"] <= 0 or val["P"] <= 0:
        raise ValueError("a leg is at or below zero after adjustment or parity: data inconsistent")
    return val["C"], val["P"], notes


def grade(notes, date_basis="", single_expiry=False):
    """A-D: one step per parity fill, stale leg and thin leg; two for a MISSING event date."""
    g = sum(("parity" in n) + ("stale" in n) + ("thin" in n) for n in notes)
    if str(date_basis or "").startswith("MISSING"):
        g += 2
    if single_expiry:
        g += 1
    return "A" if g == 0 else "B" if g <= 2 else "C" if g <= 4 else "D"


def event_variance(m_pre, m_post, n_pre, n_post):
    """m_event^2 = m_post^2 - (m_pre^2 / N_pre) x (N_post - 1)."""
    if n_pre <= 0:
        raise ValueError("pre-event expiry has no trading days after as_of")
    return m_post ** 2 - (m_pre ** 2 / n_pre) * (n_post - 1)


def compute(inp):
    """Every number the report needs, as a dict. Raises ValueError on unusable input."""
    S = float(inp["spot"])
    if S <= 0:
        raise ValueError("spot must be positive")
    as_of = _d(inp.get("as_of"), "as_of")
    ev = _d(inp.get("event_date"), "event_date")
    if ev < as_of:
        raise ValueError(f"event {ev} is before as_of {as_of}: record the outcome instead")
    rate = float(inp.get("rate", RATE))
    closes = inp.get("spot_closes") or {}
    extra = [_d(x, "extra_holidays") for x in inp.get("extra_holidays") or []]
    basis = inp.get("event_date_basis", "")
    pre, post = inp.get("pre"), inp.get("post")
    out = {"ticker": inp.get("ticker", ""), "spot": S, "as_of": as_of.isoformat(), "event_date": ev.isoformat(),
           "event_date_basis": basis, "method": None, "legs": [], "notes": [], "warnings": [],
           "near_term_move": None, "pre_expiry": None, "post_expiry": None, "n_pre": None, "n_post": None,
           "event_variance": None, "implied_event_move": None, "band_low": None, "band_high": None,
           "hist_avg_abs_move": None, "score_vs_hist": None, "read": None, "grade": None}

    def leg_rows(tag, side):
        for typ, key in (("C", "call"), ("P", "put")):
            leg = side.get(key) or {}
            out["legs"].append({"expiry_role": tag, "expiry": side["expiry"], "type": typ,
                                "close": leg.get("close"), "bar_date": leg.get("bar_date"),
                                "volume": leg.get("volume"), "strike": leg.get("strike")})

    m = {}
    for tag, side in (("pre", pre), ("post", post)):
        if not side:
            continue
        exp = _d(side.get("expiry"), f"{tag} expiry")
        if tag == "pre" and exp > ev:
            raise ValueError(f"pre-event expiry {exp} is after the event {ev}")
        if tag == "post" and exp < ev:
            raise ValueError(f"post-event expiry {exp} is before the event {ev}")
        if exp == ev:
            out["warnings"].append(f"{tag} expiry {exp} is the event day: check the release time "
                                   "(before the open or after the close)")
        leg_rows(tag, side)
        C, P, notes = straddle(S, as_of, side["expiry"], side.get("call"), side.get("put"), closes, rate)
        m[tag] = implied_move(S, C, P)
        out[f"{tag}_expiry"] = exp.isoformat()
        out[f"n_{tag}"] = trading_days(as_of, exp, extra)
        out["notes"] += [f"{tag} {side['expiry']}: {n}" for n in notes]
    if pre and post and _d(pre["expiry"], "pre") >= _d(post["expiry"], "post"):
        raise ValueError("pre-event expiry must be before the post-event expiry")

    if "pre" in m:
        out["near_term_move"] = m["pre"]
    if "pre" in m and "post" in m:
        out["method"] = "two_expiry"
        v = event_variance(m["pre"], m["post"], out["n_pre"], out["n_post"])
        out["event_variance"] = v
        if v <= 0:
            out["implied_event_move"] = 0.0
            out["warnings"].append("shock regime: the post-event straddle does not exceed normal variance "
                                   "(m_event^2 <= 0); move clamped to 0.0. No event premium is visible: "
                                   "check for an elevated near expiry or stale legs before using it")
        else:
            out["implied_event_move"] = math.sqrt(v)
    elif "post" in m:
        out["method"] = "single_expiry_upper_bound"
        out["implied_event_move"] = m["post"]
        out["warnings"].append("no pre-event expiry: the move to the post-event expiry includes the normal "
                               "days, so it is an upper bound for the event move")
    elif "pre" in m:
        out["method"] = "near_term_only"
        out["warnings"].append("no listed expiry spans the event yet: near-term move only, no event move")
    else:
        raise ValueError("need a pre-event or a post-event expiry")

    iem = out["implied_event_move"]
    if iem:
        out["band_low"], out["band_high"] = S * (1 - iem), S * (1 + iem)
    hist = inp.get("hist_moves_pct") or []
    if hist:
        hem = sum(abs(float(x)) for x in hist) / len(hist)
        out["hist_avg_abs_move"] = hem / 100
        if iem is not None and hem > 0 and out["method"] != "near_term_only":
            sc = 100 * iem / hem
            out["score_vs_hist"] = sc
            out["read"] = ("options cheaper than history" if sc < 0.8 else
                           "options richer than history" if sc > 1.2 else "in line with history")
    out["grade"] = grade(out["notes"], basis, out["method"] == "single_expiry_upper_bound")
    return out


# ---------------------------------------------------------------- output
def _pct(x):
    return "n/a" if x is None else f"{100 * x:.1f}%"


def calendar_cell(r):
    """The `market_expects` cell for events/calendar.csv."""
    if r["implied_event_move"] is None:
        return (f"implied move n/a: no expiry spans the event (near-term {_pct(r['near_term_move'])} "
                f"to {r['pre_expiry']}; Massive closes {r['as_of']}; grade {r['grade']})")
    kind = {"two_expiry": f"straddles {r['pre_expiry']}/{r['post_expiry']}",
            "single_expiry_upper_bound": f"upper bound, straddle {r['post_expiry']} only"}[r["method"]]
    shock = "; shock regime, clamped" if r["event_variance"] is not None and r["event_variance"] <= 0 else ""
    return f"implied move ±{_pct(r['implied_event_move'])} ({kind}; Massive closes {r['as_of']}; grade {r['grade']}{shock})"


def markdown(r):
    band = "n/a" if r["band_low"] is None else f"{r['band_low']:.2f} to {r['band_high']:.2f}"
    score = "n/a" if r["score_vs_hist"] is None else f"{r['score_vs_hist']:.2f} ({r['read']})"
    L = [f"### Implied move: {r['ticker']} event {r['event_date']} (as of {r['as_of']}, `tools/implied_move.py`)", "",
         f"Event date basis: {r['event_date_basis'] or 'MISSING'}. Spot {r['spot']:.2f} on {r['as_of']} (Massive).", "",
         "| Expiry | Role | Leg | Strike | Close | Trade date | Volume |", "|---|---|---|---|---|---|---|"]
    for g in r["legs"]:
        cells = ["no trade" if g[k] in (None, "") else str(g[k]) for k in ("strike", "close", "bar_date", "volume")]
        L.append(f"| {g['expiry']} | {g['expiry_role']} | {g['type']} | " + " | ".join(cells) + " |")
    L += ["", "| Item | Value |", "|---|---|",
          f"| Method | {r['method']} |",
          f"| Near-term move (to {r['pre_expiry'] or 'n/a'}) | {_pct(r['near_term_move'])} |",
          f"| Trading days to expiries (pre / post) | {r['n_pre'] if r['n_pre'] is not None else 'n/a'} / "
          f"{r['n_post'] if r['n_post'] is not None else 'n/a'} |",
          f"| **Implied event move** | **{_pct(r['implied_event_move'])}** |",
          f"| Band | {band} |",
          f"| Average past move | {_pct(r['hist_avg_abs_move'])} |",
          f"| Score vs history | {score} |",
          f"| Data grade | {r['grade']} |", ""]
    if r["notes"]:
        L += ["Flags: " + "; ".join(r["notes"]) + ".", ""]
    for w in r["warnings"]:
        L += [f"**Warning:** {w}.", ""]
    L += [f"`events/calendar.csv` market_expects: `{calendar_cell(r)}`", "",
          f"Model field: `\"implied_move\": {round(r['implied_event_move'], 4) if r['implied_event_move'] is not None else 'null'}`"
          + (" (upper bound)" if r["method"] == "single_expiry_upper_bound" else ""), "",
          "*What the options market prices, not a forecast. Research only.*"]
    return "\n".join(L)


REFUSALS = ("NOT_ENTITLED", "NOT_AUTHORIZED", "NOT_AUTHORISED")


def connector_refusal(raw):
    """The refusal code when the input is a Massive refusal rather than option data, else None."""
    head = raw.strip()[:2000].upper()
    if head.startswith("{"):
        try:
            obj = json.loads(raw)
        except json.JSONDecodeError:
            obj = None
        if isinstance(obj, dict) and not any(k in obj for k in ("spot", "pre", "post")):
            head = json.dumps(obj).upper()
        elif obj is not None:
            return None
    return next((code for code in REFUSALS if code in head), None)


def main(argv):
    args = argv[1:]
    if "--template" in args:
        print(json.dumps(TEMPLATE, indent=2))
        return 0
    as_json = "--json" in args
    args = [a for a in args if a != "--json"]
    if len(args) != 1:
        print(__doc__, file=sys.stderr)
        return 2
    try:
        raw = sys.stdin.read() if args[0] == "-" else pathlib.Path(args[0]).read_text()
    except OSError as e:
        print(f"implied_move: cannot read input: {e}", file=sys.stderr)
        return 1
    blocked = connector_refusal(raw)
    if blocked:
        # A connector refusal saved as input (2026-12-02): say what it means instead of a JSON parse error.
        print(f"implied_move: WARNING {blocked}: the options data is not on our plan or not authorized. "
              "Record the implied move as MISSING ('not on plan'), never a guess; Gate 7 stays failed for an event "
              "inside 30 days.", file=sys.stderr)
        return 3
    try:
        r = compute(json.loads(raw))
    except KeyError as e:
        print(f"implied_move: missing required input field {e} (python3 tools/implied_move.py --template)",
              file=sys.stderr)
        return 1
    except (json.JSONDecodeError, TypeError, ValueError) as e:
        print(f"implied_move: {type(e).__name__}: {e}", file=sys.stderr)
        return 1
    print(json.dumps(r, indent=2) if as_json else markdown(r))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
