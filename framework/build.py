"""Build one industry model: checks, exchange file and showcase page.

Usage: python framework/build.py industries/bank [--xsd DIR]

Writes to <folder>/dist. Checks run first, and nothing is written if they fail.
"""
import argparse
import sys
from pathlib import Path

from archikit import export, load
from archikit.check import check, precedent_triples
from archikit.page import write_page

PRECEDENT = Path(__file__).resolve().parents[1] / "model" / "skyarc-airways-archimate.xml"


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("folder", help="industry folder holding config.py, segments/ and views.py")
    ap.add_argument("--xsd", help="folder holding archimate3_Diagram.xsd to validate against")
    ap.add_argument("--out", help="output folder (default: <folder>/dist)")
    args = ap.parse_args()

    project = load(args.folder)
    errors, notes = check(project, precedent_triples(PRECEDENT))
    for line in notes:
        print("note:", line)
    for line in errors:
        print("error:", line)
    if errors:
        return 1
    out = Path(args.out or Path(args.folder) / "dist")
    write_page(project, export(project, out, args.xsd), out)
    (out / "model.json").unlink()  # already embedded in the page
    return 0


if __name__ == "__main__":
    sys.exit(main())
