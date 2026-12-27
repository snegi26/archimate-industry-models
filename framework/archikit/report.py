"""Write the business case report, which lists every assumption behind the figures."""
from pathlib import Path

METHOD_URL = "https://github.com/snegi26/archimate-industry-models/blob/main/framework/BUSINESS-CASE.md"
BENCHMARKS_URL = "https://github.com/snegi26/archimate-industry-models/blob/main/framework/BENCHMARKS.md"


def write_report(project, out):
    names = {key: _label(key, project.elements[key][1]) for key in project.case.packages}
    target = Path(out) / "business-case.md"
    target.write_text(project.case.markdown(names, METHOD_URL, BENCHMARKS_URL), encoding="utf-8")
    print("wrote", target)


def _label(key, name):
    """Give every package its number, which some models already carry in the name."""
    number = key.upper().replace("_", "")
    return name if name.startswith(number) else f"{number} {name}"
