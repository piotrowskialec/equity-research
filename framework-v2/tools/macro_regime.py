"""Macro regime and 155-year forward analogs: read-only, offline, deterministic. Research only.

    python3 tools/macro_regime.py [regime]  [--as-of YYYY-MM-DD]   state vector + analogs + playbook
    python3 tools/macro_regime.py analogs   [--as-of ...] [--min-episodes 5] [--gap-months 24]
    python3 tools/macro_regime.py playbook  [--as-of ...]
    python3 tools/macro_regime.py record <endpoint> <payload-file> [--source TEXT] [--recorded-on YYYY-MM-DD]
    python3 tools/macro_regime.py tape <rows.csv>     append the day's 22 ETF closes to macro/market_tape.csv

Inputs (no network):
  ../data/history/*.csv     spx_monthly (Shiller, 1871-), cpi_us_monthly (1913-), ust10y_monthly (1953-),
                            vix_daily (1990-), wti_daily / brent_daily (1986- / 1987-), gold_monthly (1833-),
                            fx_daily (1971-). Quirks from manifest.json are handled below.
  macro/snapshots.csv       CRLF, append-only ledger of Massive /fed/v1/* replies, one row per
                            (date, endpoint, field). Written only by `record`. Optional: with no ledger the
                            regime falls back to the local archive and says which inputs are missing.

The five axes (each value printed with its date, source and historical percentile where the archive has
a history to rank it against; "n/a" where it doesn't, never an estimate):
  1. Rates & curve: 10Y level and 12-month change (vs 1953-), 2s10s and 3M-10Y (live only).
  2. Inflation & real rates: headline and core YoY, the 12-month change in YoY, real 10Y = 10Y - CPI YoY
     (vs 1914-), plus live PCE and inflation expectations.
  3. Credit & funding: VIX (vs 1990-), live SOFR - IORB and 90-day commercial paper over EFFR / SOFR / 3M bill.
  4. Labor & growth: Sahm rule (3-month average unemployment minus the lowest 3-month average of the
     previous 12 months; >= 0.50pp = recessionary stress), job openings and wage growth (live only).
  5. Energy, commodity & FX: WTI 12-month change, Brent - WTI spread, gold 12-month change and an
     equal-weight USD move vs six majors (vs 1971- or since the series starts).

Analogs (strictly causal). For each month t, using only what was known at the end of t:
  10Y = the month's average (ust10y_monthly from 1953-04, Shiller's long rate before); its 12-month change;
  CPI YoY of month t-1 (CPI is published the following month; cpi_us_monthly from 1913, Shiller CPI before,
  never mixed in one ratio); CAPE = Shiller real price / 10-year average real earnings lagged 3 months
  (earnings are reported late); oil / vol shock = WTI 12-month change >= +25% or VIX monthly average >= 25.
  Entry is the NEXT month's average (Shiller SP500 is a monthly average of daily closes, so you can't trade
  at month t's own average), and outcomes are measured over 12 and 36 months from there: price return only
  (dividends are not in Shiller's recent rows), worst peak-to-trough fall inside the 36 months on monthly
  averages (understates intramonth falls). The last 36 months have no complete outcome and are excluded.
  Matched months are clustered into episodes: a new episode starts when a matched month is >= 24 months after
  the previous matched month, and each episode counts once (its first month), so 1979-81 is one draw, not 30.
  Criteria, in order of importance: rates direction, inflation band, CAPE quintile, 10Y level within 1.5pp,
  oil/vol shock. If fewer than --min-episodes episodes match, the last criterion is dropped, and so on (the
  output names what was dropped). CAPE after 2023-09 (Shiller's last complete month) is a proxy, shown as a
  range: real earnings held at the 2023-09 level (upper bound) and grown at their 2013-2023 real rate.

Thresholds marked JUDGMENT below are analyst choices, not data; they are named so they can be argued with.
Added 2026-11-28.
"""
import argparse
import bisect
import csv
import io
import json
import math
import pathlib
import sys
from datetime import date, timedelta

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))

DATA = ROOT.parent / "data" / "history"
LEDGER = ROOT / "macro" / "snapshots.csv"
# Cross-asset and sector tape (added 2026-11-28): 22 liquid ETFs taken from the SAME Massive grouped daily bar the
# routine already loads (step 2b): 0 extra calls a day. CRLF, append-only, one row per (date, ticker).
TAPE = ROOT / "macro" / "market_tape.csv"
TAPE_FIELDS = ["date", "ticker", "close", "day_value_mn", "source"]
TAPE_GROUPS = {
    "Broad & size": ("SPY", "QQQ", "IWM"),
    "Credit & rates": ("HYG", "LQD", "IEF", "TLT"),
    "Commodities & FX": ("USO", "GLD", "UUP"),
    "Sectors": ("XLK", "XLC", "XLV", "XBI", "XLF", "XLI", "XLY", "XLP", "XLB", "XLE", "XLU", "XLRE"),
}
TAPE_TICKERS = tuple(t for g in TAPE_GROUPS.values() for t in g)
SECTOR_NAMES = {"XLK": "Technology", "XLC": "Communication", "XLV": "Health Care", "XBI": "Biotech",
                "XLF": "Financials", "XLI": "Industrials", "XLY": "Cons. Discretionary", "XLP": "Cons. Staples",
                "XLB": "Materials", "XLE": "Energy", "XLU": "Utilities", "XLRE": "Real Estate"}
TAPE_WINDOW = 21          # tape dates the pulse compares across (about one month once the tape has grown)
LEDGER_FIELDS = ["date", "endpoint", "field", "value", "source", "recorded_on"]

# Verified on our plan 2026-11-28 (logs/2026-11-27/connectors.md). A reply drops every column that is empty
# on all its rows, so every field is optional.
ENDPOINTS = {
    "treasury-yields": ["yield_1_month", "yield_3_month", "yield_1_year", "yield_2_year", "yield_5_year",
                        "yield_10_year", "yield_30_year"],
    "inflation": ["cpi", "cpi_core", "pce", "pce_core", "pce_spending", "cpi_year_over_year"],
    "inflation-expectations": ["model_1_year", "model_5_year", "model_10_year", "model_30_year",
                               "market_5_year", "market_10_year", "forward_years_5_to_10"],
    "labor-market": ["unemployment_rate", "labor_force_participation_rate", "avg_hourly_earnings",
                     "job_openings"],
    "funding-conditions": [
        "effective_fed_funds_rate", "interest_on_reserve_balances", "fed_funds_target_upper",
        "fed_funds_target_lower", "secured_overnight_financing_rate", "sofr_volume", "sofr_25th_percentile",
        "sofr_75th_percentile", "overnight_bank_funding_rate", "obfr_volume", "obfr_25th_percentile",
        "obfr_75th_percentile", "effective_fed_funds_volume", "tri_party_general_collateral_rate",
        "tri_party_general_collateral_volume", "tgcr_25th_percentile", "tgcr_75th_percentile",
        "fed_overnight_reverse_repo_treasury_amount", "fed_overnight_repo_treasury_amount",
        "nonfinancial_commercial_paper_90d_rate", "financial_commercial_paper_90d_rate"],
}
# Schema fallbacks: short names a future reply (or a hand-saved JSON) might use for the same series.
ALIASES = {
    "secured_overnight_financing_rate": ("sofr",),
    "interest_on_reserve_balances": ("iorb", "interest_on_reserves"),
    "effective_fed_funds_rate": ("effr", "fed_funds_effective"),
    "yield_10_year": ("ten_year", "10_year", "dgs10"),
    "yield_2_year": ("two_year", "2_year", "dgs2"),
    "yield_3_month": ("three_month", "3_month", "dgs3mo"),
    "unemployment_rate": ("unrate",),
    "financial_commercial_paper_90d_rate": ("cp_financial_90d",),
    "nonfinancial_commercial_paper_90d_rate": ("cp_nonfinancial_90d",),
}
CANON = {a: k for k, al in ALIASES.items() for a in al}
MONTHLY = ("inflation", "inflation-expectations", "labor-market")   # rows dated the 1st of the month

# JUDGMENT thresholds (set 2026-11-28). VIX >= 25 and Sahm >= 0.50pp come from the user's brief; the funding
# spreads have no local history to calibrate against: revisit once the ledger holds 250+ funding rows.
VIX_STRESS = 25.0
SAHM_TRIGGER = 0.50
SOFR_IORB_STRESS_BP = 10.0
CP_BILL_STRESS_BP = 50.0
RATES_HIGH_PCT = 0.70          # 10Y at or above its 70th percentile since 1953
RATES_RISING_BP = 50.0         # or up 50bp+ in 12 months
STICKY_INFLATION = 3.0         # headline or core CPI YoY at or above 3%
DISINFLATION_MAX = 3.0
LOW_VOL_VIX = 20.0
STALE_DAYS = 45                # an input older than this (vs the as-of date) is flagged STALE
# Analog criteria (JUDGMENT): direction dead band, inflation bands, level band, shock size.
DIRECTION_BAND = 0.25          # pp: 12-month 10Y change within +/-0.25pp is "flat"
INFLATION_BANDS = (0.0, 2.0, 3.0, 5.0, 8.0)   # <0 deflation, 0-2 low, 2-3 moderate, 3-5 elevated, 5-8, 8+
LEVEL_BAND = 1.5               # pp
OIL_SHOCK = 0.25               # WTI up 25%+ in 12 months
CAPE_EARNINGS_LAG = 3          # months
MIN_EPISODES = 5
GAP_MONTHS = 24
HORIZON_MONTHS = 36


