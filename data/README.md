# Data

| Folder | Contents | Written by |
|---|---|---|
| `history/` | Long historical series for backtests, plus `manifest.json` (source, URL, rows, first and last date, upstream checksum, quirks) | `python3 -m desk.data` |
| `snapshots/<date>/` | Point-in-time market data saved during a cycle: cross-asset snapshot, US yields and macro releases, calendars, coverage grid, entity ids | Market Scanner |

Every file records where its numbers came from and when. Read the notes in `history/manifest.json` before using a series: some are monthly averages and the energy prices are spot, not futures. Research and education only.
