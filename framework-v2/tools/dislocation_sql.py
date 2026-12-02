"""Full-market daily dislocation radar: an offline SQL generator and validator for Massive's grouped bars.
Research only: it finds names to read about, never trades.

    python3 tools/dislocation_sql.py pulse  [--today grouped] [--prev grouped_prev]
    python3 tools/dislocation_sql.py full   --today g_20261127 --history g_20261126,g_20261125,... (newest first)
    python3 tools/dislocation_sql.py budget [--tables 21] [--rows 12000]
    python3 tools/dislocation_sql.py selftest

It writes nothing and calls nothing. It prints SELECT statements to paste into Massive `query_data` against
tables stored with `call_api("/v2/aggs/grouped/locale/us/market/stocks/<date>", store_as=...)` (about 12,500
US symbols per call), plus the `drop_table` list for afterwards (the workspace is SQLite; see the cap below).

Grouped-bar fields (search_endpoints 2026-11-28): T, c, h, l, n, o, otc, t, v, vw. Stored in the workspace (two
real stores, 2026-11-27 and 2026-11-25) the columns are T, v, vw, o, c, h, l, t_2, n: `t` is renamed `t_2`
because SQLite names are case-insensitive and `T` exists, and `otc` is absent. One grouped table is about
12,500 rows, ~0.54 MB compressed / 1.1 MB uncompressed; the workspace reported its cap as 32.0 MB compressed /
250 MB uncompressed (not the 64 MB in older notes). There is NO previous close in the reply, so a one-day move
needs the previous session's grouped bar: the daily pulse reuses today's table (0 extra calls) and needs ONE
extra call for the previous session unless it is already loaded.

Queries (every one filters to liquid, clean US equity symbols: close >= $3, dollar volume v*vw >= $1M, symbol
of capital letters with at most a one-letter share class after a dot, no 5-letter W/U/R warrants, units, rights):
  1. air_pocket   1-day fall of -8% to -40% on >= 2.0x normal dollar volume
  2. washout      5-day or 20-day fall of -15% to -45% that never tripped the 1-day alert (slow bleeds: forced
                  institutional or spin-off selling); needs --history with >= 20 sessions for the 20-day leg
  3. breakout     1-day rise of +8% or more on >= 2.5x normal dollar volume (post-earnings drift candidates)
  4. breadth      counts of liquid stocks down >= 8% and up >= 8%, and the median move: one name's air-pocket vs
                  a broad selloff
  "Normal" dollar volume: the median of the history sessions in `full` mode; the previous session alone in
  `pulse` mode (noisier, so the pulse uses the extreme thresholds: -15% or worse on >= 3x).
  The baseline must clear the same $1M floor: the first live pulse (2026-11-27 vs 2026-11-25) flagged a symbol
  at -28.9% on 113.65x because its previous session traded about $10k, a thin-baseline artifact (fixed the
  same day).
Added 2026-11-28.
"""
import argparse
import sqlite3
import sys

PULSE = {"drop_lo": -0.40, "drop_hi": -0.15, "vol_x": 3.0}
AIR = {"drop_lo": -0.40, "drop_hi": -0.08, "vol_x": 2.0}
WASH = {"lo": -0.45, "hi": -0.15}
BREAK = {"up": 0.08, "vol_x": 2.5}
MOVE = 0.08
MIN_CLOSE, MIN_DVOL = 3.0, 1e6
WORKSPACE_MB = 32          # compressed cap reported by the workspace on 2026-11-28
COLUMNS = ("T", "v", "vw", "o", "c", "h", "l", "t_2", "n")   # as stored


def _ident(name):
    if not name or not (name[0].isalpha() or name[0] == "_") or not all(ch.isalnum() or ch == "_" for ch in name):
        raise ValueError(f"bad table name '{name}'")
    return name


