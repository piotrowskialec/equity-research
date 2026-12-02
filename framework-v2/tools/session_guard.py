"""Step 0 pre-flight: right branch, right market date, no other run diverging on the same close.

    git fetch origin
    python3 tools/session_guard.py --expect-branch claude/cool-brown-mganav [--hours 48]

Checks, in order:
  1. the current branch is --expect-branch. A scheduled or new session can start on its own
     `claude/<random-name>` branch; work committed there never reaches the next run. Exits 2 and
     prints the exact commands to switch.
  2. the market date (tools/market_date.py): the New York date now, whether it is a US trading
     weekday, and the close a run may query. Holidays aren't known here (an OK-but-empty grouped
     bar on a weekday means closed).
  3. every `refs/remotes/origin/claude/*` branch holding commits that HEAD lacks, made in the last
     --hours (default 48). On 2026-11-27 two runs did the same close on separate branches and
     nobody noticed until a hand merge. Each is listed with its commit count, newest commit and the
     merge command. Exits 1 if any.
  4. (since 2026-12-01) weekdays between the newest `watchlist/prices/<date>.csv` and the market
     date with no prices file: a run that never happened (2026-11-30 was missed and nobody was
     told). Printed as MISSED SESSIONS; it doesn't change the exit code. Holidays aren't known,
     so a listed day may have been a closed market. A missed Monday means the weekly steps (1b, 7)
     are due today.
Exit 0 means: right branch, nothing recent left unmerged. Read-only except for what you run.
It reads the remote refs as they are; run `git fetch origin` first (the routine does).
Added 2026-11-28.
"""
import argparse
import pathlib
import subprocess
import sys
from datetime import datetime, timedelta, timezone

TOOLS = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(TOOLS))

import market_date  # noqa: E402

REPO = TOOLS.parent.parent


def git(repo, *args):
    """stdout of a git command in `repo` (stripped); raises CalledProcessError on failure."""
    return subprocess.run(["git", "-C", str(repo), *args], check=True, capture_output=True,
                          text=True).stdout.strip()


def current_branch(repo):
    return git(repo, "rev-parse", "--abbrev-ref", "HEAD")


def branch_fix(expect, repo):
    """The exact commands that put this checkout on `expect`."""
    local = subprocess.run(["git", "-C", str(repo), "rev-parse", "--verify", "--quiet", f"refs/heads/{expect}"],
                           capture_output=True).returncode == 0
    if local:
        return f"git fetch origin {expect} && git checkout {expect} && git merge --no-edit origin/{expect}"
    return f"git fetch origin {expect} && git checkout -b {expect} origin/{expect}"


def unmerged_recent(repo, now, hours=48, prefix="refs/remotes/origin/claude/"):
    """[(branch, commits HEAD lacks made since now-hours, newest such commit 'hash date subject')]."""
    since = (now - timedelta(hours=hours)).astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    refs = git(repo, "for-each-ref", "--format=%(refname)", prefix).splitlines()
    out = []
    for ref in sorted(r for r in refs if r):
        log = git(repo, "log", "--format=%h %cI %s", f"--since={since}", f"HEAD..{ref}").splitlines()
        if log:
            out.append((ref.removeprefix("refs/remotes/"), len(log), log[0]))
    return out


def missed_sessions(prices_dir, close):
    """Weekdays after the newest prices file and before `close` with no prices file (oldest first)."""
    from datetime import date
    dates = []
    for f in pathlib.Path(prices_dir).glob("*.csv"):
        try:
            dates.append(date.fromisoformat(f.stem))
        except ValueError:
            continue
    have = {d for d in dates if d < close}
    if not have:
        return []
    day, out = max(have) + timedelta(days=1), []
    while day < close:
        if day.weekday() < 5 and day not in have:
            out.append(day)
        day += timedelta(days=1)
    return out


def market_lines(now):
    ny = now.astimezone(market_date.NY)
    close = market_date.market_date(now)
    weekday = ny.weekday() < 5
    done = ny.time() >= market_date.CLOSE_DONE
    today = (f"New York now {ny:%Y-%m-%d %H:%M} {ny:%A}: "
             + ("a US trading weekday (holidays not known here)" if weekday else "not a trading day (weekend)")
             + ("; today's session has finished" if weekday and done else
                "; today's session has not finished" if weekday else ""))
    return [today, f"Market date (the close to query): {close.isoformat()} {close:%A}"]


def run(expect, repo=REPO, now=None, hours=48):
    """(exit code, lines to print)."""
    now = now or datetime.now(timezone.utc)
    lines = []
    branch = current_branch(repo)
    if branch != expect:
        lines += [f"BRANCH MISMATCH: on '{branch}', expected '{expect}'.",
                  f"Fix: {branch_fix(expect, repo)}",
                  "If this branch has commits of its own, merge them into the expected branch first "
                  f"(git checkout {expect} && git merge --no-edit {branch}); never force-push."]
        return 2, lines
    lines.append(f"Branch OK: {branch}")
    lines += market_lines(now)
    missed = missed_sessions(repo / "framework-v2" / "watchlist" / "prices", market_date.market_date(now))
    if missed:
        lines.append("MISSED SESSIONS (no prices file; holidays not known here): "
                     + ", ".join(f"{d.isoformat()} {d:%A}" for d in missed)
                     + ". Do any weekly step a missed Monday owed (1b macro snapshot, 7 calibration) and "
                     "check events that passed meanwhile (lesson 2026-12-01).")
    stray = unmerged_recent(repo, now, hours)
    if stray:
        lines.append(f"UNMERGED: {len(stray)} remote claude/* branch(es) have commits from the last {hours}h "
                     "that this branch lacks. Another run may be on the same close: continue its files, "
                     "don't start a second copy (lesson 2026-11-27).")
        for ref, n, newest in stray:
            lines.append(f"  - {ref}: {n} commit(s); newest {newest}")
            lines.append(f"    merge: git merge --no-edit {ref}   (if it conflicts: git merge --abort, and stop)")
        return 1, lines
    lines.append(f"No unmerged remote claude/* commits in the last {hours}h.")
    return 0, lines


def main(argv):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--expect-branch", required=True)
    ap.add_argument("--hours", type=float, default=48)
    ap.add_argument("--repo", default=str(REPO))
    a = ap.parse_args(argv[1:])
    code, lines = run(a.expect_branch, pathlib.Path(a.repo), hours=a.hours)
    print("\n".join(lines))
    return code


if __name__ == "__main__":
    sys.exit(main(sys.argv))
