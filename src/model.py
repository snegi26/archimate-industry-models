"""SkyArc Airways: a fictional airline enterprise architecture model in ArchiMate 3.2.

The content lives in one module per domain segment under domains/ (TOGAF architecture
partitioning). This module merges them into the single model that build_model.py exports
as one Open Group exchange file, with a folder per domain.

To change the model, edit the domain module that owns the element. A relationship belongs
to the domain of its source element. New relationships take the next free id-rel number
(build_model.py refuses duplicates).
"""
from importlib import import_module

from domains import DOMAIN_ORDER

DOMAINS = {}        # domain key -> (label, description)
DOMAIN_OF = {}      # element key -> domain key
ELEMENTS = {}
PROPERTIES = {}
RELATIONSHIPS = []  # (source, type, target, options incl. "id")

for _d in DOMAIN_ORDER:
    _m = import_module(f"domains.{_d}")
    DOMAINS[_d] = (_m.LABEL, _m.DESCRIPTION)
    for _k, _v in _m.ELEMENTS.items():
        if _k in ELEMENTS:
            raise ValueError(f"{_k} is defined in two domains")
        ELEMENTS[_k] = _v
        DOMAIN_OF[_k] = _d
    PROPERTIES.update(_m.PROPERTIES)
    RELATIONSHIPS += _m.RELATIONSHIPS

RELATIONSHIPS.sort(key=lambda r: int(r[3]["id"].rsplit("-", 1)[1]))

from domains.governance import ADRS, ADRS_V6, ADRS_V8, ADRS_V9, V6_IMPACT, V8_IMPACT, V9_IMPACT  # noqa: E402  (used by adr_pack.py)
from domains.strategy import OUTCOME_STAGES  # noqa: E402  (used by views.py)


def next_relationship_id():
    """The next free relationship ID, for new entries in a domain module."""
    return f"id-rel-{max(int(r[3]['id'].rsplit('-', 1)[1]) for r in RELATIONSHIPS) + 1:03d}"
