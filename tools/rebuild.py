"""Rebuild every model and published page from its Python source.

Usage: python tools/rebuild.py

Updates model/ and docs/ for the airline, industries/<name>/dist for each industry, and the industry pages
in docs/. Run it after changing a model, then commit the result: pull requests fail if these files are stale.
It does not redraw the view images or the ADR pack.
"""
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
AIRLINE_XML = "skyarc-airways-archimate.xml"


def run(*args: str, cwd: Path = ROOT) -> None:
    subprocess.run([sys.executable, *args], cwd=cwd, check=True)


def main() -> int:
    src = ROOT / "src"
    run("build_model.py", cwd=src)
    run("assemble.py", cwd=src)
    shutil.copyfile(src / "out" / AIRLINE_XML, ROOT / "model" / AIRLINE_XML)
    shutil.copyfile(src / "out" / "business-case.md", ROOT / "model" / "business-case.md")
    shutil.copytree(src / "out" / "site", ROOT / "docs", dirs_exist_ok=True)

    for config in sorted(ROOT.glob("industries/*/config.py")):
        run("framework/build.py", str(config.parent.relative_to(ROOT)))
    run("tools/build_site.py")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except subprocess.CalledProcessError as err:
        sys.exit(f"Build failed: {' '.join(err.cmd[1:])}")
