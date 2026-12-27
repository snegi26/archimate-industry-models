"""Build the SkyArc Airways ArchiMate model.

Outputs:
  out/skyarc-airways-archimate.xml  Open Group ArchiMate Model Exchange File Format 3.1
                                    (import into Archi: File > Import > Open Exchange XML Model)
  out/model.json                    Data for the showcase page

The exporter is shared with the other industry models; see framework/README.md.

Usage: python3 build_model.py [--xsd DIR]   (validates against the XSDs in DIR if given)
"""
import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "framework"))

from archikit import Project, export  # noqa: E402
from model import DOMAIN_OF, DOMAINS, ELEMENTS, PROPERTIES, RELATIONSHIPS  # noqa: E402
from views import VIEWS  # noqa: E402

DOCUMENTATION = (
    "A fictional Class 1 North American and transatlantic network airline modelled across every ArchiMate layer: motivation, "
    "strategy, business, application, technology, physical and implementation & migration. "
    "Built to show ArchiMate in the airline domain, aligned to the TOGAF ADM phases. "
    "Content is partitioned into thirteen domain segments (see the organizations folders). "
    "Financial figures are in EUR, the group reporting currency."
)
VIEW_HIDE = {"roadmap": {"Serving", "Flow", "Access", "Aggregation"}, "technology": {"Flow"}}
PINNED_PROPS = [
    "Maturity (current)", "Maturity (target)", "Investment focus", "Sourcing (v6)", "Classification", "Data owner",
    "Retention", "Investment (EUR m)", "Expected annual benefit (EUR m)", "Recommendation", "Status", "Domain",
    "Owner", "Review", "Selected option", "Work packages", "v6 impact", "Owner (v6)",
    "Rationale", "Implications", "Purpose (custom viewpoint)", "TOGAF ADM phase", "Stakeholders", "Concerns",
    "Priority", "Source", "Building block",
    "MITRE ATT&CK", "Likelihood", "Impact", "Inherent risk", "Residual risk", "NIST CSF 2.0 function",
    "Service level", "Data location", "Audit rights", "Exit terms",
]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--xsd", help="Folder holding archimate3_Diagram.xsd to validate against")
    ap.add_argument("--out", default="out")
    args = ap.parse_args()

    project = Project(
        identifier="id-skyarc-airways-model",
        name="SkyArc Airways: ArchiMate 3.2 enterprise model",
        documentation=DOCUMENTATION,
        filename="skyarc-airways-archimate.xml",
        segments=DOMAINS,
        segment_of=DOMAIN_OF,
        elements=ELEMENTS,
        properties=PROPERTIES,
        relationships=RELATIONSHIPS,
        views=[{**v, "hide": VIEW_HIDE.get(v["key"], set())} for v in VIEWS],
        pinned_props=PINNED_PROPS,
    )
    export(project, args.out, args.xsd)


if __name__ == "__main__":
    main()
