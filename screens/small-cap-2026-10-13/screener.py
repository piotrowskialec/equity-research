#!/usr/bin/env python3
"""
Small-cap compounder screener (corrected version of the 2026-10-13 submission).

Gates (all must pass):
  1. US domicile
  2. $100M <= market cap <= $3.0B
  3. Price / trailing sales <= 2.0x
  4. Net margin >= 10%, ROE >= 12%, free cash flow > 0
  5. Net cash, OR (net debt / EBITDA <= 1.5x AND debt / equity <= 0.60)

Fixes against the original:
  - P/S no longer falls back to forward P/E. It is market cap / trailing revenue.
  - FCF must be > 0. The original passed negative FCF whenever operating cash flow was positive.
  - Missing data is a logged rejection, not a silent drop. Every ticker gets a reason.
  - Debt/equity is computed from total debt / book equity when Yahoo's field is missing,
    instead of defaulting to 0 (which passed every leveraged name with a gap).
  - Earnings-quality flags: net margin above operating margin (one-off gain or tax benefit)
    and operating cash flow below 80% of net income. These were behind every false
    positive in the 2026-10-13 run (BLBD, PSIX, TDC, INSP, HIPO).
  - Banks are flagged: deposits are not "debt", so gate 5 cannot measure their leverage.
  - Retries with backoff for Yahoo rate limits. Default 4 workers.
"""

import argparse
import sys
import time
from concurrent.futures import ThreadPoolExecutor, as_completed

import pandas as pd
import yfinance as yf

MAX_MKT_CAP = 3_000_000_000
MIN_MKT_CAP = 100_000_000
MAX_PS = 2.00
MIN_NET_MARGIN = 0.10
MIN_ROE = 0.12
MAX_NET_DEBT_TO_EBITDA = 1.50
MAX_DEBT_TO_EQUITY = 0.60
MIN_CASH_CONVERSION = 0.80


def fetch_info(ticker: str, retries: int = 4) -> dict:
    for attempt in range(retries):
        try:
            info = yf.Ticker(ticker).info
            if info and info.get("marketCap") is not None:
                return info
        except Exception:
            pass
        time.sleep(2 ** (attempt + 1))
    return {}


def num(info: dict, key: str):
    v = info.get(key)
    return float(v) if isinstance(v, (int, float)) else None


