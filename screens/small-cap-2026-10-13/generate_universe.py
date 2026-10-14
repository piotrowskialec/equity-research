#!/usr/bin/env python3
"""
Builds small_cap_universe.txt from the S&P 600 (and optionally the S&P 400) on Wikipedia.

Fixes against the original: sends a browser User-Agent (Wikipedia returns 403 to pandas'
default), and adds --include-midcap because 600 index members are only a fraction of the
US companies between $100M and $3B.
Index membership is still a narrow universe. The 2026-10-13 run used all US SEC filers
via MetricDuck instead.
"""
import argparse
from io import StringIO

import pandas as pd
import requests

URLS = {
    "sp600": "https://en.wikipedia.org/wiki/List_of_S%26P_600_companies",
    "sp400": "https://en.wikipedia.org/wiki/List_of_S%26P_400_companies",
}
HEADERS = {"User-Agent": "Mozilla/5.0 (equity-research screener)"}


def fetch(index: str) -> list[str]:
    html = requests.get(URLS[index], headers=HEADERS, timeout=30).text
    df = pd.read_html(StringIO(html))[0]
    col = "Symbol" if "Symbol" in df.columns else df.columns[0]
    return df[col].astype(str).str.replace(".", "-", regex=False).tolist()


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--include-midcap", action="store_true", help="Also add the S&P 400.")
    a = p.parse_args()
    symbols = set(fetch("sp600"))
    if a.include_midcap:
        symbols |= set(fetch("sp400"))
    with open("small_cap_universe.txt", "w") as f:
        f.write("\n".join(sorted(symbols)) + "\n")
    print(f"Generated small_cap_universe.txt with {len(symbols)} tickers.")