# ---------------------------------------------------------------------------------------------- utils

def _f(s):
    try:
        v = float(s)
    except (TypeError, ValueError):
        return None
    return v if math.isfinite(v) else None


def mkey(s):
    """'YYYY-MM' or 'YYYY-MM-DD' (or a date) -> month index y*12 + m - 1."""
    s = s.isoformat() if isinstance(s, date) else str(s)
    return int(s[:4]) * 12 + int(s[5:7]) - 1


def mlabel(k):
    return f"{k // 12:04d}-{k % 12 + 1:02d}"


def quantile(vals, q):
    """Linear-interpolation quantile of a list (None if empty)."""
    v = sorted(vals)
    if not v:
        return None
    pos = (len(v) - 1) * q
    lo, hi = math.floor(pos), math.ceil(pos)
    return v[lo] + (v[hi] - v[lo]) * (pos - lo)


def pct_rank(sorted_vals, x):
    """Share of history at or below x (ties count half). sorted_vals must be sorted."""
    if not sorted_vals or x is None:
        return None
    lo, hi = bisect.bisect_left(sorted_vals, x), bisect.bisect_right(sorted_vals, x)
    return (lo + 0.5 * (hi - lo)) / len(sorted_vals)


def fmt_pct(x, signed=False, nd=1):
    if x is None:
        return "n/a"
    return f"{x:+.{nd}%}" if signed else f"{x:.{nd}%}"


def fmt_num(x, unit="", nd=2, signed=False):
    if x is None:
        return "n/a"
    return (f"{x:+.{nd}f}" if signed else f"{x:.{nd}f}") + unit


def _read(path):
    with open(path, newline="") as fh:
        return list(csv.DictReader(fh))


def _daily(path, col="Price", datecol="Date"):
    out = []
    for r in _read(path):
        v = _f(r.get(col))
        if v is not None and v > 0:
            out.append((date.fromisoformat(r[datecol][:10]), v))
    out.sort()
    return out


def _on_or_before(series, d):
    """Last (date, value) of a sorted daily series on or before d, or None."""
    i = bisect.bisect_right([x[0] for x in series], d) if series else 0
    return series[i - 1] if i else None


def _month_end(series):
    """{month index: last value in that month} from a sorted daily series."""
    out = {}
    for d, v in series:
        out[mkey(d)] = v
    return out


def _month_avg(series):
    acc = {}
    for d, v in series:
        acc.setdefault(mkey(d), []).append(v)
    return {k: sum(v) / len(v) for k, v in acc.items()}


# -------------------------------------------------------------------------------------------- history

class History:
    """The local archive, stitched causally (see module docstring)."""

    def __init__(self, data_dir=DATA):
        d = pathlib.Path(data_dir)
        self.dir = d
        spx = _read(d / "spx_monthly.csv")
        self.spx, self.div, self.shiller_cpi, self.lir, self.real_price, self.real_earn = {}, {}, {}, {}, {}, {}
        for r in spx:
            k = mkey(r["Date"])
            p = _f(r["SP500"])
            if p:
                self.spx[k] = p
            # manifest.json: recent Dividend/Earnings/CPI/PE10 cells are blank or 0.0 = missing
            for dst, col in ((self.div, "Dividend"), (self.shiller_cpi, "Consumer Price Index"),
                             (self.lir, "Long Interest Rate"), (self.real_price, "Real Price"),
                             (self.real_earn, "Real Earnings")):
                v = _f(r.get(col))
                if v:
                    dst[k] = v
        self.cpi = {mkey(r["Date"]): _f(r["Index"]) for r in _read(d / "cpi_us_monthly.csv") if _f(r["Index"])}
        self.ust = {mkey(r["Date"]): _f(r["Rate"]) for r in _read(d / "ust10y_monthly.csv") if _f(r["Rate"]) is not None}
        self.vix = _daily(d / "vix_daily.csv", "CLOSE", "DATE")
        self.wti = _daily(d / "wti_daily.csv")
        self.brent = _daily(d / "brent_daily.csv")
        self.gold = {}
        for r in _read(d / "gold_monthly.csv"):
            v = _f(r["Price"])
            if v:
                self.gold[mkey(r["Date"] + "-01" if len(r["Date"]) == 7 else r["Date"])] = v
        self.fx_cols = ("Euro", "Japan", "United Kingdom", "Switzerland", "Canada", "Australia")
        self.fx = []
        for r in _read(d / "fx_daily.csv"):
            vals = {c: _f(r.get(c)) for c in self.fx_cols}
            vals = {c: v for c, v in vals.items() if v}
            if vals:
                self.fx.append((date.fromisoformat(r["Date"]), vals))
        self.fx.sort(key=lambda x: x[0])
        self._derive()

    def _derive(self):
        # 10Y: ust10y_monthly where it exists (1953-04 on), Shiller's long rate before.
        self.y10 = dict(self.lir)
        self.y10.update(self.ust)
        # CPI YoY within one series: cpi_us_monthly where both months exist, else Shiller CPI.
        self.cpi_yoy = {}
        for k in set(self.cpi) | set(self.shiller_cpi):
            for src in (self.cpi, self.shiller_cpi):
                if k in src and k - 12 in src:
                    self.cpi_yoy[k] = src[k] / src[k - 12] - 1
                    break
        # Causal CAPE: real price / mean real earnings of the 120 months ending CAPE_EARNINGS_LAG months back.
        self.e10, self.cape = {}, {}
        keys = sorted(self.real_earn)
        for k in range(keys[0] + 119, keys[-1] + 1):
            win = [self.real_earn.get(j) for j in range(k - 119, k + 1)]
            if all(win):
                self.e10[k] = sum(win) / 120
        for k, rp in self.real_price.items():
            e = self.e10.get(k - CAPE_EARNINGS_LAG)
            if e:
                self.cape[k] = rp / e
        self.cape_anchor = max(self.cape)
        wti_m = _month_avg(self.wti)
        self.oil12 = {k: wti_m[k] / wti_m[k - 12] - 1 for k in wti_m if k - 12 in wti_m}
        self.vix_m = _month_avg(self.vix)

    def real_cpi_ratio(self, a, b):
        """CPI(b) / CPI(a) from one series, or None."""
        for src in (self.cpi, self.shiller_cpi):
            if a in src and b in src:
                return src[b] / src[a]
        return None

    def cape_proxy(self, k):
        """(frozen-earnings CAPE, grown-earnings CAPE, basis) for a month after Shiller's last CAPE."""
        a = self.cape_anchor
        if k <= a and k in self.cape:
            return self.cape[k], self.cape[k], f"Shiller data, earnings lagged {CAPE_EARNINGS_LAG} months"
        if k not in self.spx:
            return None, None, "no S&P 500 average for that month"
        cpi_k = max((j for j in self.cpi if j <= k), default=None)
        if cpi_k is None or a not in self.cpi:
            return None, None, "no CPI to deflate with"
        frozen = self.cape[a] * (self.spx[k] / self.spx[a]) * (self.cpi[a] / self.cpi[cpi_k])
        ea, eb = self.e10.get(a - CAPE_EARNINGS_LAG), self.e10.get(a - CAPE_EARNINGS_LAG - 120)
        g = (ea / eb) ** 0.1 - 1 if ea and eb else 0.0
        grown = frozen / (1 + g) ** ((k - a) / 12)
        return frozen, grown, (f"proxy: CAPE {mlabel(a)} {self.cape[a]:.1f} x S&P 500 {mlabel(a)}->{mlabel(k)} / "
                               f"CPI {mlabel(a)}->{mlabel(cpi_k)}; upper bound holds real earnings flat, lower "
                               f"grows them {g:.1%}/yr (their 10-year real rate to {mlabel(a)})")


# --------------------------------------------------------------------------------------------- ledger

def parse_payload(text):
    """Rows from a Massive reply saved to a file: the CSV text call_api returns (anything after the first
    blank line, such as the next-page hint, is ignored), a JSON {"results": [...]}, a JSON list, or the
    {"result": "<csv>"} wrapper. Returns a list of {field: string}."""
    text = text.strip().lstrip("﻿")
    if text[:1] in "{[":
        obj = json.loads(text)
        if isinstance(obj, dict) and isinstance(obj.get("result"), str):
            return parse_payload(obj["result"])
        rows = obj.get("results", []) if isinstance(obj, dict) else obj
        return [{k: ("" if v is None else str(v)) for k, v in r.items()} for r in rows]
    lines = []
    for ln in text.splitlines():
        if not ln.strip():
            break
        lines.append(ln)
    return list(csv.DictReader(lines))


