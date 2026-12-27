"""Force readiness segment.

Whether a relief unit can go within its notice to move, why, and what to fix first.

Elements: key -> (ArchiMate type, name, documentation).
Relationships carry their exchange-format ID explicitly, so entries can be added,
moved between segments or deleted without renumbering anything.
"""
from archikit import R

LABEL = 'Force readiness'
DESCRIPTION = 'Whether a relief unit can go within its notice to move, why, and what to fix first.'

ELEMENTS = {
    'ba_rcell': ('BusinessActor', 'Readiness cell', 'Runs the readiness view and proposes which units to send.'),
    'br_ucmd': ('BusinessRole', 'Unit commander', 'Owns the rating of one unit.'),
    'br_analyst': ('BusinessRole', 'Readiness analyst', 'Checks the data, explains ratings and tracks the gaps.'),
    'be_order': ('BusinessEvent', 'Warning order received', 'Starts the notice-to-move clock.'),
    'bp_ready': ('BusinessProcess', 'Keep relief units ready', 'Runs every day, not once a month.'),
    'bp_collect': ('BusinessProcess', 'Collect status', 'Take the four pillars from the systems that own them.'),
    'bp_rate': ('BusinessProcess', 'Rate the unit', 'Apply the rating rules to each pillar and to the whole unit.'),
    'bp_judge': ('BusinessProcess', 'Confirm or override', 'The unit commander accepts the rating or changes it with a reason.'),
    'bp_gap': ('BusinessProcess', 'Fix the worst gap', 'Move people, repairs, training or stock to where they help most.'),
    'bp_select': ('BusinessProcess', 'Select units to send', 'Match the task and the notice to move with the units that are ready.'),
    'bs_ready': ('BusinessService', 'Readiness view', 'The rating of every unit, its age and the reason for it.'),
    'bo_rating': ('BusinessObject', 'Unit readiness rating', 'Rating for the unit and for each pillar, with the commander’s decision.'),
    'bo_ntm': ('BusinessObject', 'Notice to move', 'The time a unit has to be ready to leave, in hours or days.'),
    'bo_plan': ('BusinessObject', 'Gap action list', 'Each gap, its owner and the date it will close.'),
    'as_rate': ('ApplicationService', 'Rate and explain', 'Give a rating and list what drove it.'),
    'as_match': ('ApplicationService', 'Find ready units', 'List the units that can meet a task and its notice to move.'),
    'ac_ready': ('ApplicationComponent', 'Readiness service', 'Applies the rating rules, keeps history and stores overrides.'),
    'ac_hr': ('ApplicationComponent', 'Personnel system', 'Existing record of posts, people and availability.'),
    'ac_maint': ('ApplicationComponent', 'Maintenance system', 'Existing record of equipment, faults and repairs.'),
    'ac_train': ('ApplicationComponent', 'Training records system', 'Existing record of courses and exercises.'),
    'do_ready': ('DataObject', 'Labelled readiness record', 'Rating, inputs, rule version, override and label.'),
    'do_rules': ('DataObject', 'Rating rules', 'Versioned thresholds and weights, readable by the analyst and the service.'),
    'c_pets': ('Constraint', 'Four-pillar readiness model', 'Personnel, equipment, training and sustainment, as in the published Canadian force posture and readiness directive for 2024/2025. It sets bands at 90, 75 and 60 per cent and lets commanders override a calculated level. Valmere is fictional and adopts the model as a public reference.'),
    'rq_src': ('Requirement', 'Rate from source data, not typed reports', 'Each input comes from the system that owns it.'),
    'rq_why': ('Requirement', 'Show why a unit got its rating', 'The lowest pillar and the records behind it are one step away.'),
    'rq_over': ('Requirement', 'Keep every override and its reason', 'The calculated rating is kept beside the commander’s.'),
    'rq_agg': ('Requirement', 'Protect readiness data as a whole', 'Single records may be routine, but together they show what a force can and cannot do.'),
}