def clean(alias):
    """WHERE fragment: liquid, clean equity symbols (GLOB is case-sensitive in SQLite)."""
    a = alias
    return (f"{a}.c >= {MIN_CLOSE} AND {a}.v * {a}.vw >= {MIN_DVOL:.0f} "
            f"AND {a}.T NOT GLOB '*[^A-Z.]*' AND length({a}.T) BETWEEN 1 AND 7 "
            f"AND ({a}.T NOT GLOB '*.*' OR {a}.T GLOB '[A-Z]*.[A-Z]') "
            f"AND NOT (length({a}.T) = 5 AND substr({a}.T, 5, 1) IN ('W', 'U', 'R'))")


def _history_cte(history):
    """WITH-clause pieces: h (day index, T, c, dvol) over the history tables, newest first (day 1 = previous)."""
    parts = [f"SELECT {i} AS d, T, c, v * vw AS dvol FROM {_ident(t)}" for i, t in enumerate(history, 1)]
    return "h AS (\n  " + "\n  UNION ALL ".join(parts) + "\n)"


def _median_dvol_cte():
    # SQLite has no MEDIAN: rank each ticker's history dollar volumes and average the middle one or two.
    return ("ranked AS (SELECT T, dvol, ROW_NUMBER() OVER (PARTITION BY T ORDER BY dvol) AS rn, "
            "COUNT(*) OVER (PARTITION BY T) AS cnt FROM h),\n"
            "normal AS (SELECT T, AVG(dvol) AS dvol FROM ranked "
            "WHERE rn IN ((cnt + 1) / 2, (cnt + 2) / 2) GROUP BY T)")


def base_cte(today, history):
    """today joined to the previous session (d = 1) and to normal dollar volume."""
    return ("WITH " + _history_cte(history) + ",\n" + _median_dvol_cte() + ",\n"
            f"cur AS (SELECT x.T, x.c, x.v * x.vw AS dvol, p.c AS prev_c, nm.dvol AS normal_dvol "
            f"FROM {_ident(today)} x JOIN h p ON p.T = x.T AND p.d = 1 JOIN normal nm ON nm.T = x.T "
            f"WHERE {clean('x')} AND p.c > 0 AND nm.dvol >= {MIN_DVOL:.0f})\n")


def air_pocket(today, history, p=AIR):
    return (base_cte(today, history) +
            "SELECT T, prev_c, c, ROUND(c / prev_c - 1, 4) AS move_1d, ROUND(dvol / 1e6, 2) AS dvol_mn, "
            "ROUND(dvol / normal_dvol, 2) AS vol_x FROM cur "
            f"WHERE c / prev_c - 1 BETWEEN {p['drop_lo']} AND {p['drop_hi']} AND dvol >= {p['vol_x']} * normal_dvol "
            "ORDER BY move_1d ASC, T")


def breakout(today, history, p=BREAK):
    return (base_cte(today, history) +
            "SELECT T, prev_c, c, ROUND(c / prev_c - 1, 4) AS move_1d, ROUND(dvol / 1e6, 2) AS dvol_mn, "
            "ROUND(dvol / normal_dvol, 2) AS vol_x FROM cur "
            f"WHERE c / prev_c - 1 >= {p['up']} AND dvol >= {p['vol_x']} * normal_dvol ORDER BY move_1d DESC, T")


def washout(today, history, p=WASH):
    if len(history) < 5:
        raise ValueError("washout needs at least 5 history sessions (20 for the 20-day leg)")
    d20 = 20 if len(history) >= 20 else None
    return ("WITH " + _history_cte(history) + ",\n"
            f"cur AS (SELECT x.T, x.c, p1.c AS c1, p5.c AS c5{', p20.c AS c20' if d20 else ', NULL AS c20'} "
            f"FROM {_ident(today)} x JOIN h p1 ON p1.T = x.T AND p1.d = 1 JOIN h p5 ON p5.T = x.T AND p5.d = 5 "
            + (f"LEFT JOIN h p20 ON p20.T = x.T AND p20.d = 20 " if d20 else "") +
            f"WHERE {clean('x')} AND p1.c > 0 AND p5.c > 0)\n"
            "SELECT T, c, ROUND(c / c1 - 1, 4) AS move_1d, ROUND(c / c5 - 1, 4) AS move_5d, "
            "ROUND(c / c20 - 1, 4) AS move_20d FROM cur "
            f"WHERE c / c1 - 1 > {AIR['drop_hi']} AND (c / c5 - 1 BETWEEN {p['lo']} AND {p['hi']} "
            f"OR (c20 > 0 AND c / c20 - 1 BETWEEN {p['lo']} AND {p['hi']})) "
            "ORDER BY MIN(c / c5, COALESCE(c / c20, 9)) ASC, T")


