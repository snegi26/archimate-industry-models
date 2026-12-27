"""Build the page that compares the industry models.

Usage: python compare/build.py   (tools/build_site.py also runs it)

Reads the published exchange files in docs/ and the judgements in content.py, and writes docs/compare/index.html.
It stops if content.py names an element that a model no longer has, or a thread step the model does not support.
"""
import re
import sys
import xml.etree.ElementTree as ET
from dataclasses import dataclass
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(Path(__file__).resolve().parent), str(ROOT / "framework")]

from archikit.export import LAYER  # noqa: E402
from content import CONCLUSIONS, MODELS, PATTERNS, PHASES, QUESTIONS, THREAD, VENDORS  # noqa: E402

NS = {"a": "http://www.opengroup.org/xsd/archimate/3.0/"}
XSI_TYPE = "{http://www.w3.org/2001/XMLSchema-instance}type"
PHASE_LIST = re.compile(r"Phases? ([A-H]\b(?:(?:, and |, | and | to )[A-H]\b)*)")
VIEWS_SHOWN = 4  # further views of a phase fold away


@dataclass
class Model:
    key: str
    label: str
    kind: str
    url: str
    elements: dict   # key -> (type, name, documentation, {property: value})
    links: set       # unordered pairs of related element keys
    relations: int
    views: list      # (key, name, phase letters)
    view_of: dict    # element key -> first view that shows it
    shown: dict      # view key -> element keys on it

    def count(self, selector):
        """Count elements by key prefix ("adr_") or by ArchiMate type ("Driver").

        Programmes and stages are work packages too, so only the ones with a business case count as "WorkPackage".
        """
        if selector == "WorkPackage":
            return sum("Recommendation" in e[3] for e in self.elements.values())
        if selector.endswith("_"):
            return sum(k.startswith(selector) for k in self.elements)
        return sum(e[0] == selector for e in self.elements.values())

    def decisions(self):
        return [k for k in self.elements if k.startswith("adr_")]

    def total(self, name):
        """Sum a work-package figure such as "Investment"; return (currency, amount)."""
        amount, currency = 0.0, ""
        for _type, _name, _doc, props in self.elements.values():
            for prop, value in props.items():
                if found := re.fullmatch(rf"{name} \((\w+) m\)", prop):
                    currency, amount = found[1], amount + float(value)
        return currency, amount


def phases_of(text):
    """Phase letters in a view's "TOGAF ADM phase" property, for example "Phases A to C" -> {A, B, C}."""
    found = set()
    for run in PHASE_LIST.findall(text):
        for start, end in re.findall(r"([A-H]) to ([A-H])", run):
            found |= {chr(c) for c in range(ord(start), ord(end) + 1)}
        found |= set(re.findall(r"[A-H]", run))
    if "Preliminary" in text:
        found.add("P")
    if "Requirements Management" in text:
        found.add("RM")
    return found


def read_model(key):
    label, kind, filename, url = MODELS[key]
    root = ET.parse(ROOT / "docs" / filename).getroot()
    names = {d.get("identifier"): d.findtext("a:name", namespaces=NS)
             for d in root.iterfind("a:propertyDefinitions/a:propertyDefinition", NS)}

    def properties(node):
        return {names[p.get("propertyDefinitionRef")]: p.findtext("a:value", namespaces=NS)
                for p in node.iterfind("a:properties/a:property", NS)}

    def short(ref):
        return ref.removeprefix("id-")

    elements = {short(e.get("identifier")): (e.get(XSI_TYPE), e.findtext("a:name", namespaces=NS),
                                             e.findtext("a:documentation", "", NS), properties(e))
                for e in root.iterfind("a:elements/a:element", NS)}
    relations = root.findall("a:relationships/a:relationship", NS)
    links = {frozenset((short(r.get("source")), short(r.get("target")))) for r in relations}
    views, view_of, shown = [], {}, {}
    for view in root.iterfind(".//a:view", NS):
        view_key = view.get("identifier").removeprefix("id-view-")
        name = view.findtext("a:name", namespaces=NS)
        phases = phases_of(properties(view)["TOGAF ADM phase"])
        if not phases:
            raise SystemExit(f"{label}: view {view_key} names no ADM phase")
        views.append((view_key, name, phases))
        shown[view_key] = {short(node.get("elementRef")) for node in view.iter(f"{{{NS['a']}}}node")
                           if node.get("elementRef")}
        for element in shown[view_key]:
            view_of.setdefault(element, view_key)
    return Model(key, label, kind, url, elements, links, len(relations), views, view_of, shown)


