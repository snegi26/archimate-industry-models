"""Architecture and change segment of the Larkwater Bank model."""
from archikit import R

LABEL = "Architecture and change"
DESCRIPTION = "Decisions, work packages, plateaus and gaps."

# key -> (ArchiMate type, name, documentation)
ELEMENTS = {
    "adr_001": ("BusinessObject", "ADR-001 Use BIAN service domains as service boundaries",
        "Each service covers one or more whole BIAN service domains. Rejected: boundaries drawn around "
        "today's teams."),
    "adr_002": ("BusinessObject", "ADR-002 Keep credit policy apart from the model",
        "Policy rules and the scoring model are versioned and approved separately. Rejected: one model that "
        "also encodes policy."),
    "adr_003": ("BusinessObject", "ADR-003 Write every decision to write-once storage",
        "Inputs, versions, reasons and outcome are stored together. Rejected: rebuilding decisions from "
        "application logs."),
    "adr_004": ("BusinessObject", "ADR-004 Open new loans on a cloud ledger",
        "New loans start on the new ledger, and the legacy core keeps existing ones. Rejected: a single "
        "cutover, and wrapping the legacy core."),
    "adr_005": ("BusinessObject", "ADR-005 Pay out on the Real-Time Rail first",
        "Use the instant rail when the bank and the payee's institution can, and fall back to existing rails. "
        "Rejected: waiting until every institution has joined."),
    "wp1": ("WorkPackage", "WP1 Digital origination", "Origination platform, digital journey and agreements."),
    "wp2": ("WorkPackage", "WP2 Decisions and model risk", "Decision engine, model inventory and evidence store."),
    "wp3": ("WorkPackage", "WP3 Cloud loan ledger", "New ledger, cloud platform and recovery region."),
    "wp4": ("WorkPackage", "WP4 Instant payout", "Payment hub and connection to the Real-Time Rail."),
    "pl_base": ("Plateau", "Today: branch and batch", "Applications are re-keyed and loans are posted overnight."),
    "pl_t1": ("Plateau", "2027: digital decision",
        "Applications and decisions are digital. Loans still open on the legacy core."),
    "pl_tgt": ("Plateau", "2028: same-day funding", "New loans open on the cloud ledger and pay out at once."),
    "gap_rekey": ("Gap", "Applications are re-keyed", "Closed by the 2027 plateau."),
    "gap_dec": ("Gap", "No reproducible digital decision", "Closed by the 2027 plateau."),
    "gap_ledger": ("Gap", "No real-time loan ledger", "Closed by the 2028 plateau."),
    "gap_pay": ("Gap", "No instant payout", "Closed by the 2028 plateau."),
}

PROPERTIES = {
    "adr_001": {
        "Status": "Approved",
        "Domain": "Application",
        "Owner": "Chief architect",
        "Review": "Yearly",
        "Selected option": "Whole BIAN service domains",
    },
    "adr_002": {
        "Status": "Approved",
        "Domain": "Risk",
        "Owner": "Chief risk officer",
        "Review": "Every 6 months",
        "Selected option": "Separate policy and model",
    },
    "adr_003": {
        "Status": "Approved",
        "Domain": "Data",
        "Owner": "Chief risk officer",
        "Review": "Yearly",
        "Selected option": "Write-once decision record",
    },
    "adr_004": {
        "Status": "Approved",
        "Domain": "Application",
        "Owner": "Head of consumer lending",
        "Review": "At each plateau",
        "Selected option": "Progressive replacement",
    },
    "adr_005": {
        "Status": "Proposed",
        "Domain": "Payments",
        "Owner": "Head of payments",
        "Review": "When rail participation changes",
        "Selected option": "Instant rail with fallback",
    },
    "wp1": {
        "Investment (CAD m)": "6.0",
        "Expected annual benefit (CAD m)": "2.5",
        "Recommendation": "Approve",
    },
    "wp2": {
        "Investment (CAD m)": "7.5",
        "Expected annual benefit (CAD m)": "3.6",
        "Recommendation": "Approve first: needed for E-23",
    },
    "wp3": {
        "Investment (CAD m)": "14.0",
        "Expected annual benefit (CAD m)": "4.4",
        "Recommendation": "Approve in stages",
    },
    "wp4": {
        "Investment (CAD m)": "4.5",
        "Expected annual benefit (CAD m)": "1.9",
        "Recommendation": "Approve after WP3 design",
    },
}

