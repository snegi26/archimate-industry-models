"""Settings for one industry model. Copy this folder to industries/<name> and edit every value."""
from .business_case import CASE

IDENTIFIER = "id-starter-model"  # never change it once the model is published
NAME = "Starter: ArchiMate 3.2 model"
FILENAME = "starter-archimate.xml"
DOCUMENTATION = "A minimal thread from driver to technology. Replace it with a description of your fictional organisation."

SEGMENTS = ["core"]  # modules in segments/, in folder order

# Property names in this list keep their exchange-file IDs between versions. Append only.
PINNED_PROPS = [
    "Maturity (current)", "Maturity (target)", "Investment focus", "Classification", "Data owner", "Retention",
    "Investment (CAD m)", "Expected annual benefit (CAD m)", "Recommendation",
    "Status", "Domain", "Owner", "Review", "Selected option", "Priority", "Source", "Building block",
    "Purpose (custom viewpoint)", "TOGAF ADM phase", "Stakeholders", "Concerns",
    "Investment range (CAD m)", "Annual benefit range (CAD m)", "Annual running cost (CAD m)",
    "Net present value (CAD m)", "Net present value range (CAD m)", "Payback", "Build period",
    "Cost basis", "Running cost basis", "Benefit basis", "Not counted",
]

PAGE = {
    "title": "Starter model in ArchiMate",
    "description": "A minimal ArchiMate 3.2 model.",
    "heading": "Starter model",
    "lede": "One sentence on the fictional organisation and its problem.",
    "cards": [("The problem", "What must change."), ("The approach", "How the model answers it.")],
    "note": "Everything here is fictional.",
    "footer": "Fictional sample content. ArchiMate and TOGAF are standards of The Open Group.",
    "case": CASE.page_data(),
    "chain": [("drv_change", "drives"), ("g_faster", "needs"), ("rq_digital", "met by"), ("ac_app", "on"), ("n_cloud", "")],
    "sources": [("ArchiMate specification", "https://www.opengroup.org/archimate-forum/archimate-overview")],
}
