"""People domain.

Hire to retire: the worker record, core HR and the flows that feed identity and crew systems.

Elements: key -> (ArchiMate type, name, documentation).
Relationships carry their exchange-format ID explicitly, so entries can be added,
moved between domains or deleted without renumbering anything.
"""
from ._base import R

LABEL = 'People'
DESCRIPTION = 'Hire to retire: the worker record, core HR and the flows that feed identity and crew systems.'

ELEMENTS = {
    'ba_people': ('BusinessActor', 'People division', 'Owns hiring, worker data, organisation structure and pay for staff and crew.'),
    'bp_h2r': ('BusinessProcess', 'Manage the worker lifecycle', 'Hire, onboard, change role or base, and exit staff and crew.'),
    'be_jml': ('BusinessEvent', 'Joiner, mover or leaver', 'A hire, transfer or exit recorded in core HR; it drives access and crew records downstream.'),
    'ac_hcm': ('ApplicationComponent', 'Core HR (HCM)', 'Architecture building block: worker records, organisation structure and lifecycle events.'),
    'ac_sf': ('ApplicationComponent', 'SAP SuccessFactors Employee Central', 'Solution building block for core HR and the system of record for every worker.'),
    'as_worker': ('ApplicationService', 'Worker record service', 'Publishes worker data and joiner, mover and leaver events to other systems.'),
    'do_worker': ('DataObject', 'Worker record', 'Identity, job, organisation, base, cost centre and employment status of each employee and contractor.'),
}

PROPERTIES = {
    'ac_hcm': {'Building block': 'ABB'},
    'ac_sf': {'Building block': 'SBB'},
    'do_worker': {'Classification': 'Confidential (personal data)', 'Data owner': 'Chief people officer', 'Retention': 'Employment plus 7 years'},
}

RELATIONSHIPS = [
    R('id-rel-1403', 'bp_h2r', 'Realization', 'cap_h2r'),
    R('id-rel-1406', 'ba_people', 'Assignment', 'bp_h2r'),
    R('id-rel-1408', 'bp_h2r', 'Triggering', 'be_jml'),
    R('id-rel-1409', 'bp_h2r', 'Access', 'do_worker', accessType='Write'),
    R('id-rel-1411', 'ac_sf', 'Specialization', 'ac_hcm'),
    R('id-rel-1414', 'ac_hcm', 'Realization', 'as_worker'),
    R('id-rel-1417', 'as_worker', 'Serving', 'bp_h2r'),
    R('id-rel-1420', 'ac_hcm', 'Access', 'do_worker', accessType='Write'),
    R('id-rel-1439', 'ac_sf', 'Flow', 'ss_iam', name='joiner, mover and leaver events'),
    R('id-rel-1440', 'ac_sf', 'Flow', 'ac_crew', name='crew master data: base, rank, contract'),
    R('id-rel-1441', 'ac_sf', 'Flow', 'ac_s4', name='cost centres and employee vendors'),
    R('id-rel-1448', 'be_jml', 'Association', 'rq_sorworker'),
    R('id-rel-1449', 'ac_sf', 'Realization', 'rq_sorworker'),
]