def read_tape(path=TAPE):
    """{date: {ticker: close}} from macro/market_tape.csv (empty when the file is missing)."""
    path = pathlib.Path(path)
    out = {}
    if not path.exists():
        return out
    with open(path, newline="") as fh:
        for r in csv.DictReader(fh):
            v = _f(r.get("close"))
            if v:
                out.setdefault(r["date"], {})[r["ticker"]] = v
    return out


def tape_problems(path=TAPE):
    """Header, CRLF, (date, ticker) uniqueness and value checks for macro/market_tape.csv (check_coverage.py)."""
    path = pathlib.Path(path)
    if not path.exists():
        return []
    raw = path.read_bytes()
    lines = raw.split(b"\n")
    out = []
    if lines[-1] != b"" or any(not ln.endswith(b"\r") for ln in lines[:-1]):
        out.append("not every line ends in CRLF (rule 30)")
    rows = list(csv.reader(io.StringIO(raw.decode())))
    if not rows or rows[0] != TAPE_FIELDS:
        return out + [f"header must be {','.join(TAPE_FIELDS)}"]
    seen, last = set(), ""
    for i, r in enumerate(rows[1:], 2):
        if len(r) != len(TAPE_FIELDS):
            out.append(f"line {i}: {len(r)} columns")
            continue
        rec = dict(zip(TAPE_FIELDS, r))
        try:
            date.fromisoformat(rec["date"])
        except ValueError:
            out.append(f"line {i}: bad date '{rec['date']}'")
            continue
        if rec["date"] < last:
            out.append(f"line {i}: date {rec['date']} before an earlier row's {last} (append-only, oldest first)")
        last = max(last, rec["date"])
        if rec["ticker"] not in TAPE_TICKERS:
            out.append(f"line {i}: ticker {rec['ticker']} is not one of the 22 tape ETFs")
        if (rec["date"], rec["ticker"]) in seen:
            out.append(f"line {i}: duplicate ({rec['date']}, {rec['ticker']})")
        seen.add((rec["date"], rec["ticker"]))
        c, dv = _f(rec["close"]), _f(rec["day_value_mn"])
        if c is None or c <= 0:
            out.append(f"line {i}: close '{rec['close']}' must be a positive number")
        if dv is None or dv < 0:
            out.append(f"line {i}: day_value_mn '{rec['day_value_mn']}' must be a number >= 0")
        if not rec["source"].strip():
            out.append(f"line {i}: no source")
    return out


def append_tape(text, path=TAPE):
    """Append tape rows (CSV text with TAPE_FIELDS) idempotently: a (date, ticker) already recorded with the same
    close is skipped; a different close is refused (a data problem, not a revision). Refuses the whole batch on any
    bad row. Returns (added, skipped)."""
    rows = list(csv.DictReader(io.StringIO(text.strip() + "\n")))
    if not rows or list(rows[0]) != TAPE_FIELDS:
        raise ValueError(f"header must be {','.join(TAPE_FIELDS)}")
    have = {}
    path = pathlib.Path(path)
    if path.exists():
        with open(path, newline="") as fh:
            have = {(r["date"], r["ticker"]): r["close"] for r in csv.DictReader(fh)}
    last = max((d for d, _ in have), default="")
    new = []
    for r in sorted(rows, key=lambda r: (r["date"], r["ticker"])):
        date.fromisoformat(r["date"])
        if r["ticker"] not in TAPE_TICKERS:
            raise ValueError(f"{r['ticker']} is not one of the 22 tape ETFs")
        if not (_f(r["close"]) or 0) > 0 or _f(r["day_value_mn"]) is None or not r["source"].strip():
            raise ValueError(f"bad row {r}")
        key = (r["date"], r["ticker"])
        if key in have:
            if abs(float(have[key]) - float(r["close"])) > 1e-9:
                raise ValueError(f"{key} already recorded with close {have[key]}, not {r['close']}")
            continue
        if r["date"] < last:
            raise ValueError(f"{key} is older than the tape's last date {last}: append-only")
        new.append(r)
        have[key] = r["close"]                     # a repeat inside the same batch is checked like a recorded row
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\r\n")
    if not path.exists():
        w.writerow(TAPE_FIELDS)
    for r in new:
        w.writerow([r[k] for k in TAPE_FIELDS])
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes((path.read_bytes() if path.exists() else b"") + buf.getvalue().encode())
    return len(new), len(rows) - len(new)


def tape_pulse(tape, as_of):
    """Changes across the last TAPE_WINDOW tape dates on or before as_of; None when fewer than 2 dates."""
    ds = sorted(d for d in tape if d <= as_of.isoformat())[-TAPE_WINDOW:]
    if len(ds) < 2:
        return None
    a, b = tape[ds[0]], tape[ds[-1]]
    ch = {t: b[t] / a[t] - 1 for t in TAPE_TICKERS if t in a and t in b}

    def ratio(x, y):
        if all(k in a and k in b for k in (x, y)):
            return b[x] / b[y], (b[x] / b[y]) / (a[x] / a[y]) - 1
        return None, None
    sectors = sorted(((ch[t], t) for t in TAPE_GROUPS["Sectors"] if t in ch), key=lambda x: (x[0], x[1]))
    return {"from": ds[0], "to": ds[-1], "sessions": len(ds) - 1, "change": ch,
            "credit": ratio("HYG", "IEF"), "size": ratio("IWM", "SPY"),
            "weakest": sectors[:3], "strongest": sectors[::-1][:3],
            "missing": [t for t in TAPE_TICKERS if t not in b]}


def render_tape(pulse):
    L = ["## Live Cross-Asset & Sector Pulse (macro/market_tape.csv)", ""]
    if pulse is None:
        return L + ["- not enough tape yet (fewer than 2 dates): step 2b adds one row per ETF each trading day.", ""]
    ch = pulse["change"]
    pc = lambda t: fmt_pct(ch.get(t), True)
    L += [f"Latest {pulse['to']}; window {pulse['from']} to {pulse['to']} ({pulse['sessions']} session(s); Massive grouped "
          "daily bars, 0 extra calls). VIX: not on our plan (`I:VIX` NOT_ENTITLED, checked 2026-11-28), so credit and "
          "breadth stand in for the stress reading.", "",
          "| Gauge | Level | Change over window | Reads as |", "|---|---|---|---|"]
    r, c = pulse["credit"]
    L.append(f"| Credit: HYG / IEF | {fmt_num(r, '', 4)} | {fmt_pct(c, True)} | "
             + ("high yield lagging Treasuries (credit stress building)" if c is not None and c < 0 else
                "high yield keeping up with Treasuries" if c is not None else "n/a") + " |")
    r, c = pulse["size"]
    L.append(f"| Size: IWM / SPY | {fmt_num(r, '', 4)} | {fmt_pct(c, True)} | "
             + ("small caps lagging" if c is not None and c < 0 else "small caps leading" if c is not None else "n/a") + " |")
    for t, what in (("USO", "oil"), ("GLD", "gold"), ("UUP", "US dollar"), ("TLT", "long Treasuries"), ("SPY", "S&P 500")):
        L.append(f"| {t} ({what}) | — | {pc(t)} | — |")
    L += ["", "Sectors, weakest and strongest over the window (GICS sector ETFs plus XBI):", "",
          "| Weakest | Change | Strongest | Change |", "|---|---|---|---|"]
    for (cw, tw), (cs, ts) in zip(pulse["weakest"], pulse["strongest"]):
        L.append(f"| {tw} ({SECTOR_NAMES[tw]}) | {fmt_pct(cw, True)} | {ts} ({SECTOR_NAMES[ts]}) | {fmt_pct(cs, True)} |")
    if pulse["missing"]:
        L.append(f"- MISSING on {pulse['to']}: {', '.join(pulse['missing'])}.")
    L += ["", "*A one-session window is a day's move, not a trend: read it as context until the tape has 21 dates.*", ""]
    return L


def read_ledger(path=LEDGER, recorded_by=None):
    """endpoint -> {date: {field: value}}; for a repeated (date, endpoint, field) the later row wins.

    recorded_by (a date or YYYY-MM-DD): point-in-time view, only rows whose recorded_on is on or before it, i.e. what
    the ledger knew on that market date. Added 2026-12-02: the 2026-11-30 snapshot recorded the 2026-11-27 10-year
    yield late, which silently changed every re-run "as of 2026-11-27"; a past as-of now always reads the same rows."""
    path = pathlib.Path(path)
    out = {}
    if not path.exists():
        return out
    cut = recorded_by.isoformat() if hasattr(recorded_by, "isoformat") else recorded_by
    with open(path, newline="") as fh:
        for r in csv.DictReader(fh):
            if cut and (r.get("recorded_on") or "") > cut:
                continue
            v = _f(r.get("value"))
            if v is None:
                continue
            field = CANON.get(r["field"], r["field"])
            out.setdefault(r["endpoint"], {}).setdefault(r["date"], {})[field] = v
    return out


