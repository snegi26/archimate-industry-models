"""Security & assurance segment.

Labels, access decisions, the guard between networks and the public standards they follow.

Elements: key -> (ArchiMate type, name, documentation).
Relationships carry their exchange-format ID explicitly, so entries can be added,
moved between segments or deleted without renumbering anything.
"""
from archikit import R

LABEL = 'Security & assurance'
DESCRIPTION = 'Labels, access decisions, the guard between networks and the public standards they follow.'

ELEMENTS = {
    'c_ctrl': ('Constraint', 'Control baseline from ITSP.10.033', 'Canadian Centre for Cyber Security control catalogue, in effect 31 March 2026. It replaced ITSG-33 Annex 3A and is adapted from NIST SP 800-53 Rev. 5. Valmere is fictional and adopts it as a public reference.'),
    'c_supplier': ('Constraint', 'Supplier cyber assessment (CMMC and CPCSC)', 'US CMMC: Level 1 and Level 2 self-assessments may be required, against NIST SP 800-171 Rev. 2. The move to third-party certification (Phase 2) has been suspended since 13 July 2026. Canada CPCSC: Level 1 self-assessment since April 2026; Level 2 external assessment planned for spring 2027. Recheck before use.'),
    'c_fmn': ('Constraint', 'Federated Mission Networking (FMN) profiles', 'Coalition partners connect through agreed FMN service profiles.'),
    'rq_label': ('Requirement', 'Label every record at creation', 'Confidentiality label format per STANAG 4774, bound to the data per STANAG 4778.'),
    'rq_access': ('Requirement', 'Check label against clearance on every request', 'Access is decided per request, not by network location, following NIST SP 800-207 zero trust tenets.'),
    'rq_audit': ('Requirement', 'Record every release and access decision', 'Audit records survive disconnection and are merged later.'),
    'rq_offline': ('Requirement', 'Work 72 hours without a link', 'Requests, counts, labelling and access checks all continue (sample target).'),
    'rq_age': ('Requirement', 'Show the age of every report', 'Users can tell old data from current data.'),
    'bo_policy': ('BusinessObject', 'Security policy', 'Label values, clearances and release rules agreed for the operation.'),
    'as_label': ('ApplicationService', 'Label & bind', 'Add a label to a record and bind the two together.'),
    'as_decide': ('ApplicationService', 'Access decision', 'Allow or refuse a request from its label, clearance and policy.'),
    'ac_label': ('ApplicationComponent', 'Labelling service', 'Suggests a label, lets the user confirm it and binds it to the record.'),
    'ac_pdp': ('ApplicationComponent', 'Policy decision service', 'Evaluates the security policy; a copy runs on each edge node.'),
    'ac_guard': ('ApplicationComponent', 'Cross-domain guard', 'The only route between the national and mission networks. Checks the label, removes fields that may not be released, and passes or holds the record.'),
    'ac_iam': ('ApplicationComponent', 'Federated identity service', 'Trusts identities issued by each partner nation.'),
    'ac_audit': ('ApplicationComponent', 'Security monitoring', 'Collects audit records and alerts on unusual access.'),
    'do_label': ('DataObject', 'Confidentiality label', 'Policy, level and release categories. The values in this model are samples.'),
    'do_policy': ('DataObject', 'Machine-readable policy', 'The security policy as rules that services can evaluate.'),
    'do_audit': ('DataObject', 'Audit record', 'Who asked for what, the decision and the reason.'),
}

PROPERTIES = {
    'c_ctrl': {'Priority': 'Must', 'Source': 'Cyber Centre ITSP.10.033; NIST SP 800-53 Rev. 5 (Release 5.2.0)'},
    'c_supplier': {'Priority': 'Must', 'Source': '32 CFR 170; Class Deviation 2026-O0025 Rev. 3; CPCSC; ITSP.10.171'},
    'c_fmn': {'Priority': 'Should', 'Source': 'NATO FMN'},
    'rq_label': {'Priority': 'Must', 'Source': 'STANAG 4774; STANAG 4778'},
    'rq_access': {'Priority': 'Must', 'Source': 'NIST SP 800-207'},
    'rq_audit': {'Priority': 'Must', 'Source': 'ITSP.10.033 and NIST SP 800-53, AU family'},
    'rq_offline': {'Priority': 'Must', 'Source': 'Disconnection principle'},
    'rq_age': {'Priority': 'Must', 'Source': 'Supply status outcome'},
    'do_audit': {'Classification': 'Sample label: National', 'Data owner': 'Security authority', 'Retention': '5 years'},
    'ac_label': {'Building block': 'ABB'},
    'ac_pdp': {'Building block': 'ABB'},
    'ac_guard': {'Building block': 'ABB'},
    'ac_iam': {'Building block': 'ABB'},
    'ac_audit': {'Building block': 'SBB'},
}

