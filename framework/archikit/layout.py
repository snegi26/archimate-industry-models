"""Diagram layout helpers.

A node is (element key, x, y, width, height, [children]) in absolute coordinates, as the
exchange format expects. Connections are never listed: the exporter draws every model
relationship whose two ends are on the view, except those already shown by nesting.
"""

W = 1200  # canvas width shared by all views


def box(key, x, y, w, h, children=None):
    return (key, x, y, w, h, children or [])


def row(keys, y, w=170, h=60, gap=20, x0=0, x1=W):
    """Centre a row of equally sized nodes between x0 and x1."""
    x = x0 + (x1 - x0 - len(keys) * w - (len(keys) - 1) * gap) // 2
    return [box(k, x + i * (w + gap), y, w, h) for i, k in enumerate(keys)]


def make_view(key, tab, name, *, viewpoint, std, adm, phases, segment, stakeholders, concerns, blurb,
              height, nodes, props=None, hide=()):
    """One view.

    std       standard ArchiMate viewpoint declared in the file ("Layered" when layers are mixed)
    viewpoint the view's purpose in words, kept as a property
    phases    ADM columns on the page: "P/A", "B", "C", "D", "E/F", "G/H", "RM"
    props     extra view properties, such as a NAF or DoDAF viewpoint
    hide      relationship types to leave off this diagram
    """
    return {"key": key, "tab": tab, "name": name, "viewpoint": viewpoint, "std_viewpoint": std, "adm": adm,
            "phases": list(phases), "domain": segment, "stakeholders": stakeholders, "concerns": concerns,
            "blurb": blurb, "w": W, "h": height, "nodes": nodes, "props": dict(props or {}), "hide": set(hide)}
