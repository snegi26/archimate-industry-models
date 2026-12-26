"""Coalition sharing segment.

How part of the supply picture is released to partner nations.

Elements: key -> (ArchiMate type, name, documentation).
Relationships carry their exchange-format ID explicitly, so entries can be added,
moved between segments or deleted without renumbering anything.
"""
from archikit import R

LABEL = 'Coalition sharing'
DESCRIPTION = 'How part of the supply picture is released to partner nations.'

ELEMENTS = {
    'ba_partner': ('BusinessActor', 'Partner nation relief cell', 'Plans its own supplies using what the force releases.'),
    'bc_coalition': ('BusinessCollaboration', 'Relief coalition', 'The nations working together in one relief operation.'),
    'br_release': ('BusinessRole', 'Release officer', 'Owns the release rules and decides the cases the rules cannot.'),
    'bp_release': ('BusinessProcess', 'Release information to partners', 'Automatic when label and policy agree, by a person when they do not.'),
    'ct_share': ('Contract', 'Information sharing arrangement', 'What may be shared, with whom, for how long and how it is handled.'),
    'bo_release': ('BusinessObject', 'Releasable supply summary', 'Stock and arrivals by area, without unit names or exact positions.'),
    'as_share': ('ApplicationService', 'Partner supply feed', 'Published interface to the releasable summary.'),
    'ac_gateway': ('ApplicationComponent', 'Partner gateway', 'Serves the feed on the mission network to authorized partner systems.'),
    'ac_psys': ('ApplicationComponent', 'Partner logistics system', 'Owned and run by a partner nation.'),
    'do_release': ('DataObject', 'Labelled supply summary', 'Releasable summary with its label bound to it.'),
    'rq_auto': ('Requirement', 'Release by rule within 5 minutes', 'A record whose label meets the policy is released without retyping.'),
    'rq_partner': ('Requirement', 'Partners join through a published interface', 'A new partner is connected without new code.'),
}

PROPERTIES = {
    'do_release': {'Classification': 'Sample label: Mission, releasable to partners', 'Data owner': 'Release officer', 'Retention': 'Duration of the operation'},
    'ac_gateway': {'Building block': 'SBB'},
    'rq_auto': {'Priority': 'Must', 'Source': 'Partner release outcome'},
    'rq_partner': {'Priority': 'Must', 'Source': 'Open standards principle; FMN'},
}

RELATIONSHIPS = [
    R('id-rel-301', 'bc_coalition', 'Aggregation', 'ba_partner'),
    R('id-rel-302', 'bc_coalition', 'Aggregation', 'ba_lcc'),
    R('id-rel-303', 'bc_coalition', 'Association', 'ct_share'),
    R('id-rel-304', 'br_release', 'Assignment', 'bp_release'),
    R('id-rel-305', 'bp_update', 'Triggering', 'bp_release'),
    R('id-rel-306', 'bp_release', 'Access', 'bo_release', access='Write'),
    R('id-rel-307', 'bp_release', 'Access', 'bo_status', access='Read'),
    R('id-rel-308', 'bp_release', 'Realization', 'cap_share'),
    R('id-rel-309', 'do_release', 'Realization', 'bo_release'),
    R('id-rel-310', 'as_share', 'Serving', 'ba_partner'),
    R('id-rel-311', 'ac_gateway', 'Realization', 'as_share'),
    R('id-rel-312', 'as_share', 'Serving', 'ac_psys'),
    R('id-rel-313', 'ac_gateway', 'Access', 'do_release', access='Read'),
    R('id-rel-314', 'ac_gateway', 'Realization', 'rq_partner'),
    R('id-rel-315', 'rq_auto', 'Realization', 'o_release'),
    R('id-rel-316', 'rq_partner', 'Realization', 'p_open'),
    R('id-rel-317', 'ct_share', 'Association', 'bp_release'),
    R('id-rel-318', 'rq_partner', 'Association', 'c_fmn'),
]
