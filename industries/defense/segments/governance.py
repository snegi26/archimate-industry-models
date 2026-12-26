"""Architecture & transformation segment.

Decisions, plateaus and work packages for the two increments.

Elements: key -> (ArchiMate type, name, documentation).
Relationships carry their exchange-format ID explicitly, so entries can be added,
moved between segments or deleted without renumbering anything.
"""
from archikit import R

LABEL = 'Architecture & transformation'
DESCRIPTION = 'Decisions, plateaus and work packages for the two increments.'

ELEMENTS = {
    'ba_da': ('BusinessActor', 'Design authority', 'Architects, users and security staff who approve decisions.'),
    'bo_reg': ('BusinessObject', 'Decision register', 'The binding architecture decisions for this slice.'),
    'adr_001': ('BusinessObject', 'ADR-001 Offline-first with store-and-forward sync', 'Context: links fail for days. Decision: each site keeps its own data and syncs later. Rejected: a central web app, which stops with the link. Consequence: conflicts will happen, and a planner resolves them.'),
    'adr_002': ('BusinessObject', 'ADR-002 Labels bound to data, checked on every request', 'Context: partners change with each operation. Decision: STANAG 4774 labels bound per STANAG 4778. Rejected: relying on separate networks alone. Consequence: clerks must confirm a label, so the app suggests one.'),
    'adr_003': ('BusinessObject', 'ADR-003 One guard between national and mission networks', 'Context: national data must not leak to the mission network. Decision: one-way release through a guard with a human fallback. Rejected: partner accounts on the national network. Consequence: the guard is a single point of failure for sharing, but not for national work.'),
    'adr_004': ('BusinessObject', 'ADR-004 Field in two increments', 'Context: single large programmes take five years. Decision: supply picture first, partner release second. Rejected: one release with everything. Consequence: partners wait for the second increment.'),
    'adr_005': ('BusinessObject', 'ADR-005 One control baseline, mapped once', 'Context: Canadian and US catalogues overlap. Decision: assess against ITSP.10.033 and map to NIST SP 800-53 Rev. 5, its source. Rejected: two separate assessments. Consequence: Canadian-specific controls are tracked apart.'),
    'pl_base': ('Plateau', 'Baseline 2027: spreadsheets and retyping', 'Reports by spreadsheet and manual release.'),
    'pl_1': ('Plateau', 'Increment 1, 2028: national supply picture', 'Units report on or off line; planners see one picture.'),
    'pl_2': ('Plateau', 'Increment 2, 2029: shared with partners', 'Releasable summary reaches partners in minutes.'),
    'gap_off': ('Gap', 'No way to report without a link', 'Closed by increment 1.'),
    'gap_share': ('Gap', 'No automated partner release', 'Closed by increment 2.'),
    'ie_fund': ('ImplementationEvent', 'Increment 1 funded', 'Defence board approval.'),
    'wp1': ('WorkPackage', 'WP1 Supply picture and edge node', 'Field app, sync, labelling and the national picture.'),
    'wp2': ('WorkPackage', 'WP2 Guard and partner gateway', 'Release rules, guard, gateway and partner onboarding.'),
    'dl1': ('Deliverable', 'Authorized supply picture in use with one unit', 'Includes training and support.'),
    'dl2': ('Deliverable', 'Authorized partner feed in use', 'First partner connected.'),
}

PROPERTIES = {
    'adr_001': {'Status': 'Proposed', 'Domain': 'Deployed technology', 'Owner': 'Enterprise architect', 'Review': 'After the first field trial', 'Selected option': 'Local data and sync', 'Work packages': 'wp1'},
    'adr_002': {'Status': 'Proposed', 'Domain': 'Security', 'Owner': 'Security authority', 'Review': 'When the coalition label policy changes', 'Selected option': 'Data-centric security', 'Work packages': 'wp1, wp2'},
    'adr_003': {'Status': 'Proposed', 'Domain': 'Coalition sharing', 'Owner': 'Security authority', 'Review': 'Before increment 2', 'Selected option': 'Guarded one-way release', 'Work packages': 'wp2'},
    'adr_004': {'Status': 'Proposed', 'Domain': 'Capability delivery', 'Owner': 'Capability sponsor', 'Review': 'At each authorization', 'Selected option': 'Two increments', 'Work packages': 'wp1, wp2'},
    'adr_005': {'Status': 'Proposed', 'Domain': 'Security', 'Owner': 'Security authority', 'Review': 'When either catalogue is updated', 'Selected option': 'ITSP.10.033 with a NIST mapping', 'Work packages': 'wp1, wp2'},
    'wp1': {'Investment (CAD m)': '9.0', 'Expected annual benefit (CAD m)': '3.0', 'Recommendation': 'Approve'},
    'wp2': {'Investment (CAD m)': '6.0', 'Expected annual benefit (CAD m)': '1.5', 'Recommendation': 'Approve after the first field trial'},
}