def evaluate_ticker(ticker: str) -> dict:
    row = {"Ticker": ticker, "Pass": False, "Reason": "", "Flags": ""}
    info = fetch_info(ticker)
    if not info:
        row["Reason"] = "no data from Yahoo"
        return row

    row["Company"] = info.get("shortName", ticker)
    row["Sector"] = info.get("sector", "N/A")

    # Gate 1: US only
    if (info.get("country") or "").lower() not in ("united states", "usa"):
        row["Reason"] = f"gate 1: country {info.get('country')!r}"
        return row

    # Gate 2: market cap
    mkt_cap = num(info, "marketCap")
    if mkt_cap is None or not (MIN_MKT_CAP <= mkt_cap <= MAX_MKT_CAP):
        row["Reason"] = f"gate 2: market cap {mkt_cap}"
        return row

    # Gate 3: P/S from market cap and trailing revenue only
    revenue = num(info, "totalRevenue")
    if not revenue or revenue <= 0:
        row["Reason"] = "gate 3: missing revenue"
        return row
    ps = mkt_cap / revenue
    if ps > MAX_PS:
        row["Reason"] = f"gate 3: P/S {ps:.2f}x"
        return row

    # Gate 4: margin, ROE, FCF
    net_margin = num(info, "profitMargins")
    roe = num(info, "returnOnEquity")
    fcf = num(info, "freeCashflow")
    missing = [k for k, v in (("net margin", net_margin), ("ROE", roe), ("FCF", fcf)) if v is None]
    if missing:
        row["Reason"] = f"gate 4: missing {', '.join(missing)}"
        return row
    if net_margin < MIN_NET_MARGIN:
        row["Reason"] = f"gate 4: net margin {net_margin:.1%}"
        return row
    if roe < MIN_ROE:
        row["Reason"] = f"gate 4: ROE {roe:.1%}"
        return row
    if fcf <= 0:
        row["Reason"] = f"gate 4: FCF {fcf / 1e6:.1f}M"
        return row

    # Gate 5: net cash, or net debt/EBITDA <= 1.5x and D/E <= 0.60
    cash = num(info, "totalCash") or 0.0
    debt = num(info, "totalDebt")
    if debt is None:
        row["Reason"] = "gate 5: missing total debt"
        return row
    net_debt = debt - cash
    ebitda = num(info, "ebitda")
    de = num(info, "debtToEquity")
    if de is not None:
        de /= 100.0  # Yahoo reports a percentage
    else:
        equity = (num(info, "bookValue") or 0) * (num(info, "sharesOutstanding") or 0)
        de = debt / equity if equity > 0 else None

    if net_debt > 0:
        if not ebitda or ebitda <= 0:
            row["Reason"] = "gate 5: net debt with no positive EBITDA"
            return row
        if net_debt / ebitda > MAX_NET_DEBT_TO_EBITDA:
            row["Reason"] = f"gate 5: net debt/EBITDA {net_debt / ebitda:.2f}x"
            return row
        if de is None or de > MAX_DEBT_TO_EQUITY:
            row["Reason"] = f"gate 5: D/E {de if de is None else round(de, 2)}"
            return row

    # Earnings-quality flags (do not reject; they decide what gets read by hand)
    flags = []
    op_margin = num(info, "operatingMargins")
    if op_margin is not None and net_margin > op_margin:
        flags.append("net margin > operating margin (one-off gain or tax benefit?)")
    ocf = num(info, "operatingCashflow")
    net_income = net_margin * revenue
    if ocf is not None and net_income > 0 and ocf / net_income < MIN_CASH_CONVERSION:
        flags.append(f"OCF/NI {ocf / net_income:.2f}")
    if row["Sector"] == "Financial Services":
        flags.append("financial: gate 5 does not measure deposit/reserve leverage")

    row.update({
        "Pass": True,
        "Flags": "; ".join(flags),
        "Market Cap ($M)": round(mkt_cap / 1e6, 1),
        "P/S": round(ps, 2),
        "Net Margin (%)": round(net_margin * 100, 2),
        "Operating Margin (%)": round(op_margin * 100, 2) if op_margin is not None else None,
        "ROE (%)": round(roe * 100, 2),
        "FCF ($M)": round(fcf / 1e6, 1),
        "Net Debt ($M)": round(net_debt / 1e6, 1),
        "Net Debt/EBITDA": round(net_debt / ebitda, 2) if net_debt > 0 and ebitda else 0.0,
        "D/E": round(de, 2) if de is not None else None,
        "Trailing P/E": round(num(info, "trailingPE"), 2) if num(info, "trailingPE") else None,
    })
    return row


def main():
    parser = argparse.ArgumentParser(description="Run the small-cap fundamental screener.")
    parser.add_argument("--tickers-file", default="small_cap_universe.txt")
    parser.add_argument("--workers", type=int, default=4)
    parser.add_argument("--out", default="screener_results.csv")
    parser.add_argument("--audit", default="screener_audit.csv", help="Every ticker with its pass/fail reason.")
    args = parser.parse_args()

    try:
        with open(args.tickers_file) as f:
            tickers = sorted({line.strip().upper() for line in f if line.strip()})
    except FileNotFoundError:
        sys.exit(f"Error: {args.tickers_file} not found. Run generate_universe.py first.")

    print(f"Loaded {len(tickers)} tickers. Scanning fundamentals...")
    rows = []
    with ThreadPoolExecutor(max_workers=args.workers) as pool:
        futures = {pool.submit(evaluate_ticker, t): t for t in tickers}
        for fut in as_completed(futures):
            r = fut.result()
            rows.append(r)
            if r["Pass"]:
                flag = f"  FLAGS: {r['Flags']}" if r["Flags"] else ""
                print(f" [PASS] {r['Ticker']:<5} | P/S {r['P/S']}x | margin {r['Net Margin (%)']}% | ROE {r['ROE (%)']}%{flag}")

    audit = pd.DataFrame(rows).sort_values("Ticker")
    audit.to_csv(args.audit, index=False)
    no_data = (audit["Reason"] == "no data from Yahoo").sum()
    print(f"\nAudit of all {len(audit)} tickers saved to {args.audit} ({no_data} returned no data).")

    passed = audit[audit["Pass"]].copy()
    if passed.empty:
        print("No companies met all criteria.")
        return
    # Clean names (no flags) first, then by ROE. This is an ordering for review, not a valuation.
    passed["_flagged"] = passed["Flags"].astype(bool)
    passed = passed.sort_values(["_flagged", "ROE (%)"], ascending=[True, False]).drop(columns=["_flagged", "Pass", "Reason"])
    passed.to_csv(args.out, index=False)
    print(f"Saved {len(passed)} passing stocks to {args.out}\n")
    print(passed.to_string(index=False))


if __name__ == "__main__":
    main()
