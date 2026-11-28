"""Append one row to a CSV that uses Windows line endings (events/calendar.csv, events/scorecard.csv).

    python3 tools/csvrow.py events/calendar.csv 'date,ticker,event,...'

Keeps every line ending as \\r\\n and refuses a row whose column count differs from the header,
or one holding a raw carriage return or line feed (it would split the row; fixed 2026-11-28).
Added 2026-11-25: rows were appended with ad-hoc snippets.
"""
import csv
import io
import sys


def append(path, row):
    if "\r" in row or "\n" in row:
        raise ValueError("row contains a raw \\r or \\n; write it on one line")
    with open(path, "rb") as fh:
        raw = fh.read()
    header = next(csv.reader(io.StringIO(raw.decode().splitlines()[0])))
    cols = next(csv.reader(io.StringIO(row)))
    if len(cols) != len(header):
        raise ValueError(f"{len(cols)} columns, header has {len(header)}: {header}")
    if raw and not raw.endswith(b"\r\n"):
        raw = raw.rstrip(b"\r\n") + b"\r\n"
    with open(path, "wb") as fh:
        fh.write(raw + row.encode() + b"\r\n")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    append(sys.argv[1], sys.argv[2])