RELATIONSHIPS = [
    R('id-rel-601', 'ba_da', 'Association', 'bo_reg'),
    R('id-rel-602', 'bo_reg', 'Aggregation', 'adr_001'),
    R('id-rel-603', 'bo_reg', 'Aggregation', 'adr_002'),
    R('id-rel-604', 'bo_reg', 'Aggregation', 'adr_003'),
    R('id-rel-605', 'bo_reg', 'Aggregation', 'adr_004'),
    R('id-rel-606', 'bo_reg', 'Aggregation', 'adr_005'),
    R('id-rel-607', 'adr_001', 'Realization', 'rq_offline'),
    R('id-rel-608', 'adr_002', 'Realization', 'rq_label'),
    R('id-rel-609', 'adr_003', 'Realization', 'rq_auto'),
    R('id-rel-610', 'adr_005', 'Realization', 'c_ctrl'),
    R('id-rel-611', 'adr_004', 'Association', 'coa_incr'),
    R('id-rel-612', 'adr_002', 'Association', 'coa_label'),
    R('id-rel-613', 'adr_001', 'Association', 'ac_field'),
    R('id-rel-614', 'adr_002', 'Association', 'ac_label'),
    R('id-rel-615', 'adr_003', 'Association', 'ac_guard'),
    R('id-rel-616', 'adr_004', 'Association', 'wp1'),
    R('id-rel-617', 'adr_004', 'Association', 'wp2'),
    R('id-rel-618', 'adr_005', 'Association', 'bo_evidence'),
    R('id-rel-619', 'pl_base', 'Triggering', 'pl_1'),
    R('id-rel-620', 'pl_1', 'Triggering', 'pl_2'),
    R('id-rel-621', 'gap_off', 'Association', 'pl_base'),
    R('id-rel-622', 'gap_off', 'Association', 'pl_1'),
    R('id-rel-623', 'gap_share', 'Association', 'pl_1'),
    R('id-rel-624', 'gap_share', 'Association', 'pl_2'),
    R('id-rel-625', 'ie_fund', 'Triggering', 'wp1'),
    R('id-rel-626', 'wp1', 'Triggering', 'wp2'),
    R('id-rel-627', 'wp1', 'Realization', 'dl1'),
    R('id-rel-628', 'wp2', 'Realization', 'dl2'),
    R('id-rel-629', 'dl1', 'Realization', 'pl_1'),
    R('id-rel-630', 'dl2', 'Realization', 'pl_2'),
    R('id-rel-631', 'wp1', 'Realization', 'coa_incr'),
    R('id-rel-632', 'wp2', 'Realization', 'coa_incr'),
    R('id-rel-633', 'pl_base', 'Aggregation', 'ac_nls'),
    R('id-rel-634', 'pl_1', 'Aggregation', 'ac_nls'),
    R('id-rel-635', 'pl_1', 'Aggregation', 'ac_field'),
    R('id-rel-636', 'pl_1', 'Aggregation', 'ac_picture'),
    R('id-rel-637', 'pl_1', 'Aggregation', 'ac_label'),
    R('id-rel-638', 'pl_1', 'Aggregation', 'ac_pdp'),
    R('id-rel-639', 'pl_1', 'Aggregation', 'ac_audit'),
    R('id-rel-640', 'pl_1', 'Aggregation', 'n_edge'),
    R('id-rel-641', 'pl_2', 'Aggregation', 'ac_nls'),
    R('id-rel-642', 'pl_2', 'Aggregation', 'ac_field'),
    R('id-rel-643', 'pl_2', 'Aggregation', 'ac_picture'),
    R('id-rel-644', 'pl_2', 'Aggregation', 'ac_label'),
    R('id-rel-645', 'pl_2', 'Aggregation', 'ac_pdp'),
    R('id-rel-646', 'pl_2', 'Aggregation', 'ac_audit'),
    R('id-rel-647', 'pl_2', 'Aggregation', 'n_edge'),
    R('id-rel-648', 'pl_2', 'Aggregation', 'ac_guard'),
    R('id-rel-649', 'pl_2', 'Aggregation', 'ac_gateway'),
    R('id-rel-650', 'pl_2', 'Aggregation', 'ac_iam'),
]
