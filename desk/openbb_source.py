"""OpenBB Platform adapter: SEC fundamentals, CBOE prices and option chains, FRED series.

Uses the official `openbb` package from PyPI (OpenBB-finance/OpenBB, Apache 2.0), installed
separately so the core desk and CI stay light:

    python3 -m venv .venv && .venv/bin/pip install -r requirements-openbb.txt

OpenBB 5 groups commands by provider (obb.sec, obb.cboe, obb.fred, ...). Only free
providers are used. FRED needs a free API key, read from the FRED_API_KEY environment
variable and never written to the repo.

Every fetch either returns data with provenance or raises DataMissing, whose message
starts "DATA MISSING:" so it can be pasted into desk outputs unchanged. The usual cause
in a cloud session is the network policy; `check()` names the host to allow.

    python3 -m desk.openbb_source check            # which providers are reachable
    python3 -m desk.openbb_source fcf NVDA AMD     # TTM free cash flow from SEC filings
    python3 -m desk.openbb_source prices SPY       # daily OHLCV from CBOE
"""
import json
import os
import sys
from datetime import date, datetime, timezone
from functools import lru_cache
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
SNAPSHOTS = ROOT / "data" / "snapshots"

# provider: (hosts it calls, what the desk uses it for)
PROVIDERS = {
    "sec": (["www.sec.gov", "data.sec.gov"], "cash flow, income and balance sheet from 10-K/10-Q XBRL"),
    "cboe": (["cdn.cboe.com", "www.cboe.com"], "daily equity and index prices, quotes, option chains"),
    "fred": (["api.stlouisfed.org"], "macro and rates series (needs FRED_API_KEY)"),
}


class DataMissing(RuntimeError):
    """A source could not deliver; the message is ready for a desk output."""


@lru_cache(maxsize=1)
def _obb():
    try:
        from openbb import obb
    except ImportError as exc:
        raise DataMissing("DATA MISSING: openbb not installed; pip install -r requirements-openbb.txt") from exc
    key = os.environ.get("FRED_API_KEY")
    if key:
        obb.user.credentials.fred_api_key = key
    return obb


def available():
    try:
        _obb()
        return True
    except DataMissing:
        return False


def _call(provider, what, fn):
    try:
        return fn(_obb()).to_df()
    except DataMissing:
        raise
    except Exception as exc:
        text = str(exc)
        if "fred_api_key" in text:
            hint = "set FRED_API_KEY (free key from fred.stlouisfed.org)"
        elif any(s in text for s in ("403", "Forbidden", "DNS", "Cannot connect", "Max retries")):
            hint = "network policy; allow " + ", ".join(PROVIDERS[provider][0])
        else:
            hint = text.splitlines()[0][:200] if text else type(exc).__name__
        raise DataMissing(f"DATA MISSING: {what} via OpenBB/{provider}; {hint}") from exc


# ---------- fundamentals (SEC) ----------

def _first(row, *cols):
    for c in cols:
        v = row.get(c)
        if v is not None and not pd.isna(v):
            return float(v)
    return None


def fcf_from_cash_flow(df):
    """FCF, stock comp and true FCF (FCF minus stock comp) from the latest cash-flow row.

    Pure function on an OpenBB SEC cash-flow frame, so it is testable offline. Capex sign
    conventions differ between filers, so FCF = OCF - |capex|. Values in USD.
    """
    if df is None or len(df) == 0:
        raise DataMissing("DATA MISSING: empty cash-flow statement")
    df = df.reset_index() if "period_ending" not in df.columns else df
    row = df.sort_values("period_ending").iloc[-1].to_dict()
    ocf = _first(row, "net_cash_from_operating_activities", "net_cash_from_continuing_operating_activities")
    if ocf is None:
        raise DataMissing("DATA MISSING: operating cash flow not in the filing data")
    capex = _first(row, "purchase_of_plant_property_and_equipment") or 0.0
    sbc = _first(row, "stock_based_compensation")
    fcf = ocf - abs(capex)
    return {"period_ending": str(row["period_ending"])[:10], "fiscal_period": row.get("fiscal_period"),
            "fiscal_year": row.get("fiscal_year"), "ocf": ocf, "capex": -abs(capex), "fcf": fcf,
            "sbc": sbc, "true_fcf": fcf - sbc if sbc is not None else None}


