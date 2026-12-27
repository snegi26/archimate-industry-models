"""Assemble the showcase page: inject out/model.json and the business case into page_template.html."""
import json
import shutil
from pathlib import Path

from business_case import CASE

out = Path("out")
site = out / "site"
site.mkdir(parents=True, exist_ok=True)
data = (out / "model.json").read_text().replace("</", "<\\/")
kit = Path("../framework/archikit")
html = Path("page_template.html").read_text().replace("/*CASE_JS*/", (kit / "business_case.js").read_text())
html = html.replace("/*MATURITY_JS*/", (kit / "maturity.js").read_text())
html = html.replace("/*CASE_JSON*/", json.dumps(CASE.page_data())).replace("[[CASE_HEADLINE]]", CASE.headline())
html = html.replace("/*MODEL_JSON*/", data)
(site / "index.html").write_text(html)
shutil.copy(out / "skyarc-airways-archimate.xml", site / "skyarc-airways-archimate.xml")
print("wrote", site / "index.html", len(html), "bytes")
