"""Relief logistics segment.

The operational thread: a relief unit asks for supplies, with or without a link, and gets them.

Elements: key -> (ArchiMate type, name, documentation).
Relationships carry their exchange-format ID explicitly, so entries can be added,
moved between segments or deleted without renumbering anything.
"""
from archikit import R

LABEL = 'Relief logistics'
DESCRIPTION = 'The operational thread: a relief unit asks for supplies, with or without a link, and gets them.'

ELEMENTS = {
    'ba_unit': ('BusinessActor', 'Relief unit', 'A deployed team running a distribution point.'),
    'ba_lcc': ('BusinessActor', 'Logistics coordination centre', 'Runs the supply picture and assigns stock and transport.'),
    'br_clerk': ('BusinessRole', 'Supply clerk', 'Counts stock and raises requests.'),
    'br_planner': ('BusinessRole', 'Supply planner', 'Matches requests to stock and transport.'),
    'be_low': ('BusinessEvent', 'Stock falls below its threshold', 'Starts a resupply.'),
    'bp_resupply': ('BusinessProcess', 'Resupply a relief unit', 'The operational activity thread the first increment supports.'),
    'bp_request': ('BusinessProcess', 'Request supplies', 'Works on the tablet without a link.'),
    'bp_update': ('BusinessProcess', 'Update the supply picture', 'Merge reports from every site and show how old each one is.'),
    'bp_decide': ('BusinessProcess', 'Prioritize & allocate', 'Choose the stock, transport and priority.'),
    'bp_move': ('BusinessProcess', 'Move supplies', 'Load, move and hand over.'),
    'bp_confirm': ('BusinessProcess', 'Confirm receipt', 'Close the request and correct the stock count.'),
    'bs_picture': ('BusinessService', 'Supply picture', 'Current supply status with its age and confidence.'),
    'bo_request': ('BusinessObject', 'Supply request', 'What is needed, where, how many and by when.'),
    'bo_status': ('BusinessObject', 'Supply status', 'Stock held and on the way, by site.'),
    'as_request': ('ApplicationService', 'Request & stock reporting', 'Create requests and counts on or off line.'),
    'as_picture': ('ApplicationService', 'Supply picture query', 'Search and map supply status.'),
    'ac_field': ('ApplicationComponent', 'Field supply app', 'Tablet app that keeps its own data and works without a link.'),
    'ac_picture': ('ApplicationComponent', 'Supply picture service', 'Merges reports, keeps their history and flags old data.'),
    'ac_nls': ('ApplicationComponent', 'National logistics system', 'Existing system of record for stock and transport.'),
    'do_request': ('DataObject', 'Labelled supply request', 'Supply request with its confidentiality label.'),
    'do_status': ('DataObject', 'Labelled supply status', 'Supply status with its label, source and time of report.'),
}

PROPERTIES = {
    'do_request': {'Classification': 'Sample label: Mission', 'Data owner': 'Logistics coordination centre', 'Retention': '2 years'},
    'do_status': {'Classification': 'Sample label: Mission or National', 'Data owner': 'Logistics coordination centre', 'Retention': '2 years'},
    'ac_field': {'Building block': 'SBB'},
    'ac_picture': {'Building block': 'SBB'},
    'ac_nls': {'Building block': 'SBB'},
}

RELATIONSHIPS = [
    R('id-rel-201', 'br_clerk', 'Assignment', 'bp_request'),
    R('id-rel-202', 'br_clerk', 'Assignment', 'bp_confirm'),
    R('id-rel-203', 'ba_unit', 'Assignment', 'br_clerk'),
    R('id-rel-204', 'ba_lcc', 'Assignment', 'br_planner'),
    R('id-rel-205', 'br_planner', 'Assignment', 'bp_update'),
    R('id-rel-206', 'br_planner', 'Assignment', 'bp_decide'),
    R('id-rel-207', 'ba_lcc', 'Assignment', 'bp_move'),
    R('id-rel-208', 'bp_resupply', 'Composition', 'bp_request'),
    R('id-rel-209', 'bp_resupply', 'Composition', 'bp_update'),
    R('id-rel-210', 'bp_resupply', 'Composition', 'bp_decide'),
    R('id-rel-211', 'bp_resupply', 'Composition', 'bp_move'),
    R('id-rel-212', 'bp_resupply', 'Composition', 'bp_confirm'),
    R('id-rel-213', 'be_low', 'Triggering', 'bp_request'),
    R('id-rel-214', 'bp_request', 'Triggering', 'bp_update'),
    R('id-rel-215', 'bp_update', 'Triggering', 'bp_decide'),
    R('id-rel-216', 'bp_decide', 'Triggering', 'bp_move'),
    R('id-rel-217', 'bp_move', 'Triggering', 'bp_confirm'),
    R('id-rel-218', 'bp_resupply', 'Realization', 'bs_picture'),
    R('id-rel-219', 'bp_resupply', 'Realization', 'cap_demand'),
    R('id-rel-220', 'bp_move', 'Realization', 'cap_dist'),
    R('id-rel-221', 'bs_picture', 'Serving', 'ba_unit'),
    R('id-rel-222', 'bs_picture', 'Serving', 'ba_partner'),
    R('id-rel-223', 'bp_request', 'Access', 'bo_request', access='Write'),
    R('id-rel-224', 'bp_update', 'Access', 'bo_status', access='ReadWrite'),
    R('id-rel-225', 'bp_decide', 'Access', 'bo_status', access='Read'),
    R('id-rel-226', 'bp_confirm', 'Access', 'bo_status', access='Write'),
    R('id-rel-227', 'do_request', 'Realization', 'bo_request'),
    R('id-rel-228', 'do_status', 'Realization', 'bo_status'),
    R('id-rel-229', 'as_request', 'Serving', 'bp_request'),
    R('id-rel-230', 'as_request', 'Serving', 'bp_confirm'),
    R('id-rel-231', 'as_picture', 'Serving', 'bp_update'),
    R('id-rel-232', 'as_picture', 'Serving', 'bp_decide'),
    R('id-rel-233', 'ac_field', 'Realization', 'as_request'),
    R('id-rel-234', 'ac_picture', 'Realization', 'as_picture'),
    R('id-rel-235', 'ac_field', 'Access', 'do_request', access='ReadWrite'),
    R('id-rel-236', 'ac_picture', 'Access', 'do_status', access='ReadWrite'),
    R('id-rel-237', 'ac_field', 'Flow', 'ac_picture', name='requests and counts, when a link is up'),
    R('id-rel-238', 'ac_nls', 'Flow', 'ac_picture', name='stock and transport records'),
    R('id-rel-239', 'ac_picture', 'Realization', 'cap_vis'),
    R('id-rel-240', 'ac_field', 'Realization', 'rq_offline'),
    R('id-rel-241', 'ac_picture', 'Realization', 'rq_age'),
    R('id-rel-242', 'ac_picture', 'Flow', 'ac_ready', name='supplies held'),
    R('id-rel-243', 'ac_nls', 'Flow', 'sb_erp', name='goods received and stock value'),
]
