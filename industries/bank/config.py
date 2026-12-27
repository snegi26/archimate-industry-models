"""Settings for the Larkwater Bank model."""
from .business_case import CASE

IDENTIFIER = "id-larkwater-bank-model"
NAME = "Larkwater Bank: ArchiMate 3.2 model"
FILENAME = "larkwater-bank-archimate.xml"
DOCUMENTATION = (
    "A fictional Canadian bank. The model follows three value streams from driver to technology: application to "
    "funded loan, instruction to confirmed payment, and request to shared data. Fraud control and cyber security run "
    "across all three. "
    "Finance, HR and vendor management are modelled from need to product, vendor and exit. Service boundaries follow BIAN service domains, and views are mapped to TOGAF ADM phases. Financial figures are sample "
    "values in CAD."
)

SEGMENTS = ["strategy", "customer", "lending", "risk", "payments", "fraud", "openbanking", "security", "enterprise", "technology", "governance"]

# Property names in this list keep their exchange-file IDs between versions. Append only.
PINNED_PROPS = [
    "Maturity (current)", "Maturity (target)", "Investment focus", "Classification", "Data owner", "Retention",
    "Investment (CAD m)", "Expected annual benefit (CAD m)", "Recommendation",
    "Status", "Domain", "Owner", "Review", "Selected option", "Priority", "Source", "Building block",
    "Purpose (custom viewpoint)", "TOGAF ADM phase", "Stakeholders", "Concerns", "BIAN evidence",
    "Service level", "Data location", "Audit", "Exit", "System of record",
    "Investment range (CAD m)", "Annual benefit range (CAD m)", "Annual running cost (CAD m)",
    "Net present value (CAD m)", "Net present value range (CAD m)", "Payback", "Build period",
    "Cost basis", "Running cost basis", "Benefit basis", "Not counted",
    "ACMM level, end of 2026", "ACMM level, end of 2027", "ACMM level, end of 2028",
    "ACMM level, end of 2029",
    "Holding it back today", "Evidence for the target level", "Why this target",
    "ACMM result, end of 2026", "ACMM result, end of 2027", "ACMM result, end of 2028",
    "ACMM result, end of 2029",
]

