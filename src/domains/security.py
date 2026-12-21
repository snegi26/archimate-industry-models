"""Safety, security & compliance domain.

Information security, privacy and the EU, Canadian and US regulation the airline must meet.

Elements: key -> (ArchiMate type, name, documentation).
Relationships carry their exchange-format ID explicitly, so entries can be added,
moved between domains or deleted without renumbering anything.
"""
from ._base import R

LABEL = 'Safety, security & compliance'
DESCRIPTION = 'Information security, privacy and the EU, Canadian and US regulation the airline must meet.'

ELEMENTS = {
    'c_gdpr': ('Constraint', 'Personal data stays in EU regions', 'GDPR and data-residency commitments for customer data.'),
    'rq_erase': ('Requirement', 'Erase personal data on request within 30 days', 'GDPR right to erasure, across every system that holds the data.'),
    'rq_rbac': ('Requirement', 'Role-based access and encryption for all data products', 'Least privilege with Entra ID groups; encryption at rest and in transit.'),
    'ac_guard': ('ApplicationComponent', 'AI guardrails & evaluation', 'Safety filters, PII redaction, evaluation sets and drift monitoring.'),
    'bp_comply': ('BusinessProcess', 'Validate compliance', 'Security, privacy, regulatory and standards checks before approval.'),
    'rq_privacy': ('Requirement', 'Privacy controls propagate to derived stores', 'Access, purpose, consent, retention and erasure decisions reach operational stores, the lakehouse, feature stores, vector indexes, logs and processors.'),
    'c_partis': ('Constraint', 'EASA Part-IS (EU 2023/203) & NIS2 cybersecurity', 'Mandatory aviation Information Security Management System (ISMS) from Feb 2026, integrated with Safety Management Systems (SMS) and NIS2 essential-entity reporting.'),
    'c_aiact': ('Constraint', 'EU AI Act (EU 2024/1689) transparency & risk tiers', 'Mandatory AI disclosure at point of customer interaction, human escalation routes, AI literacy, and conformity controls for high-risk AI from Aug 2026.'),
    'rq_isms': ('Requirement', 'Aviation ISMS integrated with SMS & 24h incident reporting', 'Detect, assess and report aviation-safety-relevant cyber incidents within NIS2/Part-IS timelines and manage third-party/PSS supply-chain cyber risk.'),
    'rq_aidisc': ('Requirement', 'Disclose AI interaction & guarantee human escalation', 'EU AI Act Art. 50: inform passengers at first contact when interacting with AI, provide a clear opt-out to human agents, and log all agent actions.'),
    'rq_pci': ('Requirement', 'PCI-DSS v4.0.1 & PSD2/SCA payment compliance', 'Cardholder data protection, strong customer authentication (SCA) and tokenised payment flows across direct and NDC channels.'),
    'bp_secinc': ('BusinessProcess', 'Detect, report & recover from cyber incidents', 'EASA Part-IS & NIS2 incident response lifecycle integrated with OCC safety management and competent authority notification.'),
    'ac_siem': ('ApplicationComponent', 'Security operations & ISMS platform (Sentinel)', 'SIEM/SOAR threat detection, Part-IS/NIS2 incident tracking, and third-party/cloud security posture monitoring.'),
    'c_ccspa': ('Constraint', 'Canada Bill C-8 (CCSPA) & US TSA/FAA cyber mandates', 'Critical Cyber Systems Protection Act (S.C. 2026, c. 9, Royal Assent June 2026): mandatory aviation cyber program, supply-chain risk controls, CSE incident reporting (<=72h), and Canadian record keeping.'),
    'c_appr': ('Constraint', 'Canada APPR (Bill C-31) & US DOT passenger rights', 'Amended Canadian Air Passenger Protection Regulations & Bill C-31 (May 2026): carrier burden of proof for exceptional circumstances, 30-min status updates, higher administrative monetary penalties, and US DOT automatic refunds.'),
    'c_pipeda': ('Constraint', 'PIPEDA & Quebec Law 25 privacy & automated decisions', 'Canadian federal & Quebec privacy regimes requiring privacy impact assessments (EFVP), cross-border transfer safeguards, and transparency/right-to-explanation for automated AI decisions.'),
    'rq_evid': ('Requirement', 'Evidentiary disruption audit trail & 30-min updates', 'Capture immutable operational root-cause evidence (weather, ATC, MEL, crew) per disrupted flight to satisfy APPR burden of proof and automate EU261/APPR/US DOT eligibility and payouts.'),
    'rq_canrec': ('Requirement', 'Canadian cyber records & CSE <=72h incident reporting', 'Retain CCSPA cybersecurity program and incident records in Canada and report critical cyber incidents to CSE and Transport Canada within statutory timelines.'),
}

