"""Settings for the Valmere Defence Force model, a fictional and unclassified defence example."""
from .business_case import CASE

IDENTIFIER = "id-valmere-defence-model"  # never change it once the model is published
NAME = "Valmere Defence Force: ArchiMate 3.2 model"
FILENAME = "valmere-defence-archimate.xml"
DOCUMENTATION = (
    "A fictional, unclassified defence architecture: a small force supplies its units in a disaster "
    "relief operation, works without a link and shares part of its supply picture with partner nations. It also "
    "covers unit readiness, cyber defence, the security of field water, power and cold storage, and vendor-neutral ERP and "
    "HR. Valmere is not a real country. Labels, dates and figures are samples, and only public "
    "standards are cited."
)

SEGMENTS = ["strategy", "delivery", "logistics", "readiness", "coalition", "security", "cyber", "ot", "corporate", "technology", "governance"]

# Property names in this list keep their exchange-file IDs between versions. Append only.
PINNED_PROPS = [
    "Maturity (current)", "Maturity (target)", "Investment focus", "Classification", "Data owner", "Retention",
    "Investment (CAD m)", "Expected annual benefit (CAD m)", "Recommendation",
    "Status", "Domain", "Owner", "Review", "Selected option", "Priority", "Source", "Building block",
    "Purpose (custom viewpoint)", "TOGAF ADM phase", "Stakeholders", "Concerns",
    "Rationale", "Implications", "Work packages", "NAF v4.1 viewpoint", "DoDAF 2.02 model",
    "Risk overlay (W172)", "ATT&CK technique", "Likelihood", "Impact", "Main weakness", "Residual risk", "CSF 2.0 function",
    "Investment range (CAD m)", "Annual benefit range (CAD m)", "Annual running cost (CAD m)",
    "Net present value (CAD m)", "Net present value range (CAD m)", "Payback", "Build period",
    "Cost basis", "Running cost basis", "Benefit basis", "Not counted",
    "ACMM level, end of 2027", "ACMM level, end of 2028", "ACMM level, end of 2029",
    "ACMM level, end of 2030", "ACMM level, end of 2031",
    "Holding it back today", "Evidence for the target level", "Why this target",
    "ACMM result, end of 2027", "ACMM result, end of 2028", "ACMM result, end of 2029",
    "ACMM result, end of 2030", "ACMM result, end of 2031",
]

PAGE = {
    "title": "Valmere Defence Force in ArchiMate",
    "description": "An interactive ArchiMate 3.2 model of a fictional, unclassified defence organisation: "
                   "relief supplies, unit readiness, sharing with partners, cyber defence, OT security, and ERP and HR.",
    "heading": "From mission need to fielded capability",
    "lede": "The Valmere Defence Force is a small, fictional force that supplies its units in disaster relief. It "
            "starts with one need, a supply picture that works without a link and can be shared with partners. The same "
            "data then helps rate which units are ready, and every site is built to keep working through a cyber attack.",
    "cards": [
        ("The problem", "Supply status is 36 hours old, partner sharing is retyped by hand, and a new system takes five "
                        "years to field."),
        ("The approach", "Each site keeps its own data and syncs later. Every record carries a label, so one guard can "
                         "release the right part to partners. Capability arrives in four increments."),
        ("The business case", f"{CASE.headline()}. Safer, faster relief is not given a price, so the return alone "
                              "does not decide it."),
        ("Read it as a defence architect", "Each view names its closest NAF v4.1 viewpoint and DoDAF 2.02 model. "
                                           "Constraints cite public Canadian, US and NATO standards."),
    ],
    "note": "Valmere, its force and its partners are fictional. Labels, dates and figures are samples. Everything is unclassified.",
    "footer": "Fictional, unclassified sample content built from public sources. Not affiliated with or endorsed by any "
              "government, NATO or The Open Group. ArchiMate and TOGAF are standards of The Open Group.",
    "case": CASE.page_data(),
    "chain": [("drv_ops", "leads to"), ("g_picture", "measured by"), ("o_fresh", "needs"), ("cap_vis", "delivered by"),
              ("ac_picture", "runs on"), ("n_nat", "")],
    "related": [
        ("SkyArc Airways", "https://snegi26.github.io/archimate-industry-models/"),
        ("Larkwater Bank", "https://snegi26.github.io/archimate-industry-models/bank/"),
        ("Compare all three", "https://snegi26.github.io/archimate-industry-models/compare/"),
    ],
    "sources": [
        ("NATO Architecture Framework v4.1 (March 2026)", "https://www.nato.int/content/dam/nato/webready/documents/publications-and-reports/NATO-Architecture-Framework-v4-1-en.pdf"),
        ("NATO guide to NAF with ArchiMate (June 2026)", "https://www.nato.int/content/dam/nato/webready/documents/publications-and-reports/NATO-Architecture-Framework-ArchiMate-v4-1-en.pdf"),
        ("DoDAF 2.02 models", "https://dodcio.defense.gov/Library/DoD-Architecture-Framework/dodaf20_models"),
        ("ITSP.10.033 control catalogue (Canadian Centre for Cyber Security)", "https://cyber.gc.ca/en/guidance/cyber-security-privacy-risk-management/itsp10033"),
        ("NIST SP 800-53 Rev. 5, with the Release 5.2.0 note", "https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final"),
        ("US Class Deviation 2026-O0025 Rev. 3, on CMMC Phase 2", "https://www.acq.osd.mil/dpap/dars/classdev/DFARS_RFO/Part-240/2026-O0025_Rev3_TAB_A_Deviation_Memo.pdf"),
        ("Canadian Program for Cyber Security Certification, Level 1", "https://www.canada.ca/en/public-services-procurement/news/2026/04/canadian-program-for-cyber-security-certification-level-1.html"),
        ("CAF Force Posture and Readiness directive 2024/2025", "https://www.canada.ca/en/department-national-defence/corporate/policies-standards/dm-cds-directives/cds-dm-directive-caf-force-posture-readiness.html"),
        ("NIST SP 800-61 Rev. 3, incident response (April 2025)", "https://csrc.nist.gov/pubs/sp/800/61/r3/final"),
        ("NIST SP 800-160 Vol. 2 Rev. 1, cyber resilience", "https://csrc.nist.gov/publications/detail/sp/800-160/vol-2-rev-1/final"),
        ("NIST SP 800-82 Rev. 3, OT security; Rev. 4 is a public draft", "https://csrc.nist.gov/pubs/sp/800/82/r3/final"),
        ("ISA/IEC 62443 series, zones and conduits", "https://www.isa.org/standards-and-publications/isa-standards/isa-iec-62443-series-of-standards"),
        ("Directive on Service and Digital, 4.3.24, on data residency", "https://www.tbs-sct.canada.ca/pol/doc-eng.aspx?id=32601"),
        ("ITSM.50.104, recommended cloud contract clauses (October 2024)", "https://www.cyber.gc.ca/en/guidance/recommended-cyber-security-contract-clauses-cloud-services-itsm50104"),
        ("MITRE ATT&CK v20.2", "https://attack.mitre.org/resources/versions/"),
        ("Risk and security in ArchiMate: a review of The Open Group's W172", "https://link.springer.com/article/10.1007/s10270-024-01149-1"),
        ("STANAG 4774 and 4778 in coalition networks (Isode white paper)", "https://www.isode.com/whitepaper/data-centric-security-and-federated-mission-networking/"),
    ],
}