def check(models):
    """Return the errors that would make the page say something its models do not."""
    errors = []
    used = [(k, key) for _t, _p, cells in PATTERNS + VENDORS for k, (_text, keys) in cells.items() for key in keys]
    used += [(k, key) for _q, _n, cells in QUESTIONS for k, keys in cells.items() for key in keys]
    used += [(k, key) for _s, cells in THREAD for k, keys in cells.items() for key in keys]
    errors += [f"{models[k].label} has no element {key}" for k, key in used if key not in models[k].elements]
    for k, model in models.items():
        steps = [key for _s, cells in THREAD for key in cells[k]]
        errors += [f"{model.label}: {key} is not related to an earlier step of the thread"
                   for i, key in enumerate(steps)
                   if i and not any(frozenset((key, before)) in model.links for before in steps[:i])]
        placed = [key for _q, _n, cells in QUESTIONS for key in cells[k]]
        errors += [f"{model.label}: {key} answers two questions" for key in sorted(set(placed)) if placed.count(key) > 1]
    return errors


# ---------- HTML ----------

def chip(model, key):
    etype, name, doc, _props = model.elements[key]
    spaced = re.sub(r"(?<=[a-z])(?=[A-Z])", " ", etype)
    layer = "Migration" if etype in ("Plateau", "Gap") else LAYER[etype].split()[0]
    return (f'<a class="chip L-{layer}" href="{model.url}#{model.view_of[key]}" '
            f'title="{escape(f"{spaced}: {doc}")}">{escape(name)}</a>')


def chips(model, keys):
    return f'<div class="chips">{"".join(chip(model, key) for key in keys)}</div>'


def table(name, first, rows, models):
    """A row-header table with one column per model; phones stack each row, labelled by data-l."""
    head = "".join(f'<th scope="col">{escape(m.label)}<small>{escape(m.kind)}</small></th>' for m in models.values())
    body = "".join(
        f'<tr><th scope="row">{header}</th>'
        + "".join(f'<td data-l="{escape(models[k].label)}">{cells[k]}</td>' for k in models) + "</tr>"
        for header, cells in rows)
    return (f'<table class="{name}"><thead><tr><th scope="col">{first}</th>{head}</tr></thead>'
            f"<tbody>{body}</tbody></table>")


def heading(title, note):
    return f"<b>{escape(title)}</b><p>{escape(note)}</p>"


def none(text):
    return f'<p class="none">{text}</p>'


def thread_table(models):
    rows = [(f"<b>{escape(step)}</b>", {k: chips(m, cells[k]) for k, m in models.items()}) for step, cells in THREAD]
    return table("thread", "Step", rows, models)


def phase_cell(model, letters, figures):
    views = [f'<li><a href="{model.url}#{key}">{escape(name)}</a></li>'
             for key, name, phases in model.views if phases & set(letters)]
    counts = [(model.count(selector), label) for label, selector in figures]
    line = " · ".join(f"<b>{n}</b> {label}" for n, label in counts if n)
    out = f'<p class="figs">{line}</p>' if line else ""
    if not views:
        return out + none("No view of this phase yet")
    out += f"<ul>{''.join(views[:VIEWS_SHOWN])}</ul>"
    if rest := views[VIEWS_SHOWN:]:
        out += f"<details><summary>{len(rest)} more</summary><ul>{''.join(rest)}</ul></details>"
    return out


def phase_table(models):
    rows = [(heading(title, note), {k: phase_cell(m, letters, figures) for k, m in models.items()})
            for letters, title, note, figures in PHASES]
    return table("phases", "ADM phase", rows, models)


