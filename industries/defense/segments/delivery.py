"""Capability delivery segment.

The people, evidence and agreements that turn a mission need into a fielded increment.

Elements: key -> (ArchiMate type, name, documentation).
Relationships carry their exchange-format ID explicitly, so entries can be added,
moved between segments or deleted without renumbering anything.
"""
from archikit import R

LABEL = 'Capability delivery'
DESCRIPTION = 'The people, evidence and agreements that turn a mission need into a fielded increment.'

ELEMENTS = {
    'br_sponsor': ('BusinessRole', 'Capability sponsor', 'Owns the need and accepts that the increment meets it.'),
    'ba_team': ('BusinessActor', 'Integrated delivery team', 'Users, engineers, security assessors and buyers in one team.'),
    'ba_supplier': ('BusinessActor', 'Industry suppliers', 'Provide the field app, edge node and integration work.'),
    'br_assessor': ('BusinessRole', 'Security assessor', 'Checks evidence during the build.'),
    'br_ao': ('BusinessRole', 'Authorizing officer', 'Accepts the residual risk for the security authority.'),
    'bp_incr': ('BusinessProcess', 'Deliver a capability increment', 'One pass through the value stream.'),
    'bp_specify': ('BusinessProcess', 'Specify the increment', 'Outcomes, requirements and measures.'),
    'bp_build': ('BusinessProcess', 'Build & integrate', 'Short iterations tested with a relief unit.'),
    'bp_assess': ('BusinessProcess', 'Assess controls', 'Automated and manual checks against the control profile.'),
    'bp_authorize': ('BusinessProcess', 'Authorize for use', 'A time-limited decision with conditions.'),
    'bp_field': ('BusinessProcess', 'Field & train', 'Issue equipment, train units and hand over support.'),
    'bo_need': ('BusinessObject', 'Statement of need', 'The gap, the outcomes and how they are measured.'),
    'bo_evidence': ('BusinessObject', 'Assurance evidence pack', 'Control results, test reports and open risks.'),
    'bo_ato': ('BusinessObject', 'Authorization decision', 'Scope, conditions and expiry of the approval to operate.'),
    'ct_supply': ('Contract', 'Supplier agreement with cyber clauses', 'Sets the supplier cyber assessment level and incident reporting duties.'),
}

PROPERTIES = {
}

RELATIONSHIPS = [
    R('id-rel-101', 'br_sponsor', 'Assignment', 'bp_specify'),
    R('id-rel-102', 'ba_team', 'Assignment', 'bp_build'),
    R('id-rel-103', 'ba_supplier', 'Assignment', 'bp_build'),
    R('id-rel-104', 'br_assessor', 'Assignment', 'bp_assess'),
    R('id-rel-105', 'br_ao', 'Assignment', 'bp_authorize'),
    R('id-rel-106', 'ba_team', 'Assignment', 'bp_field'),
    R('id-rel-107', 'bp_incr', 'Composition', 'bp_specify'),
    R('id-rel-108', 'bp_incr', 'Composition', 'bp_build'),
    R('id-rel-109', 'bp_incr', 'Composition', 'bp_assess'),
    R('id-rel-110', 'bp_incr', 'Composition', 'bp_authorize'),
    R('id-rel-111', 'bp_incr', 'Composition', 'bp_field'),
    R('id-rel-112', 'bp_specify', 'Triggering', 'bp_build'),
    R('id-rel-113', 'bp_build', 'Triggering', 'bp_assess'),
    R('id-rel-114', 'bp_assess', 'Triggering', 'bp_authorize'),
    R('id-rel-115', 'bp_authorize', 'Triggering', 'bp_field'),
    R('id-rel-116', 'bp_incr', 'Realization', 'vs_need'),
    R('id-rel-117', 'bp_specify', 'Access', 'bo_need', access='Write'),
    R('id-rel-118', 'bp_build', 'Access', 'bo_need', access='Read'),
    R('id-rel-119', 'bp_assess', 'Access', 'bo_evidence', access='Write'),
    R('id-rel-120', 'bp_authorize', 'Access', 'bo_evidence', access='Read'),
    R('id-rel-121', 'bp_authorize', 'Access', 'bo_ato', access='Write'),
    R('id-rel-122', 'ba_supplier', 'Association', 'ct_supply'),
    R('id-rel-123', 'ct_supply', 'Realization', 'c_supplier'),
    R('id-rel-124', 'bo_evidence', 'Realization', 'c_ctrl'),
    R('id-rel-1345', 'bo_ato', 'Association', 'am_govern', name='evidence for'),
    R('id-rel-1346', 'ct_supply', 'Association', 'am_invest', name='evidence for'),
]
