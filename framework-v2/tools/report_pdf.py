"""Render a company report to PDF (US Letter, page numbers, "not advice" footer).

    python3 tools/report_pdf.py coverage/<TICKER> [report.md]

Writes <report>.pdf next to the report (default: the folder's latest report). Needs the Python
`markdown` package and Node with Playwright and its Chromium (preinstalled in the cloud sessions).
The PDF is a rendering only: check the markdown with tools/check_report.py first; edit the markdown,
never the PDF. Added 2026-11-26: the first NMIH PDF was made with a one-off script outside the repo,
so nobody could rebuild it, and a list run into its paragraph because this markdown dialect needs a
blank line before a list.
"""
import pathlib
import re
import subprocess
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
ITEM = re.compile(r"\s*(?:[-*]|\d+\.)\s")

CSS = """
@page { size: Letter; margin: 0.7in 0.75in 0.8in; }
body { font-family: 'DejaVu Sans', Arial, sans-serif; font-size: 9.6pt; line-height: 1.42; color: #1d1d1f; }
h1 { font-size: 17pt; margin: 0 0 6pt; padding-bottom: 6pt; border-bottom: 2px solid #1f3a5f; color: #1f3a5f; }
h2 { font-size: 12pt; color: #1f3a5f; margin: 16pt 0 5pt; padding-bottom: 2pt; border-bottom: 1px solid #c9d3df; page-break-after: avoid; }
p { margin: 5pt 0; }
em { color: #555; }
table { border-collapse: collapse; width: 100%; margin: 6pt 0 8pt; font-size: 8.6pt; page-break-inside: avoid; }
th { background: #1f3a5f; color: #fff; text-align: left; padding: 4pt 5pt; font-weight: 600; }
td { border-bottom: 1px solid #dde3ea; padding: 3.5pt 5pt; vertical-align: top; }
tr:nth-child(even) td { background: #f5f7fa; }
ul, ol { margin: 4pt 0 6pt; padding-left: 18pt; }
li { margin: 2pt 0; }
code { font-family: 'DejaVu Sans Mono', monospace; font-size: 8.2pt; background: #eef1f5; padding: 0 2pt; border-radius: 2px; }
a { color: #1f5fa8; text-decoration: none; }
strong { color: #000; }
"""

PRINT_JS = r"""const { chromium } = require('playwright');
(async () => {
  const [,, html, pdf] = process.argv;
  const b = await chromium.launch(); const p = await b.newPage();
  await p.goto('file://' + html, { waitUntil: 'load' });
  await p.pdf({ path: pdf, format: 'Letter', printBackground: true, preferCSSPageSize: true,
    displayHeaderFooter: true, headerTemplate: '<span></span>',
    footerTemplate: '<div style="font-size:7pt;color:#888;width:100%;padding:0 0.75in;display:flex;justify-content:space-between"><span>' + process.argv[4] + '</span><span><span class="pageNumber"></span> / <span class="totalPages"></span></span></div>' });
  await b.close();
})();
"""


def to_html(md_text):
    """Markdown -> standalone HTML. Inserts the blank line python-markdown needs before a list and
    widens 2-space nested items to 4 (GitHub renders both without it)."""
    import markdown  # noqa: PLC0415 - optional dependency, only for PDFs
    fixed = []
    for ln in md_text.splitlines():
        if ITEM.match(ln) and fixed and fixed[-1].strip() and not ITEM.match(fixed[-1]) and not fixed[-1].startswith("|"):
            fixed.append("")
        fixed.append(re.sub(r"^  (?=[-*] )", "    ", ln))
    md = "\n".join(fixed)
    body = markdown.markdown(md, extensions=["tables", "sane_lists"])
    title = md.splitlines()[0].lstrip("# ").strip()
    return (f"<!doctype html><html><head><meta charset='utf-8'><title>{title}</title>"
            f"<style>{CSS}</style></head><body>{body}</body></html>"), title


def render(report):
    report = pathlib.Path(report).resolve()
    html, title = to_html(report.read_text())
    m = re.match(r"(.+?) \((\w+)\)", title)
    date = re.search(r"report-(\d{4}-\d{2}-\d{2})", report.name)
    footer = f"{m.group(1)} ({m.group(2)}) · 3-year report · {date.group(1) if date else ''} · Research, not personal financial advice" if m else "Research, not personal financial advice"
    pdf = report.with_suffix(".pdf")
    with tempfile.TemporaryDirectory() as tmp:
        h, j = pathlib.Path(tmp) / "r.html", pathlib.Path(tmp) / "print.js"
        h.write_text(html)
        j.write_text(PRINT_JS)
        subprocess.run(["node", str(j), str(h), str(pdf), footer], check=True)
    return pdf


def cli(argv):
    if len(argv) not in (2, 3):
        sys.exit(__doc__)
    folder = pathlib.Path(argv[1])
    if len(argv) == 3:
        report = argv[2]
    elif folder.is_file():  # a report path alone renders that report (added 2026-12-01, as in check_report.py)
        report = folder
    else:
        report = sorted(folder.glob("report-*.md"))[-1]
    print("Wrote", render(report))
    return 0


if __name__ == "__main__":
    sys.exit(cli(sys.argv))