RELATIONSHIPS = [
    R('id-rel-401', 'rq_label', 'Realization', 'p_data'),
    R('id-rel-402', 'rq_access', 'Realization', 'p_data'),
    R('id-rel-403', 'rq_audit', 'Association', 'c_ctrl'),
    R('id-rel-404', 'rq_access', 'Association', 'c_ctrl'),
    R('id-rel-405', 'rq_offline', 'Realization', 'p_offline'),
    R('id-rel-406', 'rq_age', 'Realization', 'o_fresh'),
    R('id-rel-407', 'rq_label', 'Influence', 'rq_auto', influence='+'),
    R('id-rel-408', 'drv_threat', 'Association', 'c_ctrl'),
    R('id-rel-409', 'drv_threat', 'Association', 'c_supplier'),
    R('id-rel-410', 'stk_sec', 'Association', 'c_ctrl'),
    R('id-rel-411', 'ac_label', 'Realization', 'as_label'),
    R('id-rel-412', 'ac_pdp', 'Realization', 'as_decide'),
    R('id-rel-413', 'as_label', 'Serving', 'ac_field'),
    R('id-rel-414', 'as_label', 'Serving', 'ac_picture'),
    R('id-rel-415', 'as_decide', 'Serving', 'ac_picture'),
    R('id-rel-416', 'as_decide', 'Serving', 'ac_guard'),
    R('id-rel-417', 'as_decide', 'Serving', 'ac_gateway'),
    R('id-rel-419', 'ac_label', 'Realization', 'rq_label'),
    R('id-rel-420', 'ac_pdp', 'Realization', 'rq_access'),
    R('id-rel-421', 'ac_guard', 'Realization', 'rq_auto'),
    R('id-rel-422', 'ac_audit', 'Realization', 'rq_audit'),
    R('id-rel-423', 'ac_picture', 'Flow', 'ac_guard', name='labelled supply status'),
    R('id-rel-424', 'ac_guard', 'Flow', 'ac_gateway', name='releasable summary'),
    R('id-rel-425', 'ac_guard', 'Access', 'do_release', access='Write'),
    R('id-rel-426', 'ac_guard', 'Access', 'do_status', access='Read'),
    R('id-rel-427', 'ac_label', 'Access', 'do_label', access='Write'),
    R('id-rel-428', 'ac_pdp', 'Access', 'do_label', access='Read'),
    R('id-rel-429', 'ac_pdp', 'Access', 'do_policy', access='Read'),
    R('id-rel-430', 'do_policy', 'Realization', 'bo_policy'),
    R('id-rel-431', 'ac_iam', 'Flow', 'ac_pdp', name='identity and clearance'),
    R('id-rel-432', 'ac_guard', 'Flow', 'ac_audit', name='release decisions'),
    R('id-rel-433', 'ac_pdp', 'Flow', 'ac_audit', name='access decisions'),
    R('id-rel-434', 'ac_audit', 'Access', 'do_audit', access='ReadWrite'),
    R('id-rel-435', 'do_release', 'Aggregation', 'do_label'),
    R('id-rel-436', 'do_status', 'Aggregation', 'do_label'),
    R('id-rel-437', 'do_request', 'Aggregation', 'do_label'),
    R('id-rel-438', 'ac_pdp', 'Realization', 'cap_dcs'),
    R('id-rel-439', 'as_decide', 'Serving', 'bp_release'),
    R('id-rel-440', 'as_label', 'Serving', 'ac_ready'),
    R('id-rel-441', 'as_decide', 'Serving', 'ac_ready'),
    R('id-rel-442', 'ac_pdp', 'Realization', 'rq_agg'),
    R('id-rel-443', 'drv_threat', 'Association', 'rq_agg'),
    R('id-rel-444', 'ac_audit', 'Realization', 'as_detect'),
    R('id-rel-445', 'rq_access', 'Association', 'rk_partner'),
    R('id-rel-446', 'ac_audit', 'Realization', 'rq_integrity'),
    R('id-rel-447', 'ac_iam', 'Realization', 'rq_revoke'),
    R('id-rel-448', 'ac_audit', 'Flow', 'ac_orch', name='confirmed alerts'),
    R('id-rel-449', 'ac_iam', 'Realization', 'as_acct'),
]
