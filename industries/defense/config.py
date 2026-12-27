"""Settings for the Valmere Defence Force model, a fictional and unclassified defence example."""

IDENTIFIER = "id-valmere-defence-model"  # never change it once the model is published
NAME = "Valmere Defence Force: ArchiMate 3.2 first slice"
FILENAME = "valmere-defence-archimate.xml"
DOCUMENTATION = (
    "A first slice of a fictional, unclassified defence architecture: a small force supplies its units in a disaster "
    "relief operation, works without a link and shares part of its supply picture with partner nations. One thread runs "
    "from driver to technology. Valmere is not a real country. Labels, dates and figures are samples, and only public "
    "standards are cited."
)

SEGMENTS = ["strategy", "delivery", "logistics", "readiness", "coalition", "security", "technology", "governance"]

# Property names in this list keep their exchange-file IDs between versions. Append only.
PINNED_PROPS = [
    "Maturity (current)", "Maturity (target)", "Investment focus", "Classification", "Data owner", "Retention",
    "Investment (CAD m)", "Expected annual benefit (CAD m)", "Recommendation",
    "Status", "Domain", "Owner", "Review", "Selected option", "Priority", "Source", "Building block",
    "Purpose (custom viewpoint)", "TOGAF ADM phase", "Stakeholders", "Concerns",
    "Rationale", "Implications", "Work packages", "NAF v4.1 viewpoint", "DoDAF 2.02 model",
]

PAGE = {
    "title": "Valmere Defence Force in ArchiMate",
    "description": "An interactive ArchiMate 3.2 first slice of a fictional, unclassified defence organisation: "
                   "relief supplies, disconnected working and sharing with partner nations.",
    "heading": "From mission need to fielded capability",
    "lede": "The Valmere Defence Force is a small, fictional force that supplies its units in disaster relief. This first "
            "slice follows one need, a supply picture that works without a link and can be shared with partners, from "
            "driver to technology.",
    "cards": [
        ("The problem", "Supply status is 36 hours old, partner sharing is retyped by hand, and a new system takes five "
                        "years to field."),
        ("The approach", "Each site keeps its own data and syncs later. Every record carries a label, so one guard can "
                         "release the right part to partners. Capability arrives in two increments."),
        ("Read it as a defence architect", "Each view names its closest NAF v4.1 viewpoint and DoDAF 2.02 model. "
                                           "Constraints cite public Canadian, US and NATO standards."),
    ],
    "note": "Valmere, its force and its partners are fictional. Labels, dates and figures are samples. Everything is unclassified.",
    "footer": "Fictional, unclassified sample content built from public sources. Not affiliated with or endorsed by any "
              "government, NATO or The Open Group. ArchiMate and TOGAF are standards of The Open Group.",
    "currency": "CAD m",  # must match the investment property names
    "chain": [("drv_ops", "leads to"), ("g_picture", "measured by"), ("o_fresh", "needs"), ("cap_vis", "delivered by"),
              ("ac_picture", "runs on"), ("n_nat", "")],
    "related": [
        ("SkyArc Airways", "https://snegi26.github.io/skyarc-archimate-airline/"),
        ("Larkwater Bank", "https://snegi26.github.io/skyarc-archimate-airline/bank/"),
    ],
    "sources": [
        ("NATO Architecture Framework v4.1 (March 2026)", "https://www.nato.int/content/dam/nato/webready/documents/publications-and-reports/NATO-Architecture-Framework-v4-1-en.pdf"),
        ("NATO guide to NAF with ArchiMate (June 2026)", "https://www.nato.int/content/dam/nato/webready/documents/publications-and-reports/NATO-Architecture-Framework-ArchiMate-v4-1-en.pdf"),
        ("DoDAF 2.02 models", "https://dodcio.defense.gov/Library/DoD-Architecture-Framework/dodaf20_models"),
        ("ITSP.10.033 control catalogue (Canadian Centre for Cyber Security)", "https://cyber.gc.ca/en/guidance/cyber-security-privacy-risk-management/itsp10033"),
        ("NIST SP 800-53 Rev. 5, with the Release 5.2.0 note", "https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final"),
        ("US Class Deviation 2026-O0025 Rev. 3, on CMMC Phase 2", "https://www.acq.osd.mil/dpap/dars/classdev/DFARS_RFO/Part-240/2026-O0025_Rev3_TAB_A_Deviation_Memo.pdf"),
        ("Canadian Program for Cyber Security Certification, Level 1", "https://www.canada.ca/en/public-services-procurement/news/2026/04/canadian-program-for-cyber-security-certification-level-1.html"),
        ("STANAG 4774 and 4778 in coalition networks (Isode white paper)", "https://www.isode.com/whitepaper/data-centric-security-and-federated-mission-networking/"),
    ],
}
