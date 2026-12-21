"""Assemble the showcase page: inject out/model.json into page_template.html."""
import shutil
from pathlib import Path

out = Path("out")
site = out / "site"
site.mkdir(parents=True, exist_ok=True)
data = (out / "model.json").read_text().replace("</", "<\\/")
html = Path("page_template.html").read_text().replace("/*MODEL_JSON*/", data)
(site / "index.html").write_text(html)
shutil.copy(out / "skyarc-airways-archimate.xml", site / "skyarc-airways-archimate.xml")
print("wrote", site / "index.html", len(html), "bytes")
