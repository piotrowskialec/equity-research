"""Add or change one row of a CSV that uses Windows line endings (watchlist/master.csv).

    python3 tools/csvrow.py watchlist/master.csv 'TICKER,CANDIDATE,sector,...'                  append a row
    python3 tools/csvrow.py watchlist/master.csv --set TICKER status=VALUED next_step='...'    change fields of a row

Keeps every line ending as \\r\\n and refuses a row whose column count differs from the header, one holding a raw
carriage return or line feed (it would split the row; fixed 2026-11-28), an unknown column, or a missing key.
Added 2026-11-25 (rows were appended with ad-hoc snippets); --set added 2026-12-02 (v3: a valued CANDIDATE becomes VALUED).
"""
import csv
import io
import sys


def _check_text(text):
    if "\r" in text or "\n" in text:
        raise ValueError("value contains a raw \\r or \\n; write it on one line")


def append(path, row):
    _check_text(row)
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


def set_fields(path, key, updates):
    """Change the named fields of the row whose first column equals key; every other byte keeps its meaning."""
    for v in updates.values():
        _check_text(v)
    with open(path, "rb") as fh:
        reader = csv.DictReader(io.StringIO(fh.read().decode()))
        rows, header = list(reader), reader.fieldnames
    unknown = set(updates) - set(header)
    if unknown:
        raise ValueError(f"unknown column(s) {sorted(unknown)}; header is {header}")
    hits = [r for r in rows if r[header[0]] == key]
    if len(hits) != 1:
        raise ValueError(f"{len(hits)} rows with {header[0]} = {key!r}; need exactly one")
    hits[0].update(updates)
    out = io.StringIO()
    w = csv.DictWriter(out, fieldnames=header, lineterminator="\r\n")
    w.writeheader()
    w.writerows(rows)
    with open(path, "wb") as fh:
        fh.write(out.getvalue().encode())


if __name__ == "__main__":
    if len(sys.argv) == 3:
        append(sys.argv[1], sys.argv[2])
    elif len(sys.argv) >= 5 and sys.argv[2] == "--set" and all("=" in a for a in sys.argv[4:]):
        set_fields(sys.argv[1], sys.argv[3], dict(a.split("=", 1) for a in sys.argv[4:]))
    else:
        sys.exit(__doc__)
