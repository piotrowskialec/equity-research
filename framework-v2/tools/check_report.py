"""Check that every number in a company report can be traced.

    python3 tools/check_report.py <TICKER | coverage/<TICKER> | coverage/<TICKER>/report-<date>.md> [report.md]

Runs from the repo root or framework-v2/ alike (tools/_paths.py).

A number in the report passes if it matches (at the precision shown) a number in:
the engine's printed output for the model, `sources.md`, `model.json`, `config/framework.yaml`,
`projection.csv`, `monte_carlo_summary.json` (v2.1), or a repo file or folder the report cites in backticks.
Matching follows the unit: a percent matches a percent or a decimal (14% = 0.14), $bn matches
$bn or $M (26.7 = 26,748), anything else matches as written.
A pass means a matching number exists, not that it is the right one: whole-number percents
(e.g. "15%") are a weak check because many sources contain them. Re-read the headline numbers.
Dates, fiscal labels, links and bare whole numbers below 100 without a unit are skipped.

Anything printed as UNTRACED must be corrected, or written into `sources.md` with how it was
computed, before the report is committed. Exit code 1 if anything is untraced.
Added 2026-11-25: the MSFT report said "about 46%" where the sources gave 45.2%; it was caught by hand.
"""
import contextlib
import io
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))

from engine.__main__ import main as engine_main  # noqa: E402
from _paths import TargetError, rel, resolve_target  # noqa: E402

NUM = re.compile(r"(?<![\w.])([−\-+]?)\$?(\d{1,3}(?:,\d{3})+|\d+)(?:\.(\d+))?\s?(%|x|bn|M|mn)?(?![\w])")
SKIP = [
    re.compile(r"\(https?://[^)]*\)"),          # link targets
    re.compile(r"https?://\S+"),
    re.compile(r"\d{4}-\d{2}-\d{2}"),           # dates
    re.compile(r"\b(?:FY|CY|Q[1-4] ?FY|Q)\d{2,4}\b"),  # fiscal labels: FY2025, Q1 FY27, Q2
    re.compile(r"\b(?:19|20)\d{2}\b"),          # years
    re.compile(r"`[^`]*`"),                     # code, field names, commands
]


def numbers(text):
    """(value, decimals, unit, line number, as written) for each number in text."""
    out = []
    for n, line in enumerate(text.splitlines(), 1):
        for pat in SKIP:
            line = pat.sub(" ", line)
        for m in NUM.finditer(line):
            whole, frac, unit = m.group(2).replace(",", ""), m.group(3), m.group(4)
            dec = len(frac) if frac else 0
            v = float(f"{whole}.{frac}" if frac else whole)
            if not unit and not frac and v < 100:
                continue
            out.append((v, dec, unit, n, m.group(0).strip()))
    return out


def corpus_values(texts, model, cfg_text):
    vals = set()
    for t in texts + [cfg_text]:
        for v, *_ in numbers(t):
            vals.add(v)
        # Also bare small numbers and decimals in the corpus (e.g. 0.14, 22) count.
        for m in re.finditer(r"-?\d+(?:\.\d+)?", t.replace(",", "")):
            vals.add(abs(float(m.group(0))))

    def walk(o):
        if isinstance(o, dict):
            for x in o.values():
                walk(x)
        elif isinstance(o, list):
            for x in o:
                walk(x)
        elif isinstance(o, (int, float)) and not isinstance(o, bool):
            vals.add(abs(float(o)))
    walk(model)
    return vals


def traced(v, dec, corpus, unit=None):
    """True if a corpus number, read in the report's unit, rounds to v at the precision shown."""
    tol = 0.5 * 10 ** -dec + 1e-9
    for c in corpus:
        cands = [c]
        if unit == "%" and c <= 1.5:
            cands.append(c * 100)          # 0.452 -> 45.2%
        elif unit == "bn":
            cands += [c / 1000, c / 1e9]   # 26748 ($M) or 26,748,000,000 -> 26.7bn
        elif unit in ("M", "mn"):
            cands += [c * 1000, c / 1e6]   # 0.075 ($bn) or 75,000,000 -> 75M
        elif unit is None and dec and c >= 1000:
            cands.append(c / 1000)         # "$26.7" written without "bn" in a $bn table
        if any(abs(x - v) <= tol for x in cands):
            return True
    return False


def cited_files(text):
    """Text of repo files or folders the report cites in backticks (e.g. a screen folder):
    a number taken from a cited screen counts as traced. Added 2026-11-25."""
    out = []
    for ref in re.findall(r"`([\w./-]+)`", text):
        p = (ROOT / ref)
        if not p.resolve().is_relative_to(ROOT) or not p.exists():
            continue
        files = [p] if p.is_file() else sorted(q for q in p.rglob("*") if q.suffix in (".csv", ".md", ".json", ".py"))
        out += [f.read_text(errors="ignore") for f in files[:50]]
    return out


def check(folder, report=None):
    folder = pathlib.Path(folder)
    report = pathlib.Path(report) if report else sorted(folder.glob("report-*.md"))[-1]
    model_path = folder / "model.json"
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        engine_main(["engine", str(model_path)])
    texts = [buf.getvalue(), (folder / "sources.md").read_text(), model_path.read_text()]
    texts += cited_files(report.read_text())
    prices = folder / "prices.csv"
    if prices.exists():  # closes behind the drawdown and the 20-day move
        texts.append(prices.read_text())
    proj = folder / "projection.csv"
    if proj.exists():  # the engine's year-by-year output (revenue, cash, shares) counts too
        texts.append(proj.read_text())
    mc = folder / "monte_carlo_summary.json"
    if mc.exists():  # v2.1 (2026-12-02): the core Monte Carlo's percentiles, probabilities and Spearman ranks
        texts.append(mc.read_text())
    sotp = folder / "sotp.json"
    if sotp.exists():  # a sum-of-parts report quotes tools/sotp_check.py's output (added 2026-11-28)
        import sotp_check
        text, problems = sotp_check.report_for(folder)
        texts += [sotp.read_text()] + ([text] if text else [])
    corpus = corpus_values(texts, json.loads(model_path.read_text()),
                           (ROOT / "config" / "framework.yaml").read_text())
    missing = [(n, raw) for v, dec, unit, n, raw in numbers(report.read_text())
               if not traced(v, dec, corpus, unit)]
    return report, missing


def cli(argv):
    """check_report.py TARGET [REPORT]: TARGET is a ticker, a coverage folder or a report path, from any working
    directory (tools/_paths.py, 2026-12-02). A folder with no report is a first pass: nothing to check, exit 0."""
    if len(argv) not in (2, 3):
        sys.exit(__doc__)
    try:
        t = resolve_target(argv[1], allow_outside=True)
        report = None
        if len(argv) == 3:
            given = pathlib.Path(argv[2])
            report = next((p.resolve() for p in (given, t.folder / given.name, ROOT / given) if p.is_file()), None)
            if report is None:
                raise TargetError(f"report {argv[2]!r} not found")
    except TargetError as e:
        print(f"check_report: {e}")
        return 2
    report = report or t.report or t.latest_report()
    if report is None:
        print(f"no report in {rel(t.folder)} (first pass or not valued): nothing to check")
        return 0
    report, missing = check(t.folder, report)
    for n, raw in missing:
        print(f"UNTRACED {report.name}:{n}: {raw}")
    print(f"{len(missing)} untraced number(s) in {rel(report)}")
    return 1 if missing else 0


if __name__ == "__main__":
    sys.exit(cli(sys.argv))
