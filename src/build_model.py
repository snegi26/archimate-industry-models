"""Build the SkyArc Airways ArchiMate model.

Outputs:
  out/skyarc-airways-archimate.xml  Open Group ArchiMate Model Exchange File Format 3.1
                                    (import into Archi: File > Import > Open Exchange XML Model)
  out/model.json                    Data for the showcase page

Usage: python3 build_model.py [--xsd DIR]   (validates against the XSDs in DIR if given)
"""
import argparse
import json
from pathlib import Path

from lxml import etree

from model import DOMAIN_OF, DOMAINS, ELEMENTS, PROPERTIES, RELATIONSHIPS
from views import VIEWS

NS = "http://www.opengroup.org/xsd/archimate/3.0/"
XSI = "http://www.w3.org/2001/XMLSchema-instance"
XML_LANG = "{http://www.w3.org/XML/1998/namespace}lang"

LAYER_OF = {
    "Strategy": ["Resource", "Capability", "ValueStream", "CourseOfAction"],
    "Business": ["BusinessActor", "BusinessRole", "BusinessCollaboration", "BusinessInterface",
                 "BusinessProcess", "BusinessFunction", "BusinessInteraction", "BusinessEvent",
                 "BusinessService", "BusinessObject", "Contract", "Representation", "Product"],
    "Application": ["ApplicationComponent", "ApplicationCollaboration", "ApplicationInterface",
                    "ApplicationFunction", "ApplicationInteraction", "ApplicationProcess",
                    "ApplicationEvent", "ApplicationService", "DataObject"],
    "Technology": ["Node", "Device", "SystemSoftware", "TechnologyCollaboration", "TechnologyInterface",
                   "Path", "CommunicationNetwork", "TechnologyFunction", "TechnologyProcess",
                   "TechnologyInteraction", "TechnologyEvent", "TechnologyService", "Artifact"],
    "Physical": ["Equipment", "Facility", "DistributionNetwork", "Material"],
    "Motivation": ["Stakeholder", "Driver", "Assessment", "Goal", "Outcome", "Principle",
                   "Requirement", "Constraint", "Meaning", "Value"],
    "Implementation & Migration": ["WorkPackage", "Deliverable", "ImplementationEvent", "Plateau", "Gap"],
    "Other": ["Grouping", "Location", "AndJunction", "OrJunction"],
}
LAYER = {t: layer for layer, types in LAYER_OF.items() for t in types}

# Archi's default fill colours per layer
FILL = {
    "Strategy": (245, 222, 170), "Business": (255, 255, 181), "Application": (181, 255, 255),
    "Technology": (201, 231, 183), "Physical": (201, 231, 183), "Motivation": (204, 204, 255),
    "Implementation & Migration": (255, 224, 224), "Other": (255, 255, 255),
}
MIGRATION_FILL = (224, 255, 224)  # Plateau and Gap
HEAT = {"Transform": (240, 168, 104), "Improve": (245, 208, 138), "Sustain": (250, 235, 203)}
PARENT_CAP_FILL = (255, 247, 230)
NESTING_TYPES = {"Composition", "Aggregation", "Assignment", "Realization", "Specialization"}
VIEW_HIDE = {"roadmap": {"Serving", "Flow", "Access", "Aggregation"}, "technology": {"Flow"}}


def eid(key):
    return f"id-{key}"


def fill_for(key):
    etype = ELEMENTS[key][0]
    if etype in ("Plateau", "Gap"):
        return MIGRATION_FILL
    if "Investment focus" in PROPERTIES.get(key, {}):
        return HEAT[PROPERTIES[key]["Investment focus"]]
    if etype == "Capability":
        return PARENT_CAP_FILL
    return FILL[LAYER[etype]]


def text(parent, tag, value, lang=True):
    node = etree.SubElement(parent, f"{{{NS}}}{tag}")
    if lang:
        node.set(XML_LANG, "en")
    node.text = value
    return node


def rgb(parent, tag, colour):
    node = etree.SubElement(parent, f"{{{NS}}}{tag}")
    node.set("r", str(colour[0]))
    node.set("g", str(colour[1]))
    node.set("b", str(colour[2]))


def relationship_ids():
    ids = {i: r[3]["id"] for i, r in enumerate(RELATIONSHIPS)}
    dupes = {v for v in ids.values() if list(ids.values()).count(v) > 1}
    if dupes:
        raise SystemExit(f"Duplicate relationship IDs: {sorted(dupes)}")
    return ids