PROPERTIES = {
    'rq_erase': {'Priority': 'Must', 'Source': 'GDPR, PIPEDA and Quebec Law 25'},
    'rq_rbac': {'Priority': 'Must', 'Source': 'Information security policy'},
    'rq_privacy': {'Priority': 'Must', 'Source': 'GDPR, PIPEDA and Quebec Law 25'},
    'rq_isms': {'Priority': 'Must', 'Source': 'EASA Part-IS; NIS2'},
    'rq_aidisc': {'Priority': 'Must', 'Source': 'EU AI Act'},
    'rq_pci': {'Priority': 'Must', 'Source': 'PCI-DSS v4.0.1; PSD2'},
    'rq_evid': {'Priority': 'Must', 'Source': 'Canada APPR; US DOT rules'},
    'rq_canrec': {'Priority': 'Must', 'Source': 'Canada CCSPA'},
    'c_gdpr': {'Priority': 'Must', 'Source': 'EU regulation (GDPR)'},
    'c_partis': {'Priority': 'Must', 'Source': 'EU regulation (EASA Part-IS, NIS2)'},
    'c_aiact': {'Priority': 'Must', 'Source': 'EU regulation (AI Act)'},
    'c_ccspa': {'Priority': 'Must', 'Source': 'Canadian and US law (CCSPA; TSA and FAA directives)'},
    'c_appr': {'Priority': 'Must', 'Source': 'Canadian and US law (APPR; US DOT rules)'},
    'c_pipeda': {'Priority': 'Must', 'Source': 'Canadian law (PIPEDA; Quebec Law 25)'},
    'ac_guard': {'Building block': 'ABB'},
    'ac_siem': {'Building block': 'SBB'},
}

RELATIONSHIPS = [
    R('id-rel-026', 'c_gdpr', 'Influence', 'p_cust', influence='-'),
    R('id-rel-306', 'c_gdpr', 'Association', 'rq_erase'),
    R('id-rel-307', 'rq_erase', 'Realization', 'g_trust'),
    R('id-rel-308', 'c_gdpr', 'Realization', 'g_trust'),
    R('id-rel-394', 'rq_rbac', 'Realization', 'p_dataasset'),
    R('id-rel-466', 'ac_guard', 'Serving', 'ac_agent'),
    R('id-rel-486', 'ac_guard', 'Realization', 'p_rai'),
    R('id-rel-544', 'bp_comply', 'Triggering', 'bp_exc'),
    R('id-rel-545', 'bp_comply', 'Access', 'bo_policy', access='Read'),
    R('id-rel-579', 'rq_privacy', 'Aggregation', 'rq_erase'),
    R('id-rel-580', 'rq_privacy', 'Realization', 'p_dataasset'),
    R('id-rel-621', 'c_partis', 'Aggregation', 'rq_isms'),
    R('id-rel-622', 'rq_isms', 'Realization', 'g_ops'),
    R('id-rel-623', 'c_aiact', 'Aggregation', 'rq_aidisc'),
    R('id-rel-624', 'rq_aidisc', 'Realization', 'p_rai'),
    R('id-rel-625', 'rq_pci', 'Realization', 'g_trust'),
    R('id-rel-631', 'bp_secinc', 'Realization', 'cap_sec'),
    R('id-rel-632', 'bp_secinc', 'Realization', 'rq_isms'),
    R('id-rel-633', 'bp_comply', 'Access', 'bo_aireg', access='ReadWrite'),
    R('id-rel-644', 'ac_siem', 'Serving', 'bp_secinc'),
    R('id-rel-645', 'ac_siem', 'Realization', 'cap_sec'),
    R('id-rel-646', 'ac_siem', 'Realization', 'rq_isms'),
    R('id-rel-649', 'ac_guard', 'Realization', 'rq_aidisc'),
    R('id-rel-710', 'c_appr', 'Aggregation', 'rq_evid'),
    R('id-rel-711', 'rq_evid', 'Realization', 'g_cx'),
    R('id-rel-712', 'c_ccspa', 'Aggregation', 'rq_canrec'),
    R('id-rel-713', 'rq_canrec', 'Aggregation', 'rq_isms'),
    R('id-rel-714', 'c_pipeda', 'Realization', 'g_trust'),
    R('id-rel-718', 'ac_siem', 'Realization', 'rq_canrec'),
    R('id-rel-1091', 'c_gdpr', 'Association', 'loc_eu', name='applies in'),
    R('id-rel-1093', 'c_aiact', 'Association', 'loc_eu', name='applies in'),
    R('id-rel-1094', 'c_partis', 'Association', 'loc_eu', name='applies in'),
    R('id-rel-1095', 'c_ccspa', 'Association', 'loc_ca', name='applies in'),
    R('id-rel-1096', 'c_ccspa', 'Association', 'loc_us', name='applies in'),
    R('id-rel-1097', 'c_appr', 'Association', 'loc_ca', name='applies in'),
    R('id-rel-1098', 'c_appr', 'Association', 'loc_us', name='applies in'),
    R('id-rel-1099', 'c_pipeda', 'Association', 'loc_ca', name='applies in'),
]