def breadth(today, prev):
    t, pv = _ident(today), _ident(prev)
    return (f"WITH m AS (SELECT x.c / p.c - 1 AS r FROM {t} x JOIN {pv} p ON p.T = x.T "
            f"WHERE {clean('x')} AND p.c > 0),\n"
            "o AS (SELECT r, ROW_NUMBER() OVER (ORDER BY r) AS rn, COUNT(*) OVER () AS cnt FROM m)\n"
            f"SELECT (SELECT COUNT(*) FROM m) AS liquid, "
            f"(SELECT COUNT(*) FROM m WHERE r <= -{MOVE}) AS down_8pct, "
            f"(SELECT COUNT(*) FROM m WHERE r >= {MOVE}) AS up_8pct, "
            "(SELECT ROUND(AVG(r), 4) FROM o WHERE rn IN ((cnt + 1) / 2, (cnt + 2) / 2)) AS median_move")


def pulse(today="grouped", prev="grouped_prev"):
    """Step 2b: breadth plus the extreme air-pocket list (normal = the previous session)."""
    return {"breadth": breadth(today, prev), "extreme_air_pocket": air_pocket(today, [prev], PULSE),
            "drop": [today, prev]}


def full(today, history):
    q = {"air_pocket": air_pocket(today, history), "breakout": breakout(today, history),
         "breadth": breadth(today, history[0]), "drop": [today] + list(history)}
    if len(history) >= 5:
        q["washout"] = washout(today, history)
    return q


def budget(tables, rows, bytes_per_row=44):
    """Workspace use in compressed MB vs the 32 MB cap. 44 bytes a row is measured: 12,468 rows stored as 535.4 KB
    compressed (2026-11-27 grouped bar)."""
    mb = tables * rows * bytes_per_row / 1e6
    return mb, mb <= WORKSPACE_MB * 0.8


def validate(sql, con=None):
    """Run one generated statement on an in-memory fixture with Massive's grouped schema. Refuses anything but a
    single read-only SELECT. Returns (column names, rows)."""
    s = sql.strip().rstrip(";")
    if ";" in s:
        raise ValueError("one statement only")
    head = s.split(None, 1)[0].upper()
    if head not in ("SELECT", "WITH"):
        raise ValueError("read-only SELECT / WITH only")
    for word in ("INSERT ", "UPDATE ", "DELETE ", "CREATE ", "ALTER ", "ATTACH ", "PRAGMA ", "DROP "):
        if word in s.upper():
            raise ValueError(f"write statement ({word.strip()}) not allowed")
    own = con is None
    con = con or sqlite3.connect(":memory:")
    try:
        cur = con.execute(s)
        return [d[0] for d in cur.description], cur.fetchall()
    finally:
        if own:
            con.close()


def fixture(con, name, rows):
    """Create one grouped-bar table: rows of (T, c, v, vw) with o/h/l/n/t filled from them."""
    con.execute(f"CREATE TABLE {_ident(name)} (T TEXT, v REAL, vw REAL, o REAL, c REAL, h REAL, l REAL, "
                "t_2 INTEGER, n INTEGER)")
    con.executemany(f"INSERT INTO {name} VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
                    [(T, v, vw, c, c, c, c, 0, 100) for T, c, v, vw in rows])