# Each relationship sits in the segment of its source element.
RELATIONSHIPS = [
    R("id-rel-601", "adr_001", "Association", "p_bian"),
    R("id-rel-602", "adr_001", "Association", "ac_los"),
    R("id-rel-603", "adr_001", "Association", "wp1"),
    R("id-rel-604", "adr_002", "Association", "p_explain"),
    R("id-rel-605", "adr_002", "Association", "ac_decide"),
    R("id-rel-606", "adr_002", "Association", "ac_model"),
    R("id-rel-607", "adr_002", "Association", "wp2"),
    R("id-rel-608", "adr_003", "Association", "ac_audit"),
    R("id-rel-609", "adr_003", "Association", "wp2"),
    R("id-rel-610", "adr_004", "Association", "p_thin"),
    R("id-rel-611", "adr_004", "Association", "coa_strangle"),
    R("id-rel-612", "adr_004", "Association", "ac_ledger"),
    R("id-rel-613", "adr_004", "Association", "wp3"),
    R("id-rel-614", "adr_005", "Association", "ac_payhub"),
    R("id-rel-615", "adr_005", "Association", "as_rtr"),
    R("id-rel-616", "adr_005", "Association", "wp4"),
    R("id-rel-617", "wp1", "Realization", "ac_los"),
    R("id-rel-618", "wp1", "Realization", "ac_docs"),
    R("id-rel-619", "wp2", "Realization", "ac_decide"),
    R("id-rel-620", "wp2", "Realization", "ac_registry"),
    R("id-rel-621", "wp2", "Realization", "ac_audit"),
    R("id-rel-622", "wp3", "Realization", "ac_ledger"),
    R("id-rel-623", "wp3", "Realization", "n_region_b"),
    R("id-rel-624", "wp4", "Realization", "ac_payhub"),
    R("id-rel-625", "wp1", "Realization", "pl_t1"),
    R("id-rel-626", "wp2", "Realization", "pl_t1"),
    R("id-rel-627", "wp3", "Realization", "pl_tgt"),
    R("id-rel-628", "wp4", "Realization", "pl_tgt"),
    R("id-rel-629", "pl_base", "Triggering", "pl_t1"),
    R("id-rel-630", "pl_t1", "Triggering", "pl_tgt"),
    R("id-rel-631", "pl_base", "Aggregation", "ac_branch"),
    R("id-rel-632", "pl_base", "Aggregation", "ac_core"),
    R("id-rel-633", "pl_t1", "Aggregation", "ac_core"),
    R("id-rel-634", "pl_t1", "Aggregation", "ac_los"),
    R("id-rel-635", "pl_t1", "Aggregation", "ac_docs"),
    R("id-rel-636", "pl_t1", "Aggregation", "ac_decide"),
    R("id-rel-637", "pl_t1", "Aggregation", "ac_registry"),
    R("id-rel-638", "pl_t1", "Aggregation", "ac_audit"),
    R("id-rel-639", "pl_tgt", "Aggregation", "ac_core"),
    R("id-rel-640", "pl_tgt", "Aggregation", "ac_los"),
    R("id-rel-641", "pl_tgt", "Aggregation", "ac_docs"),
    R("id-rel-642", "pl_tgt", "Aggregation", "ac_decide"),
    R("id-rel-643", "pl_tgt", "Aggregation", "ac_registry"),
    R("id-rel-644", "pl_tgt", "Aggregation", "ac_audit"),
    R("id-rel-645", "pl_tgt", "Aggregation", "ac_ledger"),
    R("id-rel-646", "pl_tgt", "Aggregation", "ac_payhub"),
    R("id-rel-647", "gap_rekey", "Association", "pl_t1"),
    R("id-rel-648", "gap_dec", "Association", "pl_t1"),
    R("id-rel-649", "gap_ledger", "Association", "pl_tgt"),
    R("id-rel-650", "gap_pay", "Association", "pl_tgt"),
    R("id-rel-651", "wp1", "Association", "gap_rekey"),
    R("id-rel-652", "wp2", "Association", "gap_dec"),
    R("id-rel-653", "wp3", "Association", "gap_ledger"),
    R("id-rel-654", "wp4", "Association", "gap_pay"),
]
