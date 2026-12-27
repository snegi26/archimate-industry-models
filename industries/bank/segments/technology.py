"""Technology and resilience segment of the Larkwater Bank model."""
from archikit import R

LABEL = "Technology and resilience"
DESCRIPTION = "Cloud regions, platform services and the legacy mainframe."

# key -> (ArchiMate type, name, documentation)
ELEMENTS = {
    "n_region_a": ("Node", "Primary cloud region (Canada)", "Runs the lending services."),
    "n_region_b": ("Node", "Recovery region",
        "Second Canadian cloud region. Takes over when the primary region fails."),
    "n_k8s": ("Node", "Container platform", "Managed Kubernetes cluster for the lending services."),
    "n_k8s2": ("Node", "Standby container platform", "Same configuration, scaled down until needed."),
    "ss_kafka": ("SystemSoftware", "Event streaming software", "Carries lending events between services."),
    "ss_db": ("SystemSoftware", "Distributed SQL database", "Stores loan, case and payout data."),
    "ss_db2": ("SystemSoftware", "Database replica", "Copy of the primary database in the recovery region."),
    "ts_run": ("TechnologyService", "Container runtime service", "Runs, scales and restarts containers."),
    "ts_event": ("TechnologyService", "Event streaming service", "Publish and subscribe to lending events."),
    "ts_db": ("TechnologyService", "Managed database service", "Transactional storage with replication."),
    "ts_worm": ("TechnologyService", "Write-once storage service",
        "Storage that cannot be altered during its retention period."),
    "ts_key": ("TechnologyService", "Key management service", "Creates, stores and rotates encryption keys."),
    "ts_iam": ("TechnologyService", "Workload identity service", "Short-lived identities for services and staff."),
    "ts_obs": ("TechnologyService", "Monitoring service", "Logs, metrics, traces and alerts."),
    "fac_dc": ("Facility", "Bank data centre", "Houses the mainframe."),
    "n_main": ("Node", "Mainframe", "Runs the legacy core."),
    "ts_batch": ("TechnologyService", "Batch processing service", "Overnight processing for the legacy core."),
    "cn_link": ("CommunicationNetwork", "Private interconnect",
        "Dedicated link between the data centre and the cloud."),
}

PROPERTIES = {
    "ts_run": {
        "Building block": "SBB",
    },
    "ts_event": {
        "Building block": "SBB",
    },
    "ts_db": {
        "Building block": "SBB",
    },
    "ts_worm": {
        "Building block": "SBB",
    },
}

# Each relationship sits in the segment of its source element.
RELATIONSHIPS = [
    R("id-rel-501", "n_region_a", "Composition", "n_k8s"),
    R("id-rel-502", "n_region_a", "Composition", "ss_kafka"),
    R("id-rel-503", "n_region_a", "Composition", "ss_db"),
    R("id-rel-504", "n_region_b", "Composition", "n_k8s2"),
    R("id-rel-505", "n_region_b", "Composition", "ss_db2"),
    R("id-rel-506", "n_k8s", "Realization", "ts_run"),
    R("id-rel-507", "ss_kafka", "Realization", "ts_event"),
    R("id-rel-508", "ss_db", "Realization", "ts_db"),
    R("id-rel-509", "ss_db", "Association", "ss_db2", name="replication"),
    R("id-rel-510", "n_region_a", "Realization", "ts_worm"),
    R("id-rel-511", "n_region_a", "Realization", "ts_key"),
    R("id-rel-512", "n_region_a", "Realization", "ts_iam"),
    R("id-rel-513", "n_region_a", "Realization", "ts_obs"),
    R("id-rel-514", "n_region_b", "Realization", "rq_tolerance"),
    R("id-rel-515", "ts_run", "Serving", "ac_los"),
    R("id-rel-516", "ts_run", "Serving", "ac_kyc"),
    R("id-rel-517", "ts_run", "Serving", "ac_decide"),
    R("id-rel-518", "ts_run", "Serving", "ac_docs"),
    R("id-rel-519", "ts_run", "Serving", "ac_ledger"),
    R("id-rel-520", "ts_run", "Serving", "ac_payhub"),
    R("id-rel-521", "ts_event", "Serving", "ac_los"),
    R("id-rel-522", "ts_db", "Serving", "ac_ledger"),
    R("id-rel-523", "ts_worm", "Serving", "ac_audit"),
    R("id-rel-524", "ts_key", "Realization", "rq_cyber"),
    R("id-rel-525", "ts_iam", "Realization", "rq_cyber"),
    R("id-rel-526", "ts_obs", "Realization", "rq_cyber"),
    R("id-rel-527", "n_main", "Assignment", "ts_batch"),
    R("id-rel-528", "ts_batch", "Serving", "ac_core"),
    R("id-rel-529", "fac_dc", "Composition", "n_main"),
    R("id-rel-530", "cn_link", "Association", "n_main"),
    R("id-rel-531", "cn_link", "Association", "n_region_a"),
    R("id-rel-810", "ts_run", "Serving", "ac_party"),
    R("id-rel-811", "ts_run", "Serving", "ac_rtrgw"),
    R("id-rel-812", "ts_run", "Serving", "ac_fraud"),
    R("id-rel-813", "ts_run", "Serving", "ac_alert"),
    R("id-rel-814", "ts_run", "Serving", "ac_liq"),
    R("id-rel-815", "ts_run", "Serving", "ac_bal"),
    R("id-rel-816", "ts_run", "Serving", "ac_case"),
    R("id-rel-817", "ts_event", "Serving", "ac_profile"),
    R("id-rel-818", "ts_db", "Serving", "ac_bal"),
]