def cash_flow(symbol, period="ttm", limit=4):
    return _call("sec", f"{symbol} cash flow ({period})",
                 lambda obb: obb.sec.cash_flow(symbol, period=period, limit=limit))


def fcf(symbol):
    """TTM free cash flow for `symbol` from SEC filings, with provenance."""
    out = fcf_from_cash_flow(cash_flow(symbol, "ttm", 1))
    out.update(symbol=symbol, source=f"SEC XBRL via OpenBB, TTM to {out['period_ending']}")
    return out


# ---------- prices and options (CBOE) ----------

def prices(symbol, start=None, index=False):
    """Daily OHLCV from CBOE. `index=True` for indices such as VIX or SPX."""
    start = start or (pd.Timestamp.today() - pd.DateOffset(years=2)).date().isoformat()
    route = (lambda obb: obb.cboe.index.historical(symbol, start_date=start)) if index else \
            (lambda obb: obb.cboe.equity.historical(symbol, start_date=start))
    df = _call("cboe", f"{symbol} daily prices", route)
    df.index = pd.to_datetime(df.index if "date" not in df.columns else df.pop("date"))
    return df.sort_index()


def option_chain(symbol):
    """End-of-day option chain from CBOE (bid, ask, open interest, IV, greeks)."""
    return _call("cboe", f"{symbol} option chain", lambda obb: obb.cboe.options.chains(symbol))


# ---------- macro (FRED) ----------

def fred_series(series_id, start=None):
    df = _call("fred", f"FRED {series_id}", lambda obb: obb.fred.economy.fred_series(series_id, start_date=start))
    s = df[series_id] if series_id in df.columns else df.iloc[:, 0]
    s.index = pd.to_datetime(s.index)
    return s.astype(float).dropna()


# ---------- provenance ----------

def snapshot(df, name, source, day=None):
    """Save a frame to data/snapshots/<day>/openbb/<name>.csv with a provenance sidecar."""
    out = SNAPSHOTS / (day or date.today().isoformat()) / "openbb"
    out.mkdir(parents=True, exist_ok=True)
    df.to_csv(out / f"{name}.csv")
    meta = {"source": source, "via": "OpenBB Platform", "rows": int(len(df)),
            "retrieved_at_utc": datetime.now(timezone.utc).isoformat(timespec="seconds")}
    (out / f"{name}.json").write_text(json.dumps(meta, indent=2) + "\n")
    return out / f"{name}.csv"


def check():
    """Probe one cheap call per provider; returns {provider: "ok" | DATA MISSING message}."""
    probes = {"sec": lambda: fcf("AAPL"), "cboe": lambda: prices("SPY", start="2026-01-02"),
              "fred": lambda: fred_series("DGS10", start="2026-01-01")}
    status = {}
    for p, f in probes.items():
        try:
            f()
            status[p] = "ok"
        except DataMissing as exc:
            status[p] = str(exc)
    return status


def _main(argv):
    cmd, args = (argv[0], argv[1:]) if argv else ("check", [])
    if cmd == "check":
        for p, s in check().items():
            print(f"{p:5} {s}")
    elif cmd == "fcf":
        for t in args:
            try:
                r = fcf(t)
                tf = f"{r['true_fcf'] / 1e9:8.2f}" if r["true_fcf"] is not None else "     n/a"
                print(f"{t:6} FCF ${r['fcf'] / 1e9:8.2f}B  true FCF ${tf}B  ({r['source']})")
            except DataMissing as exc:
                print(f"{t:6} {exc}")
    elif cmd == "prices":
        for t in args:
            try:
                df = prices(t, index=t.upper() in ("VIX", "SPX", "NDX", "RUT"))
                print(snapshot(df, f"{t.lower()}_daily", "CBOE"))
            except DataMissing as exc:
                print(f"{t:6} {exc}")
    else:
        print(__doc__)


if __name__ == "__main__":
    _main(sys.argv[1:])