def flatten(nodes, depth=0):
    """Yield (element key, x, y, w, h, parent index, depth) in document order."""
    out = []

    def walk(items, parent_index, level):
        for key, x, y, w, h, children in items:
            out.append([key, x, y, w, h, parent_index, level])
            walk(children, len(out) - 1, level + 1)

    walk(nodes, None, depth)
    return out


def ancestors(flat, i):
    p = flat[i][5]
    while p is not None:
        yield p
        p = flat[p][5]


def view_connections(view, flat):
    """Pick the relationships to draw on a view, skipping those shown by nesting."""
    hidden = VIEW_HIDE.get(view["key"], set())
    by_key = {}
    for i, node in enumerate(flat):
        by_key.setdefault(node[0], []).append(i)
    conns = []
    for r_index, (src, rtype, tgt, _opts) in enumerate(RELATIONSHIPS):
        if _opts.get("retired") or rtype in hidden or src not in by_key or tgt not in by_key:
            continue
        pairs = [(a, b) for a in by_key[src] for b in by_key[tgt] if a != b]
        nested = any(a in ancestors(flat, b) or b in ancestors(flat, a) for a, b in pairs)
        if nested and rtype in NESTING_TYPES:
            continue
        same_parent = [(a, b) for a, b in pairs if flat[a][5] == flat[b][5]]
        for a, b in (same_parent or pairs[:1]):
            conns.append((r_index, a, b))
    return conns


ORG_FOLDERS = [
    ("Strategy", {"Strategy"}), ("Business", {"Business"}), ("Application", {"Application"}),
    ("Technology & Physical", {"Technology", "Physical"}), ("Motivation", {"Motivation"}),
    ("Implementation & Migration", {"Implementation & Migration"}), ("Other", {"Other"}),
]
PINNED_PROPS = [
    "Maturity (current)", "Maturity (target)", "Investment focus", "Sourcing (v6)", "Classification", "Data owner",
    "Retention", "Investment (EUR m)", "Expected annual benefit (EUR m)", "Recommendation", "Status", "Domain",
    "Owner", "Review", "Selected option", "Work packages", "v6 impact", "Owner (v6)",
    "Rationale", "Implications", "Purpose (custom viewpoint)", "TOGAF ADM phase", "Stakeholders", "Concerns",
    "Priority", "Source", "Building block",
]
VIEW_PROPS = ["Purpose (custom viewpoint)", "TOGAF ADM phase", "Stakeholders", "Concerns"]


