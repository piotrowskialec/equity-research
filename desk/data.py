"""Historical data for backtests: download, provenance manifest and loaders.

Sources are public datasets published as plain CSV (the datahub.io "core" datasets,
mirrored on raw.githubusercontent.com). Each one republishes an official series:
Shiller/Yale (S&P 500 monthly), CBOE (VIX), EIA (WTI, Brent, Henry Hub), the Federal
Reserve H.10 release via FRED (FX), FRED (US 10-year), BLS (CPI) and the gold dataset.

Run `python3 -m desk.data` to refresh data/history/ and data/history/manifest.json.
Quirks that matter for backtests are recorded in NOTES and copied into the manifest.
"""
import hashlib
import io
import json
import sys
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
HISTORY = ROOT / "data" / "history"
BASE = "https://raw.githubusercontent.com/datasets"

# name: (path under BASE, upstream source, value column(s), frequency)
DATASETS = {
    "spx_monthly": ("s-and-p-500/main/data/data.csv", "Robert Shiller, Yale (via datahub.io core)", "SP500", "monthly"),
    "vix_daily": ("finance-vix/main/data/vix-daily.csv", "CBOE (via datahub.io core)", "CLOSE", "daily"),
    "wti_daily": ("oil-prices/main/data/wti-daily.csv", "EIA spot price, Cushing OK (via datahub.io core)", "Price", "daily"),
    "brent_daily": ("oil-prices/main/data/brent-daily.csv", "EIA spot price, Europe Brent (via datahub.io core)", "Price", "daily"),
    "natgas_daily": ("natural-gas/main/data/daily.csv", "EIA Henry Hub spot (via datahub.io core)", "Price", "daily"),
    "gold_monthly": ("gold-prices/main/data/monthly.csv", "Gold price, USD/oz (via datahub.io core)", "Price", "monthly"),
    "ust10y_monthly": ("bond-yields-us-10y/main/data/monthly.csv", "US 10-year Treasury yield, monthly (via datahub.io core)", "Rate", "monthly"),
    "cpi_us_monthly": ("cpi-us/main/data/cpiai.csv", "BLS CPI-U all items (via datahub.io core)", "Index", "monthly"),
    "fx_daily": ("exchange-rates/main/data/daily.csv", "Federal Reserve H.10 via FRED (via datahub.io core)", None, "daily"),
}

# FX: keep the liquid majors plus the Asian currencies the desk watches.
FX_KEEP = ["Euro", "Japan", "United Kingdom", "Switzerland", "Canada", "Australia",
           "China", "South Korea", "Taiwan", "India", "Mexico", "Brazil"]

NOTES = {
    "spx_monthly": "SP500 is the monthly AVERAGE of daily closes, not the month-end close. "
                   "Averaging smooths the series and flatters trend rules unless signals are lagged "
                   "an extra month. Dividend/earnings/CPI/PE10 are 0.0 (missing) in recent rows.",
    "gold_monthly": "Monthly series; treat as a monthly average.",
    "ust10y_monthly": "Monthly average yield in percent.",
    "fx_daily": "Wide format, units of foreign currency per 1 USD for every column "
                "(so EUR/USD = 1 / Euro). Rising values mean a stronger dollar.",
    "vix_daily": "Daily close of the CBOE VIX index (not investable directly).",
    "wti_daily": "Spot prices, not futures: no roll yield, not directly investable.",
    "brent_daily": "Spot (dated) Brent can sit far above front-month futures in a squeeze.",
    "natgas_daily": "Spot prices, not futures.",
}


def _download(url):
    req = urllib.request.Request(url, headers={"User-Agent": "equity-research-desk/1.0"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return r.read()


def _tidy(name, raw):
    df = pd.read_csv(io.BytesIO(raw))
    if name == "fx_daily":
        df = df[df["Country"].isin(FX_KEEP)]
        df = df.pivot_table(index="Date", columns="Country", values="Exchange rate")
        return df[[c for c in FX_KEEP if c in df.columns]].reset_index()
    if name == "spx_monthly":
        # Zeros in the fundamental columns are missing values, not zero.
        cols = [c for c in df.columns if c not in ("Date", "SP500")]
        df[cols] = df[cols].mask(df[cols] == 0)
    return df


def refresh():
    HISTORY.mkdir(parents=True, exist_ok=True)
    manifest = {"retrieved_at_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"), "datasets": {}}
    for name, (path, source, _, freq) in DATASETS.items():
        url = f"{BASE}/{path}"
        try:
            raw = _download(url)
        except Exception as exc:  # record the gap and move on
            manifest["datasets"][name] = {"url": url, "error": str(exc)}
            print(f"MISSING {name}: {exc}", file=sys.stderr)
            continue
        df = _tidy(name, raw)
        out = HISTORY / f"{name}.csv"
        df.to_csv(out, index=False)
        date_col = df.columns[0]
        manifest["datasets"][name] = {
            "url": url, "source": source, "frequency": freq, "file": str(out.relative_to(ROOT)),
            "rows": int(len(df)), "first": str(df[date_col].iloc[0]), "last": str(df[date_col].iloc[-1]),
            "sha256_upstream": hashlib.sha256(raw).hexdigest(), "notes": NOTES.get(name, ""),
        }
        print(f"{name:15s} {len(df):6d} rows  {df[date_col].iloc[0]} .. {df[date_col].iloc[-1]}")
    (HISTORY / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n")
    return manifest


def load(name, column=None):
    """Load a history file as a float Series (or DataFrame for fx_daily) indexed by date."""
    df = pd.read_csv(HISTORY / f"{name}.csv")
    date_col = df.columns[0]
    df[date_col] = pd.to_datetime(df[date_col])
    df = df.set_index(date_col).sort_index()
    if name == "fx_daily" and column is None:
        return df
    col = column or DATASETS[name][2]
    return df[col].astype(float).dropna()


if __name__ == "__main__":
    refresh()
