"""One place that turns a command-line target into files, wherever the command is run from.

    from _paths import FRAMEWORK_ROOT, resolve_target, resolve_model

A command-line argument used to be read relative to the shell's working directory, so the same command failed from
the repo root. Added 2026-12-02.

A target may be written as any of:
  - a ticker:            SBC   (case-insensitive: sbc works too)
  - a coverage folder:   coverage/SBC, framework-v2/coverage/SBC, ./coverage/SBC/, an absolute path
  - a file in it:        coverage/SBC/fair_value.md, coverage/SBC/model.json
Paths are tried relative to the working directory first, then to framework-v2/, then to the repo root. The folder must
be a direct child of framework-v2/coverage/: anything else is refused with a clear message (never a traceback).
"""
import pathlib
import re

FRAMEWORK_ROOT = pathlib.Path(__file__).resolve().parent.parent
REPO_ROOT = FRAMEWORK_ROOT.parent
COVERAGE = FRAMEWORK_ROOT / "coverage"
TICKER = re.compile(r"^[A-Za-z][A-Za-z0-9.\-]{0,9}$")


class TargetError(ValueError):
    """A command-line target that names no coverage folder."""


class Target:
    """ticker, folder (absolute) and the file named inside it (absolute, or None when a ticker or folder was given)."""

    def __init__(self, ticker, folder, file=None):
        self.ticker, self.folder, self.file = ticker, folder, file

    @property
    def model(self):
        return self.folder / "model.json"

    def __repr__(self):
        return f"Target({self.ticker!r}, {self.folder}, file={self.file})"


def _candidates(arg, cwd):
    p = pathlib.Path(arg).expanduser()
    if p.is_absolute():
        return [p]
    return [cwd / p, FRAMEWORK_ROOT / p, REPO_ROOT / p]


def resolve_target(arg, cwd=None):
    """Target for a ticker, a coverage folder or a file inside one. Raises TargetError otherwise."""
    if arg is None or not str(arg).strip():
        raise TargetError("no target given: pass a ticker (SBC), a folder (coverage/SBC) or a file in one")
    arg = str(arg).strip()
    cwd = pathlib.Path(cwd) if cwd else pathlib.Path.cwd()
    hit = next((c.resolve() for c in _candidates(arg, cwd) if c.exists()), None)
    if hit is None and TICKER.match(arg) and "/" not in arg:
        for name in (arg, arg.upper()):
            if (COVERAGE / name).is_dir():
                hit = (COVERAGE / name).resolve()
                break
    if hit is None:
        raise TargetError(f"{arg!r} is not a ticker with a coverage folder, nor a path under framework-v2/coverage/")
    folder, file = (hit.parent, hit) if hit.is_file() else (hit, None)
    if folder.parent != COVERAGE.resolve():
        raise TargetError(f"{arg!r} resolves to {folder}, which is not a coverage/<TICKER> folder")
    return Target(folder.name, folder, file)


def resolve_model(arg, cwd=None):
    """Path of a model file: an existing .json path as given (examples included), else the target's model.json."""
    cwd = pathlib.Path(cwd) if cwd else pathlib.Path.cwd()
    for c in _candidates(str(arg), cwd):
        if c.is_file() and c.suffix == ".json":
            return c.resolve()
    t = resolve_target(arg, cwd)
    if not t.model.exists():
        raise TargetError(f"{t.folder} has no model.json")
    return t.model


def rel(path):
    """A path shown relative to framework-v2/ when it lives there (stable output whatever the working directory)."""
    p = pathlib.Path(path).resolve()
    try:
        return str(p.relative_to(FRAMEWORK_ROOT))
    except ValueError:
        return str(p)