def build_xml(rel_ids):
    nsmap = {None: NS, "xsi": XSI}
    model = etree.Element(f"{{{NS}}}model", nsmap=nsmap)
    model.set("identifier", "id-skyarc-airways-model")
    model.set(f"{{{XSI}}}schemaLocation",
              f"{NS} http://www.opengroup.org/xsd/archimate/3.1/archimate3_Diagram.xsd")
    text(model, "name", "SkyArc Airways: ArchiMate 3.2 enterprise model")
    text(model, "documentation",
         "A fictional Class 1 North American and transatlantic network airline modelled across every ArchiMate layer: motivation, "
         "strategy, business, application, technology, physical and implementation & migration. "
         "Built to show ArchiMate in the airline domain, aligned to the TOGAF ADM phases. "
         "Content is partitioned into twelve domain segments (see the organizations folders). "
         "Financial figures are in EUR, the group reporting currency.")

    # Property definition IDs are pinned (PINNED_PROPS order) so they stay stable between versions.
    prop_names = list(PINNED_PROPS)
    prop_names += [n for n in dict.fromkeys(name for props in PROPERTIES.values() for name in props) if n not in prop_names]
    prop_names += [n for n in VIEW_PROPS if n not in prop_names]
    prop_ids = {n: f"propid-{i + 1}" for i, n in enumerate(prop_names)}

    elements = etree.SubElement(model, f"{{{NS}}}elements")
    for key, (etype, name, doc) in ELEMENTS.items():
        el = etree.SubElement(elements, f"{{{NS}}}element")
        el.set("identifier", eid(key))
        el.set(f"{{{XSI}}}type", etype)
        text(el, "name", name)
        text(el, "documentation", doc)
        props = dict(PROPERTIES.get(key, {}))
        if props:
            pe = etree.SubElement(el, f"{{{NS}}}properties")
            for pname, value in props.items():
                p = etree.SubElement(pe, f"{{{NS}}}property")
                p.set("propertyDefinitionRef", prop_ids[pname])
                text(p, "value", value)

    rels = etree.SubElement(model, f"{{{NS}}}relationships")
    for i, (src, rtype, tgt, opts) in enumerate(RELATIONSHIPS):
        if opts.get("retired"):
            continue
        r = etree.SubElement(rels, f"{{{NS}}}relationship")
        r.set("identifier", rel_ids[i])
        r.set("source", eid(src))
        r.set("target", eid(tgt))
        r.set(f"{{{XSI}}}type", rtype)
        if rtype == "Access":
            r.set("accessType", opts.get("access", "Access"))
        if rtype == "Influence" and "influence" in opts:
            r.set("modifier", opts["influence"])
        if opts.get("name"):
            text(r, "name", opts["name"])

    # Organisations: Archi-style layer folders, each split into the domain segments.
    def folder(parent, label):
        it = etree.SubElement(parent, f"{{{NS}}}item")
        text(it, "label", label)
        return it

    orgs = etree.SubElement(model, f"{{{NS}}}organizations")
    for top, layers in ORG_FOLDERS:
        top_it = folder(orgs, top)
        for dkey, (dlabel, _desc) in DOMAINS.items():
            keys = [k for k in ELEMENTS if DOMAIN_OF[k] == dkey and LAYER[ELEMENTS[k][0]] in layers]
            if keys:
                d_it = folder(top_it, dlabel)
                for k in keys:
                    etree.SubElement(d_it, f"{{{NS}}}item").set("identifierRef", eid(k))
    rel_top = folder(orgs, "Relations")
    for dkey, (dlabel, _desc) in DOMAINS.items():
        idx = [i for i, r in enumerate(RELATIONSHIPS) if DOMAIN_OF[r[0]] == dkey and not r[3].get("retired")]
        if idx:
            d_it = folder(rel_top, dlabel)
            for i in idx:
                etree.SubElement(d_it, f"{{{NS}}}item").set("identifierRef", rel_ids[i])
    view_top = folder(orgs, "Views")
    for dkey, (dlabel, _desc) in DOMAINS.items():
        vs = [v for v in VIEWS if v.get("domain") == dkey]
        if vs:
            d_it = folder(view_top, dlabel)
            for v in vs:
                etree.SubElement(d_it, f"{{{NS}}}item").set("identifierRef", f"id-view-{v['key']}")

    pdefs = etree.SubElement(model, f"{{{NS}}}propertyDefinitions")
    for pname in prop_names:
        pd = etree.SubElement(pdefs, f"{{{NS}}}propertyDefinition")
        pd.set("identifier", prop_ids[pname])
        pd.set("type", "string")
        text(pd, "name", pname)

    views_el = etree.SubElement(model, f"{{{NS}}}views")
    diagrams = etree.SubElement(views_el, f"{{{NS}}}diagrams")
    page_views = []
    for v in VIEWS:
        flat = flatten(v["nodes"])
        node_ids = [f"id-node-{v['key']}-{i + 1:03d}" for i in range(len(flat))]
        vel = etree.SubElement(diagrams, f"{{{NS}}}view")
        vel.set("identifier", f"id-view-{v['key']}")
        vel.set(f"{{{XSI}}}type", "Diagram")
        if v.get("std_viewpoint"):
            vel.set("viewpoint", v["std_viewpoint"])
        text(vel, "name", v["name"])
        text(vel, "documentation", f"{v['viewpoint']}. TOGAF ADM: {v['adm']}. {v['blurb']}")
        vprops = {"Purpose (custom viewpoint)": v["viewpoint"], "TOGAF ADM phase": v["adm"],
                  "Stakeholders": v.get("stakeholders", ""), "Concerns": v.get("concerns", "")}
        pe = etree.SubElement(vel, f"{{{NS}}}properties")
        for pname, value in vprops.items():
            p = etree.SubElement(pe, f"{{{NS}}}property")
            p.set("propertyDefinitionRef", prop_ids[pname])
            text(p, "value", value)

        xml_nodes = {}
        for i, (key, x, y, w, h, parent, _depth) in enumerate(flat):
            host = vel if parent is None else xml_nodes[parent]
            n = etree.SubElement(host, f"{{{NS}}}node")
            n.set("identifier", node_ids[i])
            n.set("elementRef", eid(key))
            n.set(f"{{{XSI}}}type", "Element")
            for attr, val in (("x", x), ("y", y), ("w", w), ("h", h)):
                n.set(attr, str(val))
            style = etree.SubElement(n, f"{{{NS}}}style")
            rgb(style, "lineColor", (92, 92, 92))
            if ELEMENTS[key][0] != "Grouping":
                rgb(style, "fillColor", fill_for(key))
            xml_nodes[i] = n

        conns = view_connections(v, flat)
        for c_index, (r_index, a, b) in enumerate(conns):
            c = etree.SubElement(vel, f"{{{NS}}}connection")
            c.set("identifier", f"id-conn-{v['key']}-{c_index + 1:03d}")
            c.set("relationshipRef", rel_ids[r_index])
            c.set(f"{{{XSI}}}type", "Relationship")
            c.set("source", node_ids[a])
            c.set("target", node_ids[b])

        page_views.append({
            "key": v["key"], "tab": v["tab"], "name": v["name"], "viewpoint": v["viewpoint"], "adm": v["adm"],
            "std": v.get("std_viewpoint", ""), "stk": v.get("stakeholders", ""), "con": v.get("concerns", ""),
            "blurb": v["blurb"], "w": v["w"], "h": v["h"],
            "nodes": [{"el": k, "x": x, "y": y, "w": w, "h": h, "p": p, "d": d}
                      for k, x, y, w, h, p, d in flat],
            "conns": [{"r": r, "s": a, "t": b} for r, a, b in conns],
        })
    return model, page_views