PROPERTIES = {
    'c_pets': {'Priority': 'Must', 'Source': 'CDS/DM Directive for CAF Force Posture and Readiness 2024/2025, Annex A'},
    'rq_src': {'Priority': 'Must', 'Source': 'Readiness view outcome'},
    'rq_why': {'Priority': 'Must', 'Source': 'Readiness goal'},
    'rq_over': {'Priority': 'Must', 'Source': 'Commander decision principle'},
    'rq_agg': {'Priority': 'Must', 'Source': 'Security authority'},
    'do_ready': {'Classification': 'Sample label: National', 'Data owner': 'Readiness cell', 'Retention': '5 years'},
    'do_rules': {'Classification': 'Sample label: National', 'Data owner': 'Readiness cell', 'Retention': 'Life of the service'},
    'ac_ready': {'Building block': 'SBB'},
    'ac_hr': {'Building block': 'SBB'},
    'ac_maint': {'Building block': 'SBB'},
    'ac_train': {'Building block': 'SBB'},
}

RELATIONSHIPS = [
    R('id-rel-701', 'ba_rcell', 'Assignment', 'br_analyst'),
    R('id-rel-702', 'br_analyst', 'Assignment', 'bp_collect'),
    R('id-rel-703', 'br_analyst', 'Assignment', 'bp_rate'),
    R('id-rel-704', 'br_ucmd', 'Assignment', 'bp_judge'),
    R('id-rel-705', 'br_ucmd', 'Assignment', 'bp_gap'),
    R('id-rel-706', 'ba_rcell', 'Assignment', 'bp_select'),
    R('id-rel-707', 'bp_ready', 'Composition', 'bp_collect'),
    R('id-rel-708', 'bp_ready', 'Composition', 'bp_rate'),
    R('id-rel-709', 'bp_ready', 'Composition', 'bp_judge'),
    R('id-rel-710', 'bp_ready', 'Composition', 'bp_gap'),
    R('id-rel-711', 'bp_ready', 'Composition', 'bp_select'),
    R('id-rel-712', 'bp_collect', 'Triggering', 'bp_rate'),
    R('id-rel-713', 'bp_rate', 'Triggering', 'bp_judge'),
    R('id-rel-714', 'bp_judge', 'Triggering', 'bp_gap'),
    R('id-rel-715', 'be_order', 'Triggering', 'bp_select'),
    R('id-rel-716', 'bp_ready', 'Realization', 'bs_ready'),
    R('id-rel-717', 'bp_ready', 'Realization', 'cap_assess'),
    R('id-rel-718', 'bs_ready', 'Serving', 'ba_lcc'),
    R('id-rel-719', 'bp_rate', 'Access', 'bo_rating', access='Write'),
    R('id-rel-720', 'bp_judge', 'Access', 'bo_rating', access='ReadWrite'),
    R('id-rel-721', 'bp_gap', 'Access', 'bo_plan', access='Write'),
    R('id-rel-722', 'bp_select', 'Access', 'bo_ntm', access='Read'),
    R('id-rel-723', 'bp_select', 'Access', 'bo_rating', access='Read'),
    R('id-rel-724', 'do_ready', 'Realization', 'bo_rating'),
    R('id-rel-725', 'as_rate', 'Serving', 'bp_rate'),
    R('id-rel-726', 'as_rate', 'Serving', 'bp_judge'),
    R('id-rel-727', 'as_match', 'Serving', 'bp_select'),
    R('id-rel-728', 'ac_ready', 'Realization', 'as_rate'),
    R('id-rel-729', 'ac_ready', 'Realization', 'as_match'),
    R('id-rel-730', 'ac_ready', 'Access', 'do_ready', access='ReadWrite'),
    R('id-rel-731', 'ac_ready', 'Access', 'do_rules', access='Read'),
    R('id-rel-732', 'ac_hr', 'Flow', 'ac_ready', name='personnel'),
    R('id-rel-733', 'ac_maint', 'Flow', 'ac_ready', name='equipment'),
    R('id-rel-734', 'ac_train', 'Flow', 'ac_ready', name='training'),
    R('id-rel-735', 'ac_ready', 'Realization', 'rq_src'),
    R('id-rel-736', 'ac_ready', 'Realization', 'rq_why'),
    R('id-rel-737', 'ac_ready', 'Realization', 'rq_over'),
    R('id-rel-738', 'do_rules', 'Realization', 'c_pets'),
    R('id-rel-739', 'rq_src', 'Realization', 'o_ready'),
    R('id-rel-740', 'rq_why', 'Realization', 'g_ready'),
    R('id-rel-741', 'rq_over', 'Realization', 'p_judge'),
    R('id-rel-742', 'rq_agg', 'Realization', 'p_data'),
    R('id-rel-743', 'stk_ready', 'Association', 'c_pets'),
]
