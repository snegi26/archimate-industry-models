"""Checks that need no external files: references, diagram geometry and labels.

tools/validate.py remains the authority on the schema and the ArchiMate relationship rules.
"""
from itertools import combinations

from .export import LAYER, flatten, relationship_ids

OBJECTS = {"BusinessObject", "DataObject", "Contract", "Product"}  # drawn with a header bar


def label_lines(name, width, size=13.5):
    """Lines the page needs for a label (same estimate as wrap() in page_template.html)."""
    lines, line = 0, ""
    for word in name.split(" "):
        trial = f"{line} {word}" if line else word
        if len(trial) * size * 0.6 > width and line:
            lines, line = lines + 1, word
        else:
            line = trial
    return lines + 1


def check(project):
    """Return the list of errors; empty when the model is ready to export."""
    errors = []
    relationship_ids(project)
    for key, (etype, _name, _doc) in project.elements.items():
        if etype not in LAYER:
            errors.append(f"{key}: unknown element type {etype}")
    errors += [f"business case: {k} is not a work package" for k in project.case.packages
               if project.elements.get(k, (None,))[0] != "WorkPackage"]
    for key in project.properties:
        if key not in project.elements:
            errors.append(f"properties for unknown element {key}")
    linked = set()
    for src, _rtype, tgt, opts in project.relationships:
        missing = [k for k in (src, tgt) if k not in project.elements]
        if missing:
            errors.append(f"{opts['id']}: unknown element {', '.join(missing)}")
            continue
        linked |= {src, tgt}
    errors += [f"{k}: has no relationship" for k in project.elements if k not in linked]

    placed = set()
    for view in project.views:
        name = view["key"]
        if view["domain"] not in project.segments:
            errors.append(f"{name}: unknown segment {view['domain']}")
        flat = flatten(view["nodes"])
        parents = {n[5] for n in flat}
        for i, (key, x, y, w, h, parent, _depth) in enumerate(flat):
            if key not in project.elements:
                errors.append(f"{name}: unknown element {key}")
                continue
            placed.add(key)
            px, py, pw, ph = (0, 0, view["w"], view["h"]) if parent is None else flat[parent][1:5]
            if x < px or y < py or x + w > px + pw or y + h > py + ph:
                errors.append(f"{name}: {key} sticks out of its container")
            etype, label, _doc = project.elements[key]
            if i in parents or etype == "Grouping":
                fits = len(label) * 13 * 0.6 <= w - 44
            else:
                width = w - 34 - (14 if etype.endswith("Event") else 0)
                room = max(2, int((h - 10 - (16 if etype in OBJECTS else 0)) / (13.5 * 1.22)))
                fits = label_lines(label, width) <= room
            if not fits:
                errors.append(f"{name}: label of {key} is cut")
        for a, b in combinations(flat, 2):
            if a[5] == b[5] and a[1] < b[1] + b[3] and b[1] < a[1] + a[3] and a[2] < b[2] + b[4] and b[2] < a[2] + a[4]:
                errors.append(f"{name}: {a[0]} overlaps {b[0]}")
    errors += [f"{k}: is on no view" for k in project.elements if k not in placed]
    return errors
