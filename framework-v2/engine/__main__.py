"""Fair value of one company against its price: python3 -m engine <TICKER | coverage/<T> | model.json> [--write]

Prints the fair value card (engine/value.py). With --write, saves coverage/<T>/fair_value.md and fair_value.json.
The model's "type" picks how its 3-year value is built: growth, financial, biotech or real_asset.
"""
import json
import pathlib
import sys

from . import value
from .common import load_config, validate_scenarios

FRAMEWORK_ROOT = pathlib.Path(__file__).resolve().parent.parent


def model_path(arg):
    """The model file for an argument, from any directory: a path as given, the same path under framework-v2/, a
    coverage folder's model.json, or coverage/<TICKER>/model.json."""
    p = pathlib.Path(arg)
    for cand in ([p] if p.is_absolute() else [p, FRAMEWORK_ROOT / p]):
        if cand.is_file():
            return cand
        if cand.is_dir() and (cand / "model.json").is_file():
            return cand / "model.json"
    for name in (str(arg), str(arg).upper()):
        cand = FRAMEWORK_ROOT / "coverage" / name / "model.json"
        if "/" not in name and cand.is_file():
            return cand
    sys.exit(f"engine: no model file for {arg!r} (give a model.json path, a coverage folder or a ticker)")


def load(path):
    with open(path) as fh:
        c = json.load(fh)
    if c["type"] != "biotech":
        validate_scenarios(c["scenarios"])
    return c


def run(c, cfg=None):
    """The fair value summary for a model (engine/value.simulate)."""
    return value.simulate(c, cfg or load_config())


def main(argv):
    args = [a for a in argv[1:] if a != "--write"]
    if len(args) != 1:
        sys.exit(__doc__)
    path = model_path(args[0])
    c = load(path)
    s = run(c)
    print(value.card(s, c), end="")
    if "--write" in argv:
        value.write(path.parent, s, c)
        print(f"Wrote {path.parent.name}/fair_value.md and fair_value.json")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
