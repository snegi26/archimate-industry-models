"""Cargo domain.

Freight business unit: cargo sales and ONE Record logistics data.

Elements: key -> (ArchiMate type, name, documentation).
Relationships carry their exchange-format ID explicitly, so entries can be added,
moved between domains or deleted without renumbering anything.
"""
from ._base import R

LABEL = 'Cargo'
DESCRIPTION = 'Freight business unit: cargo sales and ONE Record logistics data.'

ELEMENTS = {
    'rq_onerec': ('Requirement', 'Exchange cargo data via IATA ONE Record APIs', 'Adopt IATA ONE Record linked-data standard (preferred standard from Jan 2026) across forwarders, ground handlers and customs, retiring legacy Cargo-IMP/XML.'),
    'ac_onerec': ('ApplicationComponent', 'ONE Record cargo data server', 'IATA ONE Record API server exchanging linked-data logistics objects for belly-hold cargo with forwarders and ground handlers.'),
    'do_cargo': ('DataObject', 'ONE Record logistics object', 'Digital cargo shipment, airway bill and customs status shared via IATA ONE Record.'),
}

PROPERTIES = {
    'do_cargo': {'Classification': 'Internal', 'Data owner': 'Commercial director', 'Retention': '7 years'},
    'rq_onerec': {'Priority': 'Should', 'Source': 'IATA ONE Record standard'},
    'ac_onerec': {'Building block': 'ABB'},
}

RELATIONSHIPS = [
    R('id-rel-683', 'rq_onerec', 'Realization', 'p_api'),
    R('id-rel-685', 'ac_onerec', 'Access', 'do_cargo', access='ReadWrite'),
    R('id-rel-686', 'ac_onerec', 'Realization', 'cap_cargo'),
    R('id-rel-687', 'ac_onerec', 'Realization', 'rq_onerec'),
    R('id-rel-688', 'ac_onerec', 'Flow', 'ac_lake', name='cargo logistics events'),
]
