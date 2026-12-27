"""Copy the built industry pages into docs/, the folder GitHub Pages publishes.

Usage: python tools/build_site.py   (after building each model with framework/build.py)

industries/<name>/dist/index.html and its exchange file go to docs/<name>/. The airline page is docs/index.html.
"""
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main() -> int:
    for dist in sorted(ROOT.glob("industries/*/dist")):
        target = ROOT / "docs" / dist.parent.name
        target.mkdir(parents=True, exist_ok=True)
        for source in [dist / "index.html", *dist.glob("*.xml")]:
            shutil.copyfile(source, target / source.name)
            print("wrote", (target / source.name).relative_to(ROOT))
    return 0


if __name__ == "__main__":
    sys.exit(main())
