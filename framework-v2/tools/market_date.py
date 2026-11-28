"""The close a run may query: the New York market date, never a UTC future date or a weekend.

    python3 tools/market_date.py            prints e.g. "2026-11-27 Friday (New York now 2026-11-27 21:59)"
    python3 tools/market_date.py --date     prints only the date, for scripts

The session's injected date and the container clock are UTC. After 7pm New York (8pm in summer)
UTC is already tomorrow, and on Friday evening it's Saturday. Rule (watchlist/DAILY_ROUTINE.md,
"Dates"): take the New York date; if the regular session hasn't finished (before 16:15 New York),
step back a day; then step back over Saturday and Sunday. The result is never after the New York
date and never a weekend. Market holidays aren't known here: an OK-but-empty Massive grouped bar
on the returned weekday means the market was closed (no prices file that day).
Added 2026-11-28.
"""
import sys
from datetime import datetime, time, timedelta
from zoneinfo import ZoneInfo

NY = ZoneInfo("America/New_York")
CLOSE_DONE = time(16, 15)   # regular close plus 15 minutes for the bar; half days close earlier, so this is conservative


def market_date(now=None):
    """Latest weekday whose regular session has finished, as of `now` (any aware datetime; default: now)."""
    ny = (now or datetime.now(NY)).astimezone(NY)
    d = ny.date()
    if ny.time() < CLOSE_DONE:
        d -= timedelta(days=1)
    while d.weekday() >= 5:      # 5 = Saturday, 6 = Sunday
        d -= timedelta(days=1)
    return d


def main(argv):
    d = market_date()
    if "--date" in argv:
        print(d.isoformat())
    else:
        print(f"{d.isoformat()} {d.strftime('%A')} (New York now {datetime.now(NY):%Y-%m-%d %H:%M})")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
