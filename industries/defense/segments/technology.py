"""Deployed & national technology segment.

Where the slice runs: relief area, national cloud and the separate mission network.

Elements: key -> (ArchiMate type, name, documentation).
Relationships carry their exchange-format ID explicitly, so entries can be added,
moved between segments or deleted without renumbering anything.
"""
from archikit import R

LABEL = 'Deployed & national technology'
DESCRIPTION = 'Where the slice runs: relief area, national cloud and the separate mission network.'

ELEMENTS = {
    'loc_area': ('Location', 'Relief area', 'Damaged infrastructure and unreliable links.'),
    'loc_home': ('Location', 'National data centre region', 'Permanent national hosting.'),
    'loc_msn': ('Location', 'Coalition mission region', 'Hosting agreed by the coalition for one operation.'),
    'dv_tablet': ('Device', 'Rugged tablet', 'Issued to supply clerks; storage is encrypted.'),
    'n_edge': ('Node', 'Deployed edge node', 'Small server that serves a site on its own when the link is down.'),
    'n_nat': ('Node', 'National platform', 'Container platform for national services.'),
    'n_msn': ('Node', 'Mission platform', 'Separate platform that partners can reach.'),
    'n_guard': ('Node', 'Guard appliance', 'Dedicated host with one connection to each network.'),
    'ss_sync': ('SystemSoftware', 'Store-and-forward sync', 'Queues changes, resumes after a break and sends the most urgent first.'),
    'ss_edgedb': ('SystemSoftware', 'Edge database', 'Local copy of the data for one site.'),
    'ss_k8s': ('SystemSoftware', 'Container platform', 'Runs the national services.'),
    'ss_k8sm': ('SystemSoftware', 'Mission containers', 'Runs the partner-facing services.'),
    'ts_sync': ('TechnologyService', 'Resilient synchronization', 'Delivers changes once a link returns and keeps both versions of a conflict.'),
    'ts_local': ('TechnologyService', 'Local hosting', 'Runs services and data at the site.'),
    'ts_nat': ('TechnologyService', 'National hosting', 'Runs national services.'),
    'ts_msn': ('TechnologyService', 'Mission hosting', 'Runs partner-facing services.'),
    'cn_field': ('CommunicationNetwork', 'Site wireless network', 'Links tablets to the edge node.'),
    'cn_sat': ('CommunicationNetwork', 'Satellite link', 'Low bandwidth and often lost.'),
    'cn_msn': ('CommunicationNetwork', 'Coalition mission network', 'Shared by the partner nations for one operation.'),
    'art_field': ('Artifact', 'Field app package', 'Signed install package.'),
    'art_picture': ('Artifact', 'Supply picture container', 'Signed container image.'),
    'art_gateway': ('Artifact', 'Partner gateway container', 'Signed container image.'),
    'rq_sync': ('Requirement', 'Resume and reconcile after a break', 'No report is lost, and conflicts are shown to a planner.'),
    'ss_feed': ('SystemSoftware', 'Integration runtime', 'Runs the scheduled feeds and retries the ones that fail.'),
    'ts_feed': ('TechnologyService', 'Daily data feeds', 'Brings status from the source systems and reports a missed feed.'),
    'art_ready': ('Artifact', 'Readiness container', 'Signed container image.'),
}

PROPERTIES = {
    'rq_sync': {'Priority': 'Must', 'Source': 'Disconnection principle'},
}