def selftest():
    """A deterministic fixture: one air-pocket, one slow bleed, one breakout, noise and junk symbols."""
    con = sqlite3.connect(":memory:")
    hist = [f"g{i}" for i in range(1, 21)]
    base = {"AAA": 50.0, "BBB": 40.0, "CCC": 20.0, "DDD": 30.0, "EEEEW": 10.0, "low": 9.0, "PENNY": 2.0, "BRK.B": 400.0}
    for i, name in enumerate(hist, 1):           # i = sessions back
        rows = []
        for T, px in base.items():
            c = px
            if T == "BBB":
                c = 40.0 * (1 - 0.012 * (20 - i)) if i <= 20 else 40.0   # drifts down into today
            rows.append((T, c, 100_000.0, c))
        fixture(con, name, rows)
    today = [("AAA", 39.0, 400_000.0, 39.0),     # -22% on 3.1x normal dollar volume: air-pocket (and pulse)
             ("BBB", 40.0 * (1 - 0.012 * 20) * 0.97, 100_000.0, 30.0),   # slow bleed: -3% today, ~-25% in 20 days
             ("CCC", 22.0, 300_000.0, 22.0),     # +10% on 3.3x: breakout
             ("DDD", 30.3, 100_000.0, 30.3),     # noise
             ("EEEEW", 5.0, 1_000_000.0, 5.0),   # warrant: excluded
             ("low", 4.0, 1_000_000.0, 4.0),     # lowercase symbol: excluded
             ("PENNY", 1.0, 5_000_000.0, 1.0),   # under $3: excluded
             ("BRK.B", 401.0, 10_000.0, 401.0)]  # share class kept
    fixture(con, "today", today)
    q = full("today", hist)
    out = {k: validate(v, con) for k, v in q.items() if k != "drop"}
    p = pulse("today", "g1")
    out["pulse_breadth"] = validate(p["breadth"], con)
    out["pulse_extreme"] = validate(p["extreme_air_pocket"], con)
    con.close()
    return out


def main(argv):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("command", choices=("pulse", "full", "budget", "selftest"))
    ap.add_argument("--today", default="grouped")
    ap.add_argument("--prev", default="grouped_prev")
    ap.add_argument("--history", default="")
    ap.add_argument("--tables", type=int, default=21)
    ap.add_argument("--rows", type=int, default=12000)
    a = ap.parse_args(argv[1:])
    if a.command == "budget":
        mb, ok = budget(a.tables, a.rows)
        print(f"{a.tables} table(s) x {a.rows} rows ~ {mb:.1f} MB of the {WORKSPACE_MB} MB workspace (estimate): "
              + ("fits with room" if ok else "TOO CLOSE: drop tables between queries"))
        return 0 if ok else 1
    if a.command == "selftest":
        for k, (cols, rows) in selftest().items():
            print(f"-- {k}: {', '.join(cols)}")
            for r in rows:
                print("   ", r)
        return 0
    if a.command == "pulse":
        q = pulse(a.today, a.prev)
    else:
        hist = [h for h in a.history.split(",") if h]
        if not hist:
            print("full needs --history (newest first)")
            return 2
        q = full(a.today, hist)
    con = _schema_only(a.today, q["drop"])
    try:                       # closed even when a query fails validation (fixed 2026-12-02: ResourceWarning)
        for k, v in q.items():
            if k == "drop":
                continue
            validate(v, con)
            print(f"-- {k}\n{v};\n")
    finally:
        con.close()
    print("-- afterwards, free the workspace (rule 20): " + ", ".join(f"query_data(action='drop_table', table='{t}')"
                                                                     for t in q["drop"]))
    return 0


def _schema_only(today, tables):
    con = sqlite3.connect(":memory:")
    for t in dict.fromkeys([today] + list(tables)):
        fixture(con, t, [])
    return con


if __name__ == "__main__":
    sys.exit(main(sys.argv))
