"""Validate the SkyArc exchange file.

Checks:
  1. XML schema: the Open Group ArchiMate exchange format XSD (archimate3_Diagram.xsd).
  2. Relationship rules: every relationship is allowed by the ArchiMate 3.2 rule table
     (Archi's relationships.xml).
  3. Diagrams: every connection follows its relationship's direction, and every element
     appears on at least one view.

Usage:
    python tools/validate.py model/skyarc-airways-archimate.xml --xsd DIR --rules relationships.xml

DIR holds archimate3_Diagram.xsd and the files it includes (from the Open Group or the Archi
repository). relationships.xml comes from the Archi repository (com.archimatetool.model).
"""
import argparse
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

from lxml import etree

NS = {"a": "http://www.opengroup.org/xsd/archimate/3.0/"}
XSI_TYPE = "{http://www.w3.org/2001/XMLSchema-instance}type"
LETTER = {"Access": "a", "Composition": "c", "Flow": "f", "Aggregation": "g", "Assignment": "i", "Influence": "n",
          "Association": "o", "Realization": "r", "Specialization": "s", "Triggering": "t", "Serving": "v"}


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("model")
    ap.add_argument("--xsd", required=True, help="folder holding archimate3_Diagram.xsd")
    ap.add_argument("--rules", required=True, help="Archi relationships.xml")
    args = ap.parse_args()

    problems = 0
    doc = etree.parse(args.model)
    schema = etree.XMLSchema(etree.parse(str(Path(args.xsd) / "archimate3_Diagram.xsd")))
    if schema.validate(doc):
        print("Schema: valid")
    else:
        for err in schema.error_log:
            print(f"Schema: line {err.line}: {err.message}")
            problems += 1

    rules = {(s.get("concept"), t.get("concept")): t.get("relations")
             for s in ET.parse(args.rules).getroot() for t in s}
    root = doc.getroot()
    types = {e.get("identifier"): e.get(XSI_TYPE) for e in root.findall("a:elements/a:element", NS)}
    rels = {}
    for r in root.findall("a:relationships/a:relationship", NS):
        s, t, kind = r.get("source"), r.get("target"), r.get(XSI_TYPE)
        rels[r.get("identifier")] = (s, t)
        if LETTER[kind] not in rules.get((types[s], types[t]), ""):
            print(f"Rule: {r.get('identifier')} {types[s]} {kind} {types[t]} is not allowed")
            problems += 1
    print(f"Relationship rules: {len(rels)} checked")

    placed = set()
    views = root.findall(".//a:view", NS)
    for v in views:
        nodes = {n.get("identifier"): n.get("elementRef") for n in v.iter(f"{{{NS['a']}}}node")}
        placed.update(x for x in nodes.values() if x)
        for c in v.findall("a:connection", NS):
            if (nodes[c.get("source")], nodes[c.get("target")]) != rels[c.get("relationshipRef")]:
                print(f"Diagram: {v.findtext('a:name', namespaces=NS)}: {c.get('relationshipRef')} runs the wrong way")
                problems += 1
    for e in sorted(set(types) - placed):
        print(f"Diagram: {e} is on no view")
        problems += 1
    print(f"Diagrams: {len(views)} views checked")
    print(f"{len(types)} elements, {len(rels)} relationships, {problems} problems")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