RELATIONSHIPS = [
    R('id-rel-501', 'loc_area', 'Aggregation', 'n_edge'),
    R('id-rel-502', 'loc_area', 'Aggregation', 'dv_tablet'),
    R('id-rel-503', 'loc_home', 'Aggregation', 'n_nat'),
    R('id-rel-504', 'loc_home', 'Aggregation', 'n_guard'),
    R('id-rel-505', 'loc_msn', 'Aggregation', 'n_msn'),
    R('id-rel-506', 'n_edge', 'Composition', 'ss_sync'),
    R('id-rel-507', 'n_edge', 'Composition', 'ss_edgedb'),
    R('id-rel-508', 'n_nat', 'Composition', 'ss_k8s'),
    R('id-rel-509', 'n_msn', 'Composition', 'ss_k8sm'),
    R('id-rel-510', 'ss_sync', 'Realization', 'ts_sync'),
    R('id-rel-511', 'ss_edgedb', 'Realization', 'ts_local'),
    R('id-rel-512', 'ss_k8s', 'Realization', 'ts_nat'),
    R('id-rel-513', 'ss_k8sm', 'Realization', 'ts_msn'),
    R('id-rel-514', 'ts_sync', 'Serving', 'ac_field'),
    R('id-rel-515', 'ts_local', 'Serving', 'ac_field'),
    R('id-rel-516', 'ts_sync', 'Serving', 'ac_picture'),
    R('id-rel-517', 'ts_nat', 'Serving', 'ac_picture'),
    R('id-rel-518', 'ts_nat', 'Serving', 'ac_label'),
    R('id-rel-519', 'ts_nat', 'Serving', 'ac_iam'),
    R('id-rel-520', 'ts_nat', 'Serving', 'ac_audit'),
    R('id-rel-521', 'ts_local', 'Serving', 'ac_pdp'),
    R('id-rel-522', 'ts_msn', 'Serving', 'ac_gateway'),
    R('id-rel-523', 'n_guard', 'Serving', 'ac_guard'),
    R('id-rel-524', 'dv_tablet', 'Assignment', 'art_field'),
    R('id-rel-525', 'ss_k8s', 'Assignment', 'art_picture'),
    R('id-rel-526', 'ss_k8sm', 'Assignment', 'art_gateway'),
    R('id-rel-527', 'art_field', 'Realization', 'ac_field'),
    R('id-rel-528', 'art_picture', 'Realization', 'ac_picture'),
    R('id-rel-529', 'art_gateway', 'Realization', 'ac_gateway'),
    R('id-rel-530', 'cn_field', 'Association', 'dv_tablet'),
    R('id-rel-531', 'cn_field', 'Association', 'n_edge'),
    R('id-rel-532', 'cn_sat', 'Association', 'n_edge'),
    R('id-rel-533', 'cn_sat', 'Association', 'n_nat'),
    R('id-rel-534', 'cn_msn', 'Association', 'n_msn'),
    R('id-rel-535', 'cn_msn', 'Association', 'n_guard'),
    R('id-rel-536', 'ts_sync', 'Realization', 'rq_sync'),
    R('id-rel-537', 'rq_sync', 'Realization', 'p_offline'),
    R('id-rel-538', 'ts_local', 'Realization', 'rq_offline'),
    R('id-rel-539', 'ts_sync', 'Realization', 'cap_edge'),
    R('id-rel-540', 'cn_sat', 'Realization', 'cap_conn'),
    R('id-rel-541', 'ts_nat', 'Serving', 'ac_pdp'),
    R('id-rel-542', 'n_guard', 'Association', 'n_nat'),
    R('id-rel-543', 'n_nat', 'Composition', 'ss_feed'),
    R('id-rel-544', 'ss_feed', 'Realization', 'ts_feed'),
    R('id-rel-545', 'ts_feed', 'Serving', 'ac_ready'),
    R('id-rel-546', 'ts_nat', 'Serving', 'ac_ready'),
    R('id-rel-547', 'ss_k8s', 'Assignment', 'art_ready'),
    R('id-rel-548', 'art_ready', 'Realization', 'ac_ready'),
    R('id-rel-549', 'ts_local', 'Serving', 'ac_sense'),
    R('id-rel-550', 'ts_local', 'Serving', 'ac_util'),
    R('id-rel-551', 'ts_nat', 'Serving', 'ac_orch'),
    R('id-rel-552', 'n_edge', 'Association', 'n_diode'),
    R('id-rel-553', 'ts_local', 'Realization', 'rq_alone'),
]