def ledger_problems(path=LEDGER):
    """Header, CRLF and row checks for macro/snapshots.csv (used by check_coverage.py)."""
    path = pathlib.Path(path)
    if not path.exists():
        return []
    raw = path.read_bytes()
    lines = raw.split(b"\n")
    out = []
    if lines[-1] != b"" or any(not ln.endswith(b"\r") for ln in lines[:-1]):
        out.append("not every line ends in CRLF (rule 30)")
    text = raw.decode()
    rows = list(csv.reader(io.StringIO(text)))
    if not rows or rows[0] != LEDGER_FIELDS:
        return out + [f"header must be {','.join(LEDGER_FIELDS)}"]
    for i, r in enumerate(rows[1:], 2):
        if len(r) != len(LEDGER_FIELDS):
            out.append(f"line {i}: {len(r)} columns")
            continue
        rec = dict(zip(LEDGER_FIELDS, r))
        try:
            date.fromisoformat(rec["date"])
            date.fromisoformat(rec["recorded_on"])
        except ValueError:
            out.append(f"line {i}: bad date")
        if rec["endpoint"] not in ENDPOINTS:
            out.append(f"line {i}: unknown endpoint {rec['endpoint']}")
        if _f(rec["value"]) is None:
            out.append(f"line {i}: value '{rec['value']}' is not a number")
        if not rec["source"].strip():
            out.append(f"line {i}: no source")
    return out


def record(endpoint, text, source=None, recorded_on=None, path=LEDGER):
    """Append a Massive /fed/v1/<endpoint> reply to the ledger. Idempotent: a (date, endpoint, field) already
    recorded with the same value is skipped; a different value is appended as a revision (later rows win).
    Blank cells are not recorded. Refuses the whole payload (writes nothing) on a bad date or value.
    Returns (added, skipped, revisions, warnings)."""
    if endpoint not in ENDPOINTS:
        raise ValueError(f"unknown endpoint '{endpoint}'; one of {', '.join(ENDPOINTS)}")
    if recorded_on is None:
        from engine.common import ny_today
        recorded_on = ny_today().isoformat()
    date.fromisoformat(recorded_on)
    source = (source or f"Massive /fed/v1/{endpoint}").replace("\r", " ").replace("\n", " ")
    rows = parse_payload(text)
    if not rows:
        raise ValueError("payload has no rows")
    known = ENDPOINTS[endpoint]
    new, warnings = [], []
    for r in rows:
        d = (r.get("date") or "").strip()
        try:
            date.fromisoformat(d)
        except ValueError:
            raise ValueError(f"row date '{d}' is not YYYY-MM-DD") from None
        for field, val in r.items():
            if field == "date" or field is None:
                continue
            val = (val or "").strip()
            if not val:
                continue
            if _f(val) is None:
                raise ValueError(f"{d} {field}: value '{val}' is not a number")
            canon = CANON.get(field, field)
            if canon not in known:
                warnings.append(f"field '{field}' is not in the verified {endpoint} schema; recorded as is "
                                "(confirm it with search_endpoints)")
            new.append((d, canon, val))
    order = {f: i for i, f in enumerate(known)}
    new.sort(key=lambda x: (x[0], order.get(x[1], len(order)), x[1]))
    have = read_ledger(path).get(endpoint, {})
    path = pathlib.Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\r\n")
    if not path.exists():
        w.writerow(LEDGER_FIELDS)
    added = skipped = revisions = 0
    seen = set()
    for d, field, val in new:
        if (d, field) in seen:
            continue
        seen.add((d, field))
        old = have.get(d, {}).get(field)
        if old is not None and abs(old - float(val)) < 1e-12:
            skipped += 1
            continue
        if old is not None:
            revisions += 1
        w.writerow([d, endpoint, field, val, source, recorded_on])
        added += 1
    if added or not path.exists():
        raw = path.read_bytes() if path.exists() else b""
        if raw and not raw.endswith(b"\r\n"):
            raw = raw.rstrip(b"\r\n") + b"\r\n"
        path.write_bytes(raw + buf.getvalue().encode())
    return added, skipped, revisions, sorted(set(warnings))


class Live:
    """Ledger values on or before the as-of date."""

    def __init__(self, ledger, as_of):
        self.l, self.as_of = ledger, as_of.isoformat()

    def series(self, endpoint, field):
        rows = self.l.get(endpoint, {})
        return sorted((date.fromisoformat(d), v[field]) for d, v in rows.items()
                      if d <= self.as_of and field in v)

    def last(self, endpoint, field):
        s = self.series(endpoint, field)
        return s[-1] if s else None

    def last_label(self, endpoint, field):
        """(label, value): monthly endpoints are labelled YYYY-MM (their rows are dated the 1st)."""
        x = self.last(endpoint, field)
        if x is None:
            return None
        return (mlabel(mkey(x[0])) if endpoint in MONTHLY else x[0].isoformat()), x[1]

    def row(self, endpoint, d):
        return self.l.get(endpoint, {}).get(d.isoformat(), {})

    def latest_date(self):
        ds = [d for ep in self.l.values() for d in ep if d <= self.as_of]
        return max(ds) if ds else None


def latest_10y(as_of=None, ledger_path=LEDGER, data_dir=DATA):
    """(yield in %, date, source) of the latest 10-year Treasury yield: the ledger's last yield_10_year on or
    before as_of, else the last ust10y_monthly average. Used by base_rates.py (no network)."""
    as_of = as_of or default_as_of(read_ledger(ledger_path), data_dir)
    live = Live(read_ledger(ledger_path, recorded_by=as_of), as_of).last("treasury-yields", "yield_10_year")
    if live:
        return live[1], live[0].isoformat(), "Massive /fed/v1/treasury-yields (macro/snapshots.csv)"
    rows = [(r["Date"], _f(r["Rate"])) for r in _read(pathlib.Path(data_dir) / "ust10y_monthly.csv") if _f(r["Rate"])]
    rows = [r for r in rows if r[0] <= as_of.isoformat()] or rows
    return rows[-1][1], rows[-1][0][:7], "data/history/ust10y_monthly.csv (monthly average)"


def default_as_of(ledger, data_dir=DATA):
    """The latest ledger date on or before New York today, else the latest local archive date. Stable for the
    same files, so the same inputs always give the same report."""
    from engine.common import ny_today
    today = ny_today().isoformat()
    ds = [d for ep in ledger.values() for d in ep if d <= today]
    if ds:
        return date.fromisoformat(max(ds))
    best = None
    for f, col in (("spx_monthly.csv", "Date"), ("wti_daily.csv", "Date"), ("vix_daily.csv", "DATE")):
        rows = _read(pathlib.Path(data_dir) / f)
        d = date.fromisoformat(rows[-1][col][:10])
        best = d if best is None or d > best else best
    return best


# ---------------------------------------------------------------------------------------------- state

def _metric(name, value, unit, when, source, pct=None, basis="", note="", signed=False):
    return {"name": name, "value": value, "unit": unit, "date": when, "source": source, "pct": pct,
            "basis": basis, "note": note, "signed": signed}


def _yoy_live(live, field):
    """(month, YoY, month-12 YoY or None) of the latest month whose year-ago month is in the ledger."""
    s = {mkey(d): v for d, v in live.series("inflation", field)}
    for k in sorted(s, reverse=True):
        if k - 12 in s:
            y = s[k] / s[k - 12] - 1
            prev = s[k - 12] / s[k - 24] - 1 if k - 24 in s else None
            return k, y, prev
    return None


def sahm(unemp):
    """Sahm rule from {month index: unemployment %}: 3-month average (2 of 3 months needed) minus the lowest
    3-month average of the previous 12 months. Returns (month, value, current average, low) or None."""
    def ma3(k):
        v = [unemp[j] for j in (k - 2, k - 1, k) if j in unemp]
        return sum(v) / len(v) if len(v) >= 2 else None
    if not unemp:
        return None
    k = max(unemp)
    cur = ma3(k)
    prior = [m for m in (ma3(j) for j in range(k - 12, k)) if m is not None]
    if cur is None or len(prior) < 10:
        return None
    return k, cur - min(prior), cur, min(prior)