def explained_table(name, first, entries, models):
    """Rows of (title, note, {model: (text, element keys)}), the shape of PATTERNS and VENDORS."""
    def cell(model, text, keys):
        return f"<p>{escape(text)}</p>" + (chips(model, keys) if keys else "")

    rows = [(heading(title, note), {k: cell(m, *cells[k]) for k, m in models.items()})
            for title, note, cells in entries]
    return table(name, first, rows, models)


def status(text):
    """The first word of a status; the airline adds dates and references after it."""
    return text.split()[0]


def decision(model, key):
    # Link to the decision register that shows it; the bank has one register per topic.
    registers = [view for view, *_ in model.views if view.endswith("decisions") and key in model.shown[view]]
    view = (registers or [model.view_of[key]])[0]
    _type, name, _doc, props = model.elements[key]
    number, title = name.split(" ", 1)
    word = status(props["Status"])
    return (f'<li><b>{escape(props["Selected option"])}</b><a href="{model.url}#{view}">{number}</a> '
            f'{escape(title)}<small><span class="st {word.lower()}">{word}</span> {escape(props["Owner"])}</small></li>')


def decision_table(models):
    groups = list(QUESTIONS)
    placed = {k: {key for _q, _n, cells in QUESTIONS for key in cells[k]} for k in models}
    new = {k: [key for key in m.decisions() if key not in placed[k]] for k, m in models.items()}
    if any(new.values()):
        print("note: decisions not yet placed under a question:", {k: v for k, v in new.items() if v})
        groups.append(("Recently added", "Decisions not yet compared across the models.", new))
    rows = [(heading(question, note),
             {k: f'<ul>{"".join(decision(m, key) for key in cells[k])}</ul>' if cells[k]
              else none("No decision recorded") for k, m in models.items()})
            for question, note, cells in groups]
    return table("decisions", "Question", rows, models)


def scale_table(models):
    def statuses(m):
        words = [status(m.elements[key][3]["Status"]) for key in m.decisions()]
        return ", ".join(f"{words.count(w)} {w.lower()}" for w in dict.fromkeys(sorted(words)))

    def money(m, name):
        currency, amount = m.total(name)
        return f"{'minus ' if amount < 0 else ''}{currency} {abs(amount):.1f}m"

    rows = [
        ("Elements", lambda m: f"{len(m.elements):,}"),
        ("Relationships", lambda m: f"{m.relations:,}"),
        ("Views", lambda m: str(len(m.views))),
        ("Decisions", lambda m: f"{len(m.decisions())} ({statuses(m)})"),
        ("Sample investment", lambda m: money(m, "Investment")),
        ("Sample benefit a year", lambda m: money(m, "Expected annual benefit")),
        ("Sample running cost a year", lambda m: money(m, "Annual running cost")),
        ("Sample net present value, ten years", lambda m: money(m, "Net present value")),
    ]
    return table("scale", "Measure", [(f"<b>{label}</b>", {k: value(m) for k, m in models.items()})
                                      for label, value in rows], models)


def conclusions():
    return "".join(f"<div><h3>{escape(title)}</h3><ul>{''.join(f'<li>{escape(x)}</li>' for x in items)}</ul></div>"
                   for title, items in CONCLUSIONS)


def main():
    models = {key: read_model(key) for key in MODELS}
    if errors := check(models):
        for line in errors:
            print("error:", line, "(edit compare/content.py)")
        return 1
    parts = {
        "MODELS": "".join(f'<a href="{m.url}">{escape(m.label)}</a>' for m in models.values()),
        "THREAD": thread_table(models), "PHASES": phase_table(models), "PATTERNS": explained_table("patterns", "Pattern", PATTERNS, models),
        "VENDORS": explained_table("vendors", "Aspect", VENDORS, models),
        "DECISIONS": decision_table(models), "SCALE": scale_table(models), "CONCLUSIONS": conclusions(),
    }
    page = Path(__file__).with_name("page_template.html").read_text(encoding="utf-8")
    for name, value in parts.items():
        page = page.replace(f"[[{name}]]", value)
    target = ROOT / "docs" / "compare" / "index.html"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(page, encoding="utf-8")
    print("wrote", target.relative_to(ROOT))
    return 0


if __name__ == "__main__":
    sys.exit(main())
