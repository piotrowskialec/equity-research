"""Check that a daily run left what the next run needs: the day's learning written down and handed on.

    python3 tools/check_daily.py [YYYY-MM-DD]     (default: the latest daily report)

Fails (exit 1) unless, for that day:
  1. watchlist/daily/<day>.md has every hand-written section filled in (no "(fill in" left);
  2. if its "Mistakes found and fixed today" lists a mistake, ../docs/lessons-learned.md has a
     dated entry for that day ("## <day>");
  3. logs/<day>/handoff.md exists and has a "## Next work" section, so tomorrow's run can start
     from it alone.
Run it before committing a daily run.
"""
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))

from daily_watch import HAND_SECTIONS, PLACEHOLDER  # noqa: E402

MISTAKES = "## Mistakes found and fixed today"
NONE_FOUND = re.compile(r"^\s*-?\s*none( found)?\.?\s*$", re.I)


def section(text, heading):
    """The body under a heading, up to the next '## ' heading."""
    if heading not in text:
        return None
    body = text.split(heading, 1)[1]
    return body.split("\n## ", 1)[0].strip()


def check(day, root=ROOT):
    problems = []
    daily = root / "watchlist" / "daily" / f"{day}.md"
    if not daily.exists():
        return [f"no daily report {daily.relative_to(root)}"]
    text = daily.read_text()
    for h in HAND_SECTIONS:
        body = section(text, h)
        if body is None:
            problems.append(f"{daily.name}: missing section '{h}'")
        elif not body or PLACEHOLDER in body:
            problems.append(f"{daily.name}: '{h}' is not filled in")
    mistakes = section(text, MISTAKES)
    if mistakes and PLACEHOLDER not in mistakes and not NONE_FOUND.match(mistakes):
        lessons = root.parent / "docs" / "lessons-learned.md"
        if not (lessons.exists() and re.search(rf"^## {day}\b", lessons.read_text(), re.M)):
            problems.append(f"mistakes listed for {day} but docs/lessons-learned.md has no '## {day}' entry")
    handoff = root / "logs" / day / "handoff.md"
    if not handoff.exists():
        problems.append(f"no handoff note {handoff.relative_to(root)} for the next run")
    elif "## Next work" not in handoff.read_text():
        problems.append(f"{handoff.relative_to(root)} has no '## Next work' section")
    return problems


def latest_day(root=ROOT):
    files = sorted((root / "watchlist" / "daily").glob("*.md"))
    if not files:
        sys.exit("no daily report in watchlist/daily/")
    return files[-1].stem


def main(argv):
    day = argv[1] if len(argv) > 1 else latest_day()
    problems = check(day)
    for p in problems:
        print("PROBLEM:", p)
    print(f"{day}: " + ("ready to commit" if not problems else f"{len(problems)} problem(s)"))
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