def state(hist, ledger, as_of):
    """The 5-axis regime state vector, flags and active regimes."""
    live = Live(ledger, as_of)
    k_now = mkey(as_of)
    axes = {}

    # 1. Rates & curve ---------------------------------------------------------------------------
    ust_sorted = sorted(v for k, v in hist.ust.items() if k <= k_now)
    ch_hist = sorted(hist.ust[k] - hist.ust[k - 12] for k in hist.ust if k - 12 in hist.ust and k <= k_now)
    lv = live.last("treasury-yields", "yield_10_year")
    if lv:
        y10, y10_date, y10_src = lv[1], lv[0], "Massive treasury-yields"
        ago = _on_or_before(live.series("treasury-yields", "yield_10_year"), lv[0] - timedelta(days=365))
        if ago and (lv[0] - timedelta(days=365) - ago[0]).days <= 10:
            ch, ch_basis = (y10 - ago[1]) * 100, f"vs {ago[1]:.2f} on {ago[0]} (same series)"
        else:
            km = mkey(lv[0]) - 12
            ch = (y10 - hist.ust[km]) * 100 if km in hist.ust else None
            ch_basis = f"vs the {mlabel(km)} monthly average (live daily vs archive monthly)" if ch is not None else ""
    else:
        km = max(k for k in hist.ust if k <= k_now)
        y10, y10_date, y10_src = hist.ust[km], mlabel(km), "ust10y_monthly (monthly average)"
        ch = (y10 - hist.ust[km - 12]) * 100 if km - 12 in hist.ust else None
        ch_basis = "monthly averages"
    rates = [
        _metric("10Y Treasury yield", y10, "%", y10_date, y10_src, pct_rank(ust_sorted, y10), "1953-"),
        _metric("10Y 12-month change", ch, "bp", y10_date, ch_basis,
                pct_rank(ch_hist, ch / 100) if ch is not None else None, "1954-")]
    curve = {}
    if lv:
        row = live.row("treasury-yields", lv[0])
        for name, f in (("2s10s spread", "yield_2_year"), ("3M-10Y spread", "yield_3_month")):
            if f in row:
                curve[name] = (y10 - row[f]) * 100
                rates.append(_metric(name, curve[name], "bp", lv[0], "Massive treasury-yields", None, "",
                                     "no curve history in data/history: percentile n/a"))
    if not curve:
        rates.append(_metric("2s10s / 3M-10Y spreads", None, "bp", None, "MISSING: record /fed/v1/treasury-yields"))
    axes["1. Rates & curve"] = rates

    # 2. Inflation & real rates --------------------------------------------------------------------
    yoy_hist = sorted(v for k, v in hist.cpi_yoy.items() if k <= k_now and k >= mkey("1914-01"))
    infl = []
    hl = _yoy_live(live, "cpi")
    kl = max(k for k in hist.cpi_yoy if k <= k_now and k in hist.cpi)
    local_yoy = hist.cpi_yoy[kl]
    local_trend = local_yoy - hist.cpi_yoy[kl - 12] if kl - 12 in hist.cpi_yoy else None
    if hl:
        cpi_yoy, cpi_date, cpi_src = hl[1], mlabel(hl[0]), "Massive inflation (cpi)"
    else:
        cpi_yoy, cpi_date, cpi_src = local_yoy, mlabel(kl), "cpi_us_monthly (CPI-U NSA)"
    infl.append(_metric("CPI YoY (headline)", cpi_yoy * 100, "%", cpi_date, cpi_src,
                        pct_rank(yoy_hist, cpi_yoy), "1914-"))
    core = _yoy_live(live, "cpi_core")
    infl.append(_metric("Core CPI YoY", core[1] * 100 if core else None, "%", mlabel(core[0]) if core else None,
                        "Massive inflation (cpi_core)" if core else "MISSING: record /fed/v1/inflation"))
    if hl and hl[2] is not None:
        trend, t_date, t_src = (hl[1] - hl[2]) * 100, mlabel(hl[0]), "Massive inflation (same series)"
    else:
        trend, t_date, t_src = (local_trend * 100 if local_trend is not None else None), mlabel(kl), \
            "cpi_us_monthly (ledger lacks the month 24 back)"
    tr_hist = sorted(hist.cpi_yoy[k] - hist.cpi_yoy[k - 12] for k in hist.cpi_yoy
                     if k - 12 in hist.cpi_yoy and mkey("1914-01") <= k <= k_now)
    infl.append(_metric("CPI YoY 12-month change", trend, "pp", t_date, t_src,
                        pct_rank(tr_hist, trend / 100) if trend is not None else None, "1915-"))
    for name, f in (("PCE YoY", "pce"), ("Core PCE YoY", "pce_core")):
        p = _yoy_live(live, f)
        infl.append(_metric(name, p[1] * 100 if p else None, "%", mlabel(p[0]) if p else None,
                            "Massive inflation" if p else "MISSING: record /fed/v1/inflation"))
    real = y10 - cpi_yoy * 100
    real_hist = sorted(hist.y10[k] - hist.cpi_yoy[k] * 100 for k in hist.y10
                       if k in hist.cpi_yoy and mkey("1914-01") <= k <= k_now)
    infl.append(_metric("Real 10Y (10Y - CPI YoY)", real, "%", f"{y10_date} / {cpi_date}", "computed",
                        pct_rank(real_hist, real), "1914-"))
    for name, f in (("Inflation expectation 1y (model)", "model_1_year"),
                    ("Breakeven 10y (market)", "market_10_year"),
                    ("5y5y forward", "forward_years_5_to_10")):
        e = live.last_label("inflation-expectations", f)
        infl.append(_metric(name, e[1] if e else None, "%", e[0] if e else None,
                            "Massive inflation-expectations" if e else "MISSING: record /fed/v1/inflation-expectations"))
    axes["2. Inflation & real rates"] = infl

    # 3. Credit & funding ---------------------------------------------------------------------------
    vix_vals = sorted(v for d, v in hist.vix if d <= as_of)
    vl = _on_or_before(hist.vix, as_of)
    credit = [_metric("VIX close", vl[1] if vl else None, "", vl[0] if vl else None, "vix_daily (CBOE)",
                      pct_rank(vix_vals, vl[1]) if vl else None, "1990-")]
    fund = {}
    sofr = live.series("funding-conditions", "secured_overnight_financing_rate")
    if sofr:
        d, s = sofr[-1]
        row = live.row("funding-conditions", d)
        if "interest_on_reserve_balances" in row:
            fund["SOFR - IORB"] = ((s - row["interest_on_reserve_balances"]) * 100, d)
    for label, f in (("Financial CP 90d", "financial_commercial_paper_90d_rate"),
                     ("Nonfinancial CP 90d", "nonfinancial_commercial_paper_90d_rate")):
        cp = live.series("funding-conditions", f)
        if not cp:
            continue
        d, v = cp[-1]
        row = live.row("funding-conditions", d)
        if "effective_fed_funds_rate" in row:
            fund[f"{label} - EFFR"] = ((v - row["effective_fed_funds_rate"]) * 100, d)
        if "secured_overnight_financing_rate" in row:
            fund[f"{label} - SOFR"] = ((v - row["secured_overnight_financing_rate"]) * 100, d)
        bill = _on_or_before(live.series("treasury-yields", "yield_3_month"), d)
        if bill and (d - bill[0]).days <= 3:
            fund[f"{label} - 3M bill"] = ((v - bill[1]) * 100, d)
    for name, (v, d) in fund.items():
        note = "includes expected rate moves over 90 days" if "CP" in name and ("EFFR" in name or "SOFR" in name) else ""
        credit.append(_metric(name, v, "bp", d, "Massive funding-conditions", None, "",
                              ("no funding history in data/history: percentile n/a" + (f"; {note}" if note else ""))))
    if not fund:
        credit.append(_metric("Funding spreads", None, "bp", None, "MISSING: record /fed/v1/funding-conditions"))
    axes["3. Credit & funding"] = credit

    # 4. Labor & growth -------------------------------------------------------------------------------
    labor = []
    un = {mkey(d): v for d, v in live.series("labor-market", "unemployment_rate")}
    sh = sahm(un)
    labor.append(_metric("Sahm rule", sh[1] if sh else None, "pp", mlabel(sh[0]) if sh else None,
                         (f"Massive labor-market: 3-month average {sh[2]:.2f}% vs 12-month low {sh[3]:.2f}%" if sh
                          else "MISSING: record 15 months of /fed/v1/labor-market"), None, "",
                         "no unemployment history in data/history: percentile n/a"))
    ul = live.last_label("labor-market", "unemployment_rate")
    labor.append(_metric("Unemployment rate", ul[1] if ul else None, "%", ul[0] if ul else None,
                         "Massive labor-market" if ul else "MISSING"))
    for name, f in (("Job openings", "job_openings"), ("Avg hourly earnings", "avg_hourly_earnings")):
        s = {mkey(d): v for d, v in live.series("labor-market", f)}
        k = max(s) if s else None
        yo = s[k] / s[k - 12] - 1 if k is not None and k - 12 in s else None
        labor.append(_metric(f"{name} YoY", yo * 100 if yo is not None else None, "%",
                             mlabel(k) if k is not None else None,
                             (f"Massive labor-market (latest {s[k]:g})" if k is not None else "MISSING"),
                             signed=True))
    axes["4. Labor & growth"] = labor

    # 5. Energy, commodity & FX ------------------------------------------------------------------------
    energy = []
    w = _on_or_before(hist.wti, as_of)
    w0 = _on_or_before(hist.wti, w[0] - timedelta(days=365)) if w else None
    oil12 = w[1] / w0[1] - 1 if w and w0 else None
    wme = _month_end([x for x in hist.wti if x[0] <= as_of])
    oil_hist = sorted(wme[k] / wme[k - 12] - 1 for k in wme if k - 12 in wme)
    energy.append(_metric("WTI 12-month change", oil12 * 100 if oil12 is not None else None, "%",
                          w[0] if w else None, f"wti_daily (EIA spot; {w[1]:.2f} vs {w0[1]:.2f} on {w0[0]})" if w0 else "wti_daily",
                          pct_rank(oil_hist, oil12), "1987-"))
    bdict = dict(hist.brent)
    spreads = sorted(bdict[d] - v for d, v in hist.wti if d in bdict and d <= as_of)
    common_d = max((d for d, _ in hist.wti if d in bdict and d <= as_of), default=None)
    bw = bdict[common_d] - dict(hist.wti)[common_d] if common_d else None
    energy.append(_metric("Brent - WTI spread", bw, "$", common_d, "brent_daily / wti_daily (EIA spot)",
                          pct_rank(spreads, bw), "1987-"))
    gk = max(k for k in hist.gold if k <= k_now)
    g12 = hist.gold[gk] / hist.gold[gk - 12] - 1 if gk - 12 in hist.gold else None
    g_hist = sorted(hist.gold[k] / hist.gold[k - 12] - 1 for k in hist.gold
                    if k - 12 in hist.gold and mkey("1971-01") <= k <= gk)
    energy.append(_metric("Gold 12-month change", g12 * 100 if g12 is not None else None, "%", mlabel(gk),
                          "gold_monthly", pct_rank(g_hist, g12), "1971-"))
    usd, usd_d = usd_move(hist, as_of)
    usd_hist = sorted(v for v in usd_history(hist, as_of) if v is not None)
    energy.append(_metric("USD vs 6 majors, 12 months", usd * 100 if usd is not None else None, "%", usd_d,
                          "fx_daily (H.10); equal-weight log change, our construction, not the Fed's index",
                          pct_rank(usd_hist, usd), "1972-"))
    axes["5. Energy, commodity & FX"] = energy

    # Stale inputs -------------------------------------------------------------------------------------
    for ms in axes.values():
        for m in ms:
            d = m["date"]
            try:
                dd = date.fromisoformat(str(d)[:10]) if len(str(d)) >= 10 else date.fromisoformat(str(d)[:7] + "-01")
            except (TypeError, ValueError):
                continue
            # a monthly value covers its whole month: age from the month's last day
            if len(str(d)) == 7:
                dd = (dd.replace(day=28) + timedelta(days=4)).replace(day=1) - timedelta(days=1)
            age = (as_of - dd).days
            if age > STALE_DAYS:
                m["stale"] = age
                m["note"] = (m["note"] + "; " if m["note"] else "") + f"STALE: {age} days before {as_of}"

    flags = regime_flags(axes, rates, infl, credit, labor, fund, oil12, sh, vl, cpi_yoy, core, trend)
    return {"as_of": as_of, "axes": axes, "flags": flags, "regimes": active_regimes(flags),
            "features": {"y10": y10, "dy10": (ch / 100) if ch is not None else None, "infl": cpi_yoy * 100,
                         "oil12": oil12, "vix": vl[1] if vl else None}}