PAGE = {
    "title": "Larkwater Bank in ArchiMate",
    "description": "An ArchiMate 3.2 model of a fictional Canadian bank: lending, payments, fraud, open banking, security, "
                   "finance and HR.",
    "heading": "A bank that lends, pays and shares data safely, in ArchiMate 3.2",
    "lede": (
        "Larkwater Bank is a fictional Canadian bank. It wants to fund loans the same day, offer instant "
        "payments at any hour and open its data to partners, while stopping fraud and attacks before customers feel them."
    ),
    "cards": [
        ("The problem", "The core posts overnight, but instant payments run all day and cannot be reversed."),
        ("The approach", "Three value streams, traced from driver to cloud region. Services follow BIAN service domains."),
        ("The tension", "Openness against control: each new way in needs a fast check that the bank can prove."),
        ("The outcome", f"Eleven work packages and three plateaus. {CASE.headline()}."),
    ],
    "note": "Larkwater Bank is fictional. Figures, targets and retention periods are sample values, not legal advice.",
    "footer": (
        "Fictional sample content. ArchiMate and TOGAF are standards of The Open Group. BIAN is the Banking Industry "
        "Architecture Network. This project is not affiliated with or endorsed by either."
    ),
    "case": CASE.page_data(),
    "chain": [
        ("drv_core", "shows as"), ("as_batch", "shapes"), ("g_fast", "realised by"), ("o_sameday", "needs"),
        ("rq_instant", "met by"), ("ac_payhub", "served by"), ("ts_run", "from"), ("n_k8s", "in"), ("n_region_a", ""),
    ],
    "related": [
        ("SkyArc Airways", "https://snegi26.github.io/archimate-industry-models/"),
        ("Valmere Defence Force", "https://snegi26.github.io/archimate-industry-models/defense/"),
        ("Compare all three", "https://snegi26.github.io/archimate-industry-models/compare/"),
    ],
    "sources": [
        ("BIAN Service Landscape 14.0 release notes (February 2026)",
         "https://bian.org/wp-content/uploads/2026/02/BIAN-v14.0-Release-Notes-v1.0_-Final-Version.pdf"),
        ("BIAN Service Landscape 10.0, value chain view", "https://bian.org/servicelandscape-10-0-0/views/view_51974.html"),
        ("OSFI Guideline E-23, Model Risk Management (2027)",
         "https://www.osfi-bsif.gc.ca/en/guidance/guidance-library/guideline-e-23-model-risk-management-2027"),
        ("OSFI Guideline E-21 backgrounder",
         "https://www.osfi-bsif.gc.ca/en/news/backgrounder-guideline-e-21-operational-risk-resilience"),
        ("OSFI Guideline B-13, Technology and Cyber Risk Management",
         "https://www.osfi-bsif.gc.ca/en/guidance/guidance-library/technology-cyber-risk-management"),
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
        ("OSFI: third-party risk management guideline (B-10)",
         "https://www.osfi-bsif.gc.ca/en/guidance/guidance-library/third-party-risk-management-guideline"),
        ("SAP: maintenance dates for SAP ERP 6.0 and S/4HANA",
         "https://support.sap.com/en/release-upgrade-maintenance/maintenance-information/maintenance-strategy/s4hana-business-suite7.html"),
        ("SAP: S/4HANA Cloud editions and SAP Cloud ERP", "https://www.sap.com/products/erp/s4hana.html"),
        ("SAP: extensions that keep the core clean",
         "https://learning.sap.com/courses/sap-enterprise-architects/exploring-how-to-make-extensions-clean-core-compliant_d285a299-b152-452f-9cb4-ed3f6e382b10"),
        ("SAP: S/4HANA integration with Workday, configuration guide (2021)",
         "https://api.sap.com/odata/1.0/catalog.svc/Files('d7ba8c53b60745a9a310a78361acff41')/$value"),
        ("Workday: payroll for Canada", "https://workday.com/en-us/products/payroll/canada.html"),
        ("Consumer-Driven Banking Act explained, DLA Piper",
         "https://www.dlapiper.com/en-us/insights/publications/2026/04/the-new-consumer-driven-banking-act-explained"),
        ("Bank of Canada: FAPI 2.0 chosen for consumer-driven banking",
         "https://www.bankofcanada.ca/2026/12/the-bank-of-canada-has-chosen-fapi-2-0-as-the-security-profile-for-the-consumer-driven-banking-framework/"),
        ("OpenID Foundation: FAPI 2.0 Security Profile", "https://openid.net/specs/fapi-security-profile-2_0-final.html"),
        ("OSFI: technology and cyber security incident reporting",
         "https://www.osfi-bsif.gc.ca/en/guidance/guidance-library/technology-cyber-security-incident-reporting"),
        ("OSFI: post-quantum cryptography migration",
         "https://www.osfi-bsif.gc.ca/index%2Ephp/en/guidance/guidance-library/osfi-expects-institutions-accelerate-post-quantum-cryptography-pqc-migration"),
        ("Critical Cyber Systems Protection Act", "https://laws-lois.justice.gc.ca/eng/acts/C-47.4/page-1.html"),
        ("Payments Canada: Real-Time Rail fraud services",
         "https://www.payments.ca/systems-services/payment-systems/real-time-rail-payment-system/rtr-fraud"),
        ("Payments Canada: RTR Rule 13, Fraud Management", "https://www.payments.ca/sites/default/files/rtr_rule13.pdf"),
        ("How one Real-Time Rail payment moves, DEV Community",
         "https://dev.to/roni_das_b1b76c5ee6583027/how-canadas-new-real-time-rail-moves-one-payment-and-what-it-teaches-about-backend-design-1479"),
        ("Bill C-15 changes to the Bank Act, Legal 500",
         "https://www.legal500.com/developments/press-releases/changes-under-bill-c-15-affecting-the-bank-act/"),
        ("Proposed consumer-targeted fraud regulations, summary by McCarthy Tétrault",
         "https://www.mccarthy.ca/en/insights/blogs/techlex/consumer-targeted-fraud-what-banks-need-to-know-about-proposed-amendments-to-the-financial-consumer-protection-framework-regulations"),
        ("FINTRAC: reporting suspicious transactions",
         "https://fintrac-canafe.canada.ca/guidance-directives/transaction-operation/str-dod/str-dod-eng"),
        ("Real-Time Rail launch, PaymentsJournal", "https://www.paymentsjournal.com/canadas-real-time-payments-system-goes-live/"),
    ],
}
