"""The model content the exporter works on, and the loader for an industry folder."""
import sys
from dataclasses import dataclass, field
from importlib import import_module
from pathlib import Path

from .business_case import BusinessCase


def R(rid, source, rtype, target, **opts):
    """One relationship: (source key, ArchiMate type, target key, options incl. its exchange ID)."""
    return (source, rtype, target, {"id": rid, **opts})


@dataclass
class Project:
    identifier: str      # model identifier in the exchange file; never change it once published
    name: str
    documentation: str
    filename: str        # name of the exchange file
    segments: dict       # segment key -> (label, description)
    segment_of: dict     # element key -> segment key
    elements: dict       # element key -> (ArchiMate type, name, documentation)
    properties: dict     # element key -> {property name: value}
    relationships: list  # (source, type, target, options incl. "id")
    views: list
    pinned_props: list = field(default_factory=list)  # fixes property-definition IDs; append only
    page: dict = field(default_factory=dict)          # text and settings for the showcase page
    case: BusinessCase | None = None

    @staticmethod
    def page_view_extras(view):
        """Optional view fields passed to the page only when a view sets them."""
        return {k: view[k] for k in ("phases", "props") if view.get(k)}


def load(folder):
    """Load an industry folder holding config.py, business_case.py, segments/ and views.py."""
    folder = Path(folder).resolve()
    sys.path.insert(0, str(folder.parent))
    config = import_module(f"{folder.name}.config")
    segments, segment_of, elements, properties, relationships = {}, {}, {}, {}, []
    for seg in config.SEGMENTS:
        module = import_module(f"{folder.name}.segments.{seg}")
        segments[seg] = (module.LABEL, module.DESCRIPTION)
        for key, element in module.ELEMENTS.items():
            if key in elements:
                raise ValueError(f"{key} is defined in both {segment_of[key]} and {seg}")
            elements[key] = element
            segment_of[key] = seg
        properties.update(module.PROPERTIES)
        relationships += module.RELATIONSHIPS
    views = import_module(f"{folder.name}.views").VIEWS
    case = import_module(f"{folder.name}.business_case").CASE
    return Project(config.IDENTIFIER, config.NAME, config.DOCUMENTATION, config.FILENAME, segments, segment_of,
                   elements, properties, relationships, views, config.PINNED_PROPS, config.PAGE, case)