def usd_move(hist, as_of):
    """Equal-weight log change of foreign-per-USD for the majors present at both ends (rising = stronger USD)."""
    if not hist.fx:
        return None, None
    ds = [x[0] for x in hist.fx]
    i = bisect.bisect_right(ds, as_of)
    if not i:
        return None, None
    d1, v1 = hist.fx[i - 1]
    j = bisect.bisect_right(ds, d1 - timedelta(days=365))
    if not j:
        return None, d1
    _, v0 = hist.fx[j - 1]
    cols = [c for c in hist.fx_cols if c in v0 and c in v1]
    if not cols:
        return None, d1
    return math.exp(sum(math.log(v1[c] / v0[c]) for c in cols) / len(cols)) - 1, d1


def usd_history(hist, as_of):
    me = {}
    for d, v in hist.fx:
        if d <= as_of:
            me[mkey(d)] = v
    out = []
    for k, v1 in me.items():
        v0 = me.get(k - 12)
        if v0:
            cols = [c for c in hist.fx_cols if c in v0 and c in v1]
            if cols:
                out.append(math.exp(sum(math.log(v1[c] / v0[c]) for c in cols) / len(cols)) - 1)
    return out


def regime_flags(axes, rates, infl, credit, labor, fund, oil12, sh, vl, cpi_yoy, core, trend):
    y_pct, ch = rates[0]["pct"], rates[1]["value"]
    core_v = core[1] * 100 if core else None
    f = {
        "rates_high": bool((y_pct is not None and y_pct >= RATES_HIGH_PCT) or (ch is not None and ch >= RATES_RISING_BP)),
        "inflation_sticky": bool(cpi_yoy * 100 >= STICKY_INFLATION or (core_v is not None and core_v >= STICKY_INFLATION)),
        "term_premium_steep": bool(ch is not None and ch >= RATES_RISING_BP),
        "vix_stress": bool(vl and vl[1] >= VIX_STRESS),
        "sahm_trigger": bool(sh and sh[1] >= SAHM_TRIGGER),
        "funding_stress": bool(any(v >= SOFR_IORB_STRESS_BP for k, (v, _) in fund.items() if k == "SOFR - IORB")
                               or any(v >= CP_BILL_STRESS_BP for k, (v, _) in fund.items() if k.endswith("3M bill"))),
        "oil_shock": bool(oil12 is not None and oil12 >= OIL_SHOCK),
        "disinflation": bool(cpi_yoy * 100 <= DISINFLATION_MAX and (trend is None or trend <= 0)),
        "low_vol": bool(vl and vl[1] <= LOW_VOL_VIX),
    }
    return f


PLAYBOOK = {
    "STRESS": {
        "title": "Funding / credit stress, Sahm recession trigger or VIX >= 25",
        "when": "vix_stress or sahm_trigger or funding_stress",
        "facets": ["H (full-market air-pockets x Form 4 cluster buys)",
                   "D (trough cyclicals with fortress balance sheets)",
                   "E / G (forced institutional liquidation: REITs, spin-offs, sum-of-parts)"],
        "discipline": ["hunt full-market distress daily (dislocation_sql.py air-pockets and washouts)",
                       "a cheap price is not a buy window: Gate 4 stays strict, so Bad cases must already "
                       "include the stress; rebuild them before rating",
                       "check every holding's refinancing and liquidity before its next event"],
    },
    "HIGH_RATES_STICKY_INFLATION": {
        "title": "High rates / sticky inflation / steep term premium",
        "when": "rates_high and inflation_sticky",
        "facets": ["B (pricing-power toll roads)", "C (float and rate beneficiaries)",
                   "D (hard-asset energy / materials at mid-cycle, never peak margins)",
                   "G (net-cash and sum-of-parts)"],
        "discipline": ["raise scrutiny on refinancing walls and lease liabilities (base_rates.py ERP check)",
                       "test year-3 exit multiples against the live 10Y: an FCF yield below r_f - 1% needs "
                       ">15% growth to justify it",
                       "prefer per-share FCF that grows with prices over duration-heavy terminal values"],
    },
    "DISINFLATION_LOW_VOL": {
        "title": "Disinflationary expansion / low volatility",
        "when": "disinflation and low_vol and not (vix_stress or sahm_trigger or funding_stress)",
        "facets": ["A (hidden-segment compounders)", "F (uncorrelated clinical biotech catalysts, 2% cap)",
                   "G (idiosyncratic spin-offs and small-cap gems, 2% cap)"],
        "discipline": ["low volatility makes Gate 4 easy to under-build: use the 5-year worst fall, not "
                       "the recent calm", "Bessembinder skew check on every growth Strong case (base_rates.py)"],
    },
}
MIXED = {"title": "Mixed / transition: no tilt", "facets": ["run the full A-H rotation in order"],
         "discipline": ["no regime tilt; the engine gates decide as always"]}


def active_regimes(flags):
    out = []
    if flags["vix_stress"] or flags["sahm_trigger"] or flags["funding_stress"]:
        out.append("STRESS")
    if flags["rates_high"] and flags["inflation_sticky"]:
        out.append("HIGH_RATES_STICKY_INFLATION")
    if flags["disinflation"] and flags["low_vol"] and "STRESS" not in out:
        out.append("DISINFLATION_LOW_VOL")
    return out


# -------------------------------------------------------------------------------------------- analogs

def infl_band(x):
    """CPI YoY in % -> band index (INFLATION_BANDS)."""
    return bisect.bisect_right(INFLATION_BANDS, x)


BAND_NAMES = ("deflation (<0%)", "low (0-2%)", "moderate (2-3%)", "elevated (3-5%)", "high (5-8%)", "very high (8%+)")


def direction(dy):
    if dy is None:
        return None
    return "rising" if dy >= DIRECTION_BAND else "falling" if dy <= -DIRECTION_BAND else "flat"


def cape_quintiles(hist):
    vals = [v for k, v in hist.cape.items()]
    return [quantile(vals, q) for q in (0.2, 0.4, 0.6, 0.8)]


def cape_q(cuts, x):
    return None if x is None else bisect.bisect_right(cuts, x)


def month_features(hist, k):
    y = hist.y10.get(k)
    y0 = hist.y10.get(k - 12)
    oil = hist.oil12.get(k)
    vix = hist.vix_m.get(k)
    shock = None
    if oil is not None or vix is not None:
        shock = bool((oil is not None and oil >= OIL_SHOCK) or (vix is not None and vix >= VIX_STRESS))
    return {"y10": y, "dy10": (y - y0) if y is not None and y0 is not None else None,
            "infl": hist.cpi_yoy[k - 1] * 100 if (k - 1) in hist.cpi_yoy else None,
            "cape": hist.cape.get(k), "shock": shock}


