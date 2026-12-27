"""Settings for the Larkwater Bank model."""

IDENTIFIER = "id-larkwater-bank-model"
NAME = "Larkwater Bank: ArchiMate 3.2 first slice"
FILENAME = "larkwater-bank-archimate.xml"
DOCUMENTATION = (
    "A fictional Canadian bank. This first slice follows one value stream, application to funded loan, from driver "
    "to technology for an unsecured personal loan. Service boundaries follow BIAN service domains, and views are "
    "mapped to TOGAF ADM phases. Financial figures are sample values in CAD."
)

SEGMENTS = ["strategy", "customer", "lending", "risk", "payments", "technology", "governance"]

# Property names in this list keep their exchange-file IDs between versions. Append only.
PINNED_PROPS = [
    "Maturity (current)", "Maturity (target)", "Investment focus", "Classification", "Data owner", "Retention",
    "Investment (CAD m)", "Expected annual benefit (CAD m)", "Recommendation",
    "Status", "Domain", "Owner", "Review", "Selected option", "Priority", "Source", "Building block",
    "Purpose (custom viewpoint)", "TOGAF ADM phase", "Stakeholders", "Concerns", "BIAN evidence",
]

PAGE = {
    "title": "Larkwater Bank in ArchiMate",
    "description": "An ArchiMate 3.2 model of a fictional Canadian bank, from loan application to funded loan.",
    "heading": "A bank loan, from application to funds, in ArchiMate 3.2",
    "lede": (
        "Larkwater Bank is a fictional Canadian bank that wants to decide personal loans in minutes and fund them the "
        "same day, while replacing its core and proving every credit decision."
    ),
    "cards": [
        ("The problem", "Applications are re-keyed, the core posts overnight, and credit decisions are hard to reproduce."),
        ("The approach", "One value stream, traced from driver to cloud region. Services follow BIAN service domains."),
        ("The tension", "Speed against proof: every automated decision must be explainable, capped and replayable."),
        ("The outcome", "Four work packages and three plateaus, CAD 32m for CAD 12.4m a year in sample benefits."),
    ],
    "note": "Larkwater Bank is fictional. Figures, targets and retention periods are sample values, not legal advice.",
    "footer": (
        "Fictional sample content. ArchiMate and TOGAF are standards of The Open Group. BIAN is the Banking Industry "
        "Architecture Network. This project is not affiliated with or endorsed by either."
    ),
    "currency": "CAD m",
    "chain": [
        ("drv_core", "shows as"), ("as_batch", "shapes"), ("g_fast", "realised by"), ("o_sameday", "needs"),
        ("rq_instant", "met by"), ("ac_payhub", "served by"), ("ts_run", "from"), ("n_k8s", "in"), ("n_region_a", ""),
    ],
    "related": [
        ("SkyArc Airways", "https://snegi26.github.io/skyarc-archimate-airline/"),
        ("Valmere Defence Force", "https://snegi26.github.io/skyarc-archimate-airline/defense/"),
    ],
    "sources": [
        ("BIAN Service Landscape 14.0 release notes (February 2026)",
         "https://bian.org/wp-content/uploads/2026/02/BIAN-v14.0-Release-Notes-v1.0_-Final-Version.pdf"),
        ("BIAN Service Landscape 10.0, value chain view", "https://bian.org/servicelandscape-10-0-0/views/view_51974.html"),
        ("OSFI Guideline E-23, Model Risk Management (2027)",
         "https://www.osfi-bsif.gc.ca/en/guidance/guidance-library/guideline-e-23-model-risk-management-2027"),
        ("OSFI Guideline E-21 backgrounder",
         "https://www.osfi-bsif.gc.ca/en/news/backgrounder-guideline-e-21-operational-risk-resilience"),
        ("OSFI Guideline B-13, summary by Torys",
         "https://www.torys.com/en/our-latest-thinking/publications/2024/03/osfis-guidance-on-technology-and-cyber-risk-management"),
        ("FINTRAC: when to verify identity, financial entities",
         "https://fintrac-canafe.canada.ca/guidance-directives/client-clientele/client/fin-eng"),
        ("Financial Consumer Protection Framework Regulations (SOR/2021-181)",
         "https://laws-lois.justice.gc.ca/eng/regulations/SOR-2021-181/FullText.html"),
        ("Criminal Interest Rate Regulations (SOR/2024-114)",
         "https://gazette.gc.ca/rp-pr/p2/2024/2024-06-19/html/sor-dors114-eng.html"),
        ("Quebec Law 25, section 12.1, explained", "https://secureprivacy.ai/blog/quebec-law-25-automated-decision-making"),
        ("Draft Consumer-Driven Banking Regulations, summary by DLA Piper",
         "https://www.dlapiper.com/en-ie/insights/publications/2026/08/preparing-for-open-banking-key-takeaways-from-canadas-draft-consumer-driven-banking-regulations"),
        ("Real-Time Rail launch, PaymentsJournal", "https://www.paymentsjournal.com/canadas-real-time-payments-system-goes-live/"),
    ],
}
