"""Build one industry model: checks, exchange file and showcase page.

Usage: python framework/build.py industries/bank [--xsd DIR]

Writes to <folder>/dist. Checks run first, and nothing is written if they fail.
"""
import argparse
import sys
from pathlib import Path

from archikit import export, load
from archikit.check import check
from archikit.page import write_page
from archikit.report import write_report


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("folder", help="industry folder holding config.py, business_case.py, segments/ and views.py")
    ap.add_argument("--xsd", help="folder holding archimate3_Diagram.xsd to validate against")
    ap.add_argument("--out", help="output folder (default: <folder>/dist)")
    args = ap.parse_args()

    project = load(args.folder)
    errors = check(project)
    for line in errors:
        print("error:", line)
    if errors:
        return 1
    out = Path(args.out or Path(args.folder) / "dist")
    write_page(project, export(project, out, args.xsd), out)
    write_report(project, out)
    (out / "model.json").unlink()  # already embedded in the page
    return 0


if __name__ == "__main__":
    sys.exit(main())