def outcome(hist, t):
    """Forward outcome of a month-t signal, entering at month t+1's average."""
    e = t + 1
    if e + HORIZON_MONTHS not in hist.spx or e not in hist.spx or e + 12 not in hist.spx:
        return None
    p0 = hist.spx[e]
    path = [hist.spx.get(j) for j in range(e, e + HORIZON_MONTHS + 1)]
    if any(p is None for p in path):
        return None
    peak, mdd = path[0], 0.0
    for p in path:
        peak = max(peak, p)
        mdd = min(mdd, p / peak - 1)
    c3 = (path[-1] / p0) ** (12 / HORIZON_MONTHS) - 1
    ratio = hist.real_cpi_ratio(e, e + HORIZON_MONTHS)
    real = ((path[-1] / p0) / ratio) ** (12 / HORIZON_MONTHS) - 1 if ratio else None
    dy = hist.div.get(t)
    return {"entry": mlabel(e), "r1": hist.spx[e + 12] / p0 - 1, "c3": c3, "real_c3": real, "mdd": mdd,
            "div_yield": dy / hist.spx[t] if dy and t in hist.spx else None}


CRITERIA = ("rates direction", "inflation band", "CAPE quintile", "10Y level within 1.5pp", "oil/vol shock")


def current_features(hist, st):
    f = st["features"]
    kspx = max(k for k in hist.spx if k <= mkey(st["as_of"]))
    frozen, grown, basis = hist.cape_proxy(kspx)
    cuts = cape_quintiles(hist)
    qf, qg = cape_q(cuts, frozen), cape_q(cuts, grown)
    shock = None
    if f["oil12"] is not None or f["vix"] is not None:
        shock = bool((f["oil12"] is not None and f["oil12"] >= OIL_SHOCK) or (f["vix"] is not None and f["vix"] >= VIX_STRESS))
    return {"y10": f["y10"], "dy10": f["dy10"], "infl": f["infl"], "cape_lo": grown, "cape_hi": frozen,
            "cape_q": {qf, qg}, "cape_basis": basis, "cape_month": mlabel(kspx), "shock": shock, "cuts": cuts}


def matches(cur, feat, crit, cuts):
    if crit == "rates direction":
        return feat["dy10"] is not None and direction(feat["dy10"]) == direction(cur["dy10"])
    if crit == "inflation band":
        return feat["infl"] is not None and infl_band(feat["infl"]) == infl_band(cur["infl"])
    if crit == "CAPE quintile":
        return feat["cape"] is not None and cape_q(cuts, feat["cape"]) in cur["cape_q"]
    if crit == "10Y level within 1.5pp":
        return feat["y10"] is not None and abs(feat["y10"] - cur["y10"]) <= LEVEL_BAND
    if crit == "oil/vol shock":
        return feat["shock"] is not None and cur["shock"] is not None and feat["shock"] == cur["shock"]
    raise ValueError(crit)


def cluster(months, gap=GAP_MONTHS):
    """Sorted month indexes -> list of episodes (lists); a new one starts after a gap of >= `gap` months."""
    eps = []
    for k in sorted(months):
        if eps and k - eps[-1][-1] < gap:
            eps[-1].append(k)
        else:
            eps.append([k])
    return eps


def summarize_outcomes(outs):
    c3 = [o["c3"] for o in outs]
    real = [o["real_c3"] for o in outs if o["real_c3"] is not None]
    return {"n": len(outs), "median_r1": quantile([o["r1"] for o in outs], 0.5),
            "median_c3": quantile(c3, 0.5), "p10_c3": quantile(c3, 0.1),
            "median_mdd": quantile([o["mdd"] for o in outs], 0.5),
            "positive": sum(1 for x in c3 if x > 0) / len(c3) if c3 else None,
            "median_real_c3": quantile(real, 0.5)}


def analogs(hist, st, min_episodes=MIN_EPISODES, gap=GAP_MONTHS):
    cur = current_features(hist, st)
    cuts = cur["cuts"]
    first, last_spx = mkey("1872-01"), max(hist.spx)
    months = [k for k in range(first, last_spx - HORIZON_MONTHS) if outcome(hist, k)]
    feats = {k: month_features(hist, k) for k in months}
    active = list(CRITERIA)
    if cur["shock"] is None:
        active.remove("oil/vol shock")
    dropped = [c for c in CRITERIA if c not in active]
    ladder = []
    while True:
        matched = [k for k in months if all(matches(cur, feats[k], c, cuts) for c in active)]
        eps = cluster(matched, gap)
        ladder.append({"criteria": list(active), "months": len(matched), "episodes": len(eps),
                       "summary": summarize_outcomes([outcome(hist, ep[0]) for ep in eps]) if eps else None,
                       "eras": [mlabel(ep[0]) for ep in eps]})
        if len(eps) >= min_episodes or len(active) <= 2:
            break
        dropped.append(active.pop())
    ep_rows = []
    for ep in eps:
        o = outcome(hist, ep[0])
        ep_rows.append({"first": ep[0], "last": ep[-1], "months": len(ep), **o,
                        "c3_range": (min(outcome(hist, k)["c3"] for k in ep), max(outcome(hist, k)["c3"] for k in ep))})
    # Closeness: standardized distance on 10Y, its change, inflation and log CAPE (months with all four).
    full = [feats[k] for k in months if all(feats[k][x] is not None for x in ("y10", "dy10", "infl", "cape"))]

    def sd(x):
        vals = [f[x] for f in full] if x != "cape" else [math.log(f["cape"]) for f in full]
        m = sum(vals) / len(vals)
        return math.sqrt(sum((v - m) ** 2 for v in vals) / len(vals)) or 1.0
    sds = {x: sd(x) for x in ("y10", "dy10", "infl", "cape")}
    cape_now = math.log(math.sqrt(cur["cape_lo"] * cur["cape_hi"])) if cur["cape_lo"] and cur["cape_hi"] else None

    def dist(k):
        f = feats[k]
        if any(f[x] is None for x in ("y10", "dy10", "infl", "cape")) or cur["dy10"] is None or cape_now is None:
            return None
        return math.sqrt(((f["y10"] - cur["y10"]) / sds["y10"]) ** 2 + ((f["dy10"] - cur["dy10"]) / sds["dy10"]) ** 2
                         + ((f["infl"] - cur["infl"]) / sds["infl"]) ** 2
                         + ((math.log(f["cape"]) - cape_now) / sds["cape"]) ** 2)
    for r, ep in zip(ep_rows, eps):
        ds = [(dist(k), k) for k in ep if dist(k) is not None]
        r["distance"], r["closest"] = (min(ds) if ds else (None, None))
    uncond = summarize_outcomes([outcome(hist, k) for k in months])
    return {"current": cur, "active": active, "dropped": dropped, "episodes": ep_rows, "ladder": ladder,
            "summary": summarize_outcomes(ep_rows) if ep_rows else None, "unconditional": uncond,
            "months_matched": len(matched), "months_eligible": len(months),
            "window": (mlabel(months[0]), mlabel(months[-1])) if months else None}


# --------------------------------------------------------------------------------------------- output

def _cell(m):
    v = m["value"]
    if v is None:
        return "n/a"
    if m["unit"] == "bp":
        return f"{v:+.0f} bp"
    if m["unit"] == "pp":
        return f"{v:+.2f} pp"
    if m["unit"] == "$":
        return f"${v:+.2f}"
    if m["unit"] == "%" and ("change" in m["name"].lower() or m["name"].startswith("USD") or m.get("signed")):
        return f"{v:+.1f}%"
    if m["unit"] == "%":
        return f"{v:.2f}%"
    return f"{v:.2f}"


def render_state(st):
    L = [f"# Macro regime as of {st['as_of']}", "",
         "*Read-only (tools/macro_regime.py): local archive `data/history/` plus Massive /fed/v1 replies in "
         "`macro/snapshots.csv`. Percentile = share of history at or below today's value. Research only, "
         "not advice; this never changes an engine gate.*", ""]
    for axis, ms in st["axes"].items():
        L += [f"## {axis}", "", "| Measure | Value | Date | Percentile (history) | Source / note |", "|---|---|---|---|---|"]
        for m in ms:
            pc = f"{m['pct']:.0%} ({m['basis']})" if m["pct"] is not None else "n/a"
            note = "; ".join(x for x in (m["source"], m["note"]) if x)
            L.append(f"| {m['name']} | {_cell(m)} | {m['date'] or 'n/a'} | {pc} | {note} |")
        L.append("")
    on = [k for k, v in st["flags"].items() if v]
    stale = [f"{m['name']} ({m['stale']} days)" for ms in st["axes"].values() for m in ms if m.get("stale")]
    L += ["## Regime flags", "", "On: " + (", ".join(on) if on else "none") + ".",
          "Off: " + (", ".join(k for k, v in st["flags"].items() if not v) or "none") + ".",
          "Inputs older than " + f"{STALE_DAYS} days (flags built on them carry that age; refresh the archive or "
          "record a newer reply): " + (", ".join(stale) if stale else "none") + ".", ""]
    return L