def gap_matrix():
    """TOGAF gap analysis per plateau transition, derived from what each plateau aggregates or composes."""
    live = [r for r in RELATIONSHIPS if not r[3].get("retired")]
    content = {}
    for s, rt, t, _ in live:
        if ELEMENTS[s][0] == "Plateau" and rt in ("Aggregation", "Composition") and ELEMENTS[t][0] != "Plateau":
            content.setdefault(s, []).append(t)
    # A gap is closed by the latest plateau it is associated with (rank = longest triggering path).
    steps = [(s, t) for s, rt, t, _ in live if rt == "Triggering" and ELEMENTS[s][0] == ELEMENTS[t][0] == "Plateau"]
    rank = {k: 0 for k, v in ELEMENTS.items() if v[0] == "Plateau"}
    for _ in rank:
        for s, t in steps:
            rank[t] = max(rank[t], rank[s] + 1)
    closes = {}
    for g, _, p, _ in live:
        if ELEMENTS[g][0] == "Gap" and p in rank and rank[p] >= rank.get(closes.get(g), -1):
            closes[g] = p
    out = []
    for s, rt, t, _ in live:
        if rt == "Triggering" and ELEMENTS[s][0] == "Plateau" and ELEMENTS[t][0] == "Plateau":
            a, b = content.get(s, []), content.get(t, [])
            gaps = sorted(g for g, p in closes.items() if p == t)
            out.append({"from": s, "to": t, "kept": [k for k in a if k in b], "added": [k for k in b if k not in a],
                        "removed": [k for k in a if k not in b], "gaps": gaps})
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--xsd", help="Folder holding archimate3_Diagram.xsd to validate against")
    ap.add_argument("--out", default="out")
    args = ap.parse_args()

    out = Path(args.out)
    out.mkdir(exist_ok=True)
    rel_ids = relationship_ids()
    model, page_views = build_xml(rel_ids)
    tree = etree.ElementTree(model)
    xml_path = out / "skyarc-airways-archimate.xml"
    tree.write(str(xml_path), xml_declaration=True, encoding="UTF-8", pretty_print=True)

    if args.xsd:
        schema = etree.XMLSchema(etree.parse(str(Path(args.xsd) / "archimate3_Diagram.xsd")))
        doc = etree.parse(str(xml_path))
        if not schema.validate(doc):
            for err in schema.error_log:
                print(f"line {err.line}: {err.message}")
            raise SystemExit("Schema validation failed")
        print("Valid against the ArchiMate exchange format schema")

    data = {
        "elements": {k: {"t": t, "n": n, "d": d, "l": LAYER[t], "p": PROPERTIES.get(k, {})}
                     for k, (t, n, d) in ELEMENTS.items()},
        "rels": [{"id": rel_ids[i], "s": s, "t": t, "type": rt, **o}
                 for i, (s, rt, t, o) in enumerate(RELATIONSHIPS)],
        "views": page_views,
        "domains": [{"key": k, "label": lab, "desc": desc,
                     "elements": sum(1 for e in ELEMENTS if DOMAIN_OF[e] == k),
                     "rels": sum(1 for r in RELATIONSHIPS if DOMAIN_OF[r[0]] == k and not r[3].get("retired"))}
                    for k, (lab, desc) in DOMAINS.items()],
        "gaps": gap_matrix(),
    }
    (out / "model.json").write_text(json.dumps(data, separators=(",", ":")))
    live = sum(1 for r in RELATIONSHIPS if not r[3].get("retired"))
    print(f"{len(ELEMENTS)} elements, {live} relationships, {len(VIEWS)} views")
    for v in page_views:
        print(f"  {v['key']}: {len(v['nodes'])} nodes, {len(v['conns'])} connections")


if __name__ == "__main__":
    main()
