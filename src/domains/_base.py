"""Shared helper for the domain modules."""


def R(rid, source, rtype, target, **opts):
    """One relationship: (source key, ArchiMate type, target key, options incl. its exchange ID)."""
    return (source, rtype, target, {"id": rid, **opts})
