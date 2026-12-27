"""Build the showcase page from the exported data and the shared template."""
import html
import json
from pathlib import Path

TEMPLATE = Path(__file__).with_name("page_template.html")


def write_page(project, data, out):
    page = {**project.page, "filename": project.filename}
    payload = json.dumps({**data, "page": page}, separators=(",", ":")).replace("</", "<\\/")
    text = TEMPLATE.read_text(encoding="utf-8")
    for name in ("title", "description"):
        text = text.replace(f"[[{name}]]", html.escape(page[name], quote=True))
    target = Path(out) / "index.html"
    target.write_text(text.replace("/*MODEL_JSON*/", payload), encoding="utf-8")
    print("wrote", target)
