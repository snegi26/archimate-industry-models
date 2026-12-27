"""Core segment: one thread from driver to technology."""
from archikit import R

from ..business_case import CASE

LABEL = "Core"
DESCRIPTION = "One thread from driver to technology."

# key -> (ArchiMate type, name, documentation)
ELEMENTS = {
    "drv_change": ("Driver", "Customers expect digital service", "Why the organisation must change."),
    "g_faster": ("Goal", "Serve customers faster", "What it wants to achieve."),
    "rq_digital": ("Requirement", "Offer the service online", "What the architecture must do."),
    "cap_service": ("Capability", "Customer service", "What the organisation must be able to do."),
    "wp_1": ("WorkPackage", "WP1 Online service", "The work that delivers it."),
    "bp_serve": ("BusinessProcess", "Serve a customer", "The process customers see."),
    "as_serve": ("ApplicationService", "Online service", "What the application offers."),
    "ac_app": ("ApplicationComponent", "Service application", "The application."),
    "n_cloud": ("Node", "Cloud platform", "Where it runs."),
}

PROPERTIES = {
    "cap_service": {"Maturity (current)": "2", "Maturity (target)": "4", "Investment focus": "Transform"},
    "rq_digital": {"Priority": "Must", "Source": "Sample"},
}
# Work-package figures and recommendations come from business_case.py.
PROPERTIES.update(CASE.properties())

# A relationship belongs to the segment of its source element. IDs are explicit so they stay stable.
RELATIONSHIPS = [
    R("id-rel-001", "drv_change", "Influence", "g_faster", influence="+"),
    R("id-rel-002", "rq_digital", "Realization", "g_faster"),
    R("id-rel-003", "ac_app", "Realization", "rq_digital"),
    R("id-rel-004", "ac_app", "Realization", "cap_service"),
    R("id-rel-005", "ac_app", "Realization", "as_serve"),
    R("id-rel-006", "as_serve", "Serving", "bp_serve"),
    R("id-rel-007", "n_cloud", "Serving", "ac_app"),
    R("id-rel-008", "wp_1", "Realization", "ac_app"),
]