def render_analogs(a):
    cur = a["current"]
    L = ["## 155-year forward analogs (S&P 500, Shiller monthly averages)", ""]
    qs = sorted(cur["cape_q"])
    L += [f"Today: 10Y {cur['y10']:.2f}% ({direction(cur['dy10'])}, "
          f"{cur['dy10'] * 100:+.0f}bp in 12 months), CPI YoY {cur['infl']:.2f}% "
          f"({BAND_NAMES[infl_band(cur['infl'])]}), CAPE {cur['cape_lo']:.1f}-{cur['cape_hi']:.1f} in {cur['cape_month']} "
          f"(quintile {'/'.join(str(q + 1) for q in qs)} of 5; {cur['cape_basis']}), "
          f"oil/vol shock {'yes' if cur['shock'] else 'no' if cur['shock'] is not None else 'n/a'}.", "",
          f"Criteria used: {', '.join(a['active'])}." + (f" Dropped (too few episodes, or no data today): "
                                                           f"{', '.join(a['dropped'])}." if a["dropped"] else ""),
          f"Months searched: {a['window'][0]} to {a['window'][1]} ({a['months_eligible']} signal months with a "
          f"complete 36-month outcome); {a['months_matched']} matched, clustered into {len(a['episodes'])} "
          f"episode(s) (a new episode after a {GAP_MONTHS}-month gap; each counts once, at its first month).", ""]
    s, u = a["summary"], a["unconditional"]
    L += ["| Forward outcome (entry next month) | Analog episodes | Every month (baseline, overlapping) |", "|---|---|---|"]
    if s:
        L += [f"| Distinct episodes | {s['n']} | {u['n']} months |",
              f"| Median 1-year return | {fmt_pct(s['median_r1'], True)} | {fmt_pct(u['median_r1'], True)} |",
              f"| Median 3-year CAGR (price) | {fmt_pct(s['median_c3'], True)} | {fmt_pct(u['median_c3'], True)} |",
              f"| 10th-percentile 3-year CAGR | {fmt_pct(s['p10_c3'], True)} | {fmt_pct(u['p10_c3'], True)} |",
              f"| Median worst fall inside 3 years | {fmt_pct(s['median_mdd'], True)} | {fmt_pct(u['median_mdd'], True)} |",
              f"| Share of episodes with a positive 3 years | {fmt_pct(s['positive'], nd=0)} | {fmt_pct(u['positive'], nd=0)} |",
              f"| Median real 3-year CAGR | {fmt_pct(s['median_real_c3'], True)} | {fmt_pct(u['median_real_c3'], True)} |"]
    else:
        L.append("| Distinct episodes | 0 | — |")
    if len(a["ladder"]) > 1:
        L += ["", "Relaxation ladder (strictest first; the last row is the one used above):", "",
              "| Criteria | Months | Episodes | Median 3-yr CAGR | 10th pct | Positive | Episode starts |",
              "|---|---|---|---|---|---|---|"]
        for r in a["ladder"]:
            s2 = r["summary"]
            L.append(f"| {' + '.join(r['criteria'])} | {r['months']} | {r['episodes']} | "
                     f"{fmt_pct(s2['median_c3'], True) if s2 else 'n/a'} | {fmt_pct(s2['p10_c3'], True) if s2 else 'n/a'} | "
                     f"{fmt_pct(s2['positive'], nd=0) if s2 else 'n/a'} | {', '.join(r['eras']) or 'none'} |")
    L += ["", "*Price return only (dividends were 1-6%/yr historically and are not in Shiller's recent rows); worst "
          "fall on monthly averages understates intramonth falls. A small episode count is a wide error bar: "
          "read the table as a range, not a forecast.*", ""]
    close = sorted((r for r in a["episodes"] if r.get("distance") is not None), key=lambda r: r["distance"])[:5]
    if close:
        L += ["Closest historical eras (standardized distance on 10Y, its change, CPI YoY and log CAPE):", "",
              "| Era | Closest month | Distance | 1-yr | 3-yr CAGR | Worst fall |", "|---|---|---|---|---|---|"]
        for r in close:
            era = f"{r['first'] // 12}–{r['last'] // 12}" if r["first"] // 12 != r["last"] // 12 else f"{r['first'] // 12}"
            L.append(f"| {era} | {mlabel(r['closest'])} | {r['distance']:.2f} | {fmt_pct(r['r1'], True)} | "
                     f"{fmt_pct(r['c3'], True)} | {fmt_pct(r['mdd'], True)} |")
        L.append("")
    if a["episodes"]:
        L += ["All episodes (outcome from the first month; range = every month in the episode):", "",
              "| Episode | Months | Entry | 1-yr | 3-yr CAGR | 3-yr range | Worst fall | Div. yield at start |",
              "|---|---|---|---|---|---|---|---|"]
        for r in a["episodes"]:
            L.append(f"| {mlabel(r['first'])} to {mlabel(r['last'])} | {r['months']} | {r['entry']} | "
                     f"{fmt_pct(r['r1'], True)} | {fmt_pct(r['c3'], True)} | {fmt_pct(r['c3_range'][0], True)} to "
                     f"{fmt_pct(r['c3_range'][1], True)} | {fmt_pct(r['mdd'], True)} | {fmt_pct(r['div_yield'])} |")
        L.append("")
    return L


def render_playbook(st):
    L = ["## Regime-to-facet playbook (read-only guidance; never overrides the engine gates)", ""]
    regs = st["regimes"]
    if not regs:
        L += [f"- **{MIXED['title']}**: " + "; ".join(MIXED["facets"] + MIXED["discipline"]) + ".", ""]
        return L
    for r in regs:
        p = PLAYBOOK[r]
        L += [f"**Active: {p['title']}** (`{p['when']}`)", "",
              "- Prioritize facets: " + "; ".join(p["facets"]) + ".",
              "- Discipline: " + "; ".join(p["discipline"]) + ".", ""]
    L += ["*A tilt decides which facets get the discovery slot first. It never opens a buy window, loosens a Bad "
          "case or changes a size limit.*", ""]
    return L


def build(args, which):
    hist = History(args.data_dir)
    ledger = read_ledger(args.ledger)
    as_of = args.as_of or default_as_of(ledger, args.data_dir)
    ledger = read_ledger(args.ledger, recorded_by=as_of)      # point-in-time (2026-12-02)
    st = state(hist, ledger, as_of)
    L = []
    if which in ("regime",):
        L += render_state(st)
        L += render_tape(tape_pulse(read_tape(getattr(args, "tape", TAPE)), as_of))
    if which in ("regime", "analogs"):
        if which == "analogs":
            L += [f"# Forward analogs as of {as_of}", ""]
        L += render_analogs(analogs(hist, st, args.min_episodes, args.gap_months))
    if which in ("regime", "playbook"):
        if which == "playbook":
            L += [f"# Regime playbook as of {as_of}", "",
                  "Active regimes: " + (", ".join(st["regimes"]) or "none") + ".", ""]
        L += render_playbook(st)
    return "\n".join(L) + "\n"


def main(argv):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("command", nargs="?", default="regime", choices=("regime", "analogs", "playbook", "record", "tape"))
    ap.add_argument("rest", nargs="*")
    ap.add_argument("--as-of", type=date.fromisoformat)
    ap.add_argument("--data-dir", default=str(DATA))
    ap.add_argument("--ledger", default=str(LEDGER))
    ap.add_argument("--tape", default=str(TAPE))
    ap.add_argument("--min-episodes", type=int, default=MIN_EPISODES)
    ap.add_argument("--gap-months", type=int, default=GAP_MONTHS)
    ap.add_argument("--source")
    ap.add_argument("--recorded-on")
    a = ap.parse_args(argv[1:])
    if a.command == "record":
        if len(a.rest) != 2:
            print("usage: macro_regime.py record <endpoint> <payload-file> [--source TEXT] [--recorded-on DATE]")
            return 2
        try:
            added, skipped, rev, warns = record(a.rest[0], pathlib.Path(a.rest[1]).read_text(), a.source,
                                                a.recorded_on, a.ledger)
        except (ValueError, json.JSONDecodeError) as e:
            print("REFUSED:", e)
            return 1
        for w in warns:
            print("WARNING:", w)
        print(f"{a.rest[0]}: {added} row(s) added ({rev} revision(s)), {skipped} already recorded")
        return 0
    if a.command == "tape":
        if len(a.rest) != 1:
            print("usage: macro_regime.py tape <rows.csv>   (columns date,ticker,close,day_value_mn,source)")
            return 2
        try:
            added, skipped = append_tape(pathlib.Path(a.rest[0]).read_text(), a.tape)
        except ValueError as e:
            print("REFUSED:", e)
            return 1
        print(f"market_tape: {added} row(s) added, {skipped} already recorded")
        return 0
    print(build(a, a.command), end="")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
