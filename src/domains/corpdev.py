"""Corporate development domain.

The acquisition of Tamarack Air and the separation of the loyalty business.

Elements: key -> (ArchiMate type, name, documentation).
Relationships carry their exchange-format ID explicitly, so entries can be added,
moved between domains or deleted without renumbering anything.
"""
from ._base import R

LABEL = 'Corporate development'
DESCRIPTION = 'The acquisition of Tamarack Air and the separation of the loyalty business.'

ELEMENTS = {
    'c_merger': ('Constraint', 'Merger review conditions & no gun-jumping', 'No operational integration or exchange of competitively sensitive data before close; undertakings agreed with authorities apply after close.'),
    'c_tsa': ('Constraint', 'Transitional services agreement terms', 'SkyArc runs loyalty systems for ArcPoints at cost plus margin, with service levels, for at most 18 months.'),
    'rq_cleanroom': ('Requirement', 'Clean-team analysis before close', 'Only a ring-fenced clean team sees Tamarack commercial data before close, and only in aggregated form.'),
    'rq_dayone': ('Requirement', 'Day 1 continuity for both airlines', 'Customers of both brands can buy, change, check in and fly on Day 1 without a customer-facing cutover.'),
    'rq_tsaexit': ('Requirement', 'Exit plan for every TSA service', 'Each transitional service has an owner, an exit date, a tested migration and a fallback.'),
    'ba_acq': ('BusinessActor', 'Tamarack Air (acquired airline)', 'Fictional regional and leisure carrier acquired by SkyArc; a subsidiary until the operations are merged.'),
    'ba_imo': ('BusinessActor', 'Integration management office', 'Runs the separation and integration programmes, Day 1 readiness and synergy tracking.'),
    'br_tsaprov': ('BusinessRole', 'Transitional service provider', 'Runs services for the other party for a fixed period after the separation.'),
    'ct_tsa': ('Contract', 'Loyalty transitional services agreement', 'SkyArc operates the loyalty platform, identity and data services for ArcPoints until exit.'),
    'bp_carve': ('BusinessProcess', 'Separate the loyalty business', 'Split people, contracts, data and systems; stand up ArcPoints; run and exit the TSA.'),
    'bp_cleanteam': ('BusinessProcess', 'Run clean-team analysis', 'Ring-fenced pre-close analysis of overlaps and synergies on aggregated data.'),
    'bp_pmi': ('BusinessProcess', 'Integrate the acquired airline', 'From Day 1 coexistence through cohort migration to one operation and one order platform.'),
    'bo_tsasched': ('BusinessObject', 'TSA service schedule & exit plan', 'Every transitional service with its price, service level, owner and exit date.'),
    'bo_synergy': ('BusinessObject', 'Synergy tracker', 'Synergy case by lever, owner and month, reported to the board.'),
    'ac_cleanroom': ('ApplicationComponent', 'Data clean room', "Privacy-preserving matching of hashed passenger and member records for joint marketing, and the clean team's pre-close analysis."),
    'ac_acqpss': ('ApplicationComponent', 'Tamarack PSS & DCS (to be retired)', "The acquired airline's reservations, inventory and departure control, kept running until cohort migration ends."),
    'ac_acqops': ('ApplicationComponent', 'Tamarack ops, crew & MRO systems', 'Operations control, crew and maintenance systems of the acquired airline.'),
    'ac_migr': ('ApplicationComponent', 'PNR & order migration factory', 'Converts Tamarack bookings and tickets into SkyArc orders, cohort by cohort, with reconciliation.'),
    'do_acqpnr': ('DataObject', 'Tamarack bookings & tickets', "PNRs, tickets and EMDs held in the acquired airline's PSS until migrated."),
    'do_xref': ('DataObject', 'Carrier, code & identity cross-reference', 'Maps Tamarack flight numbers, fare codes, aircraft and customer IDs to SkyArc keys.'),
    'bc_group': ('BusinessCollaboration', 'SkyArc group (after close)', 'SkyArc and Tamarack Air operating as one group until the operations merge.'),
}

PROPERTIES = {
    'do_acqpnr': {'Classification': 'Personal', 'Data owner': 'Commercial director', 'Retention': 'Until migrated, then 7 years archived'},
    'do_xref': {'Classification': 'Internal', 'Data owner': 'Chief Data Officer', 'Retention': 'Life of merged airline'},
    'rq_cleanroom': {'Priority': 'Must', 'Source': 'Merger review rules (no gun-jumping)'},
    'rq_dayone': {'Priority': 'Must', 'Source': 'Acquisition integration plan'},
    'rq_tsaexit': {'Priority': 'Must', 'Source': 'Transitional services agreement'},
    'c_merger': {'Priority': 'Must', 'Source': 'Competition law (merger review)'},
    'c_tsa': {'Priority': 'Must', 'Source': 'Transitional services agreement'},
    'ac_cleanroom': {'Building block': 'ABB'},
    'ac_acqpss': {'Building block': 'ABB'},
    'ac_acqops': {'Building block': 'ABB'},
    'ac_migr': {'Building block': 'ABB'},
}

RELATIONSHIPS = [
    R('id-rel-887', 'c_merger', 'Aggregation', 'rq_cleanroom'),
    R('id-rel-888', 'c_tsa', 'Aggregation', 'rq_tsaexit'),
    R('id-rel-893', 'rq_dayone', 'Realization', 'o_onepss'),
    R('id-rel-895', 'rq_tsaexit', 'Realization', 'o_tsaexit'),
    R('id-rel-896', 'rq_cleanroom', 'Realization', 'g_synergy'),
    R('id-rel-905', 'ba_acq', 'Association', 'res_acqfleet'),
    R('id-rel-911', 'br_tsaprov', 'Serving', 'ba_loyco'),
    R('id-rel-915', 'ct_tsa', 'Association', 'ba_airline'),
    R('id-rel-916', 'ct_tsa', 'Association', 'ba_loyco'),
    R('id-rel-917', 'ct_tsa', 'Aggregation', 'bo_tsasched'),
    R('id-rel-918', 'ct_tsa', 'Realization', 'c_tsa'),
    R('id-rel-923', 'ba_imo', 'Assignment', 'bp_carve'),
    R('id-rel-924', 'ba_imo', 'Assignment', 'bp_pmi'),
    R('id-rel-925', 'ba_imo', 'Assignment', 'bp_cleanteam'),
    R('id-rel-926', 'bp_cleanteam', 'Triggering', 'bp_pmi'),
    R('id-rel-927', 'bp_pmi', 'Access', 'bo_synergy', access='Write'),
    R('id-rel-928', 'bp_carve', 'Access', 'bo_tsasched', access='Write'),
    R('id-rel-929', 'bp_pmi', 'Realization', 'rq_dayone'),
    R('id-rel-930', 'bp_carve', 'Realization', 'rq_loysep'),
    R('id-rel-931', 'bp_cleanteam', 'Realization', 'rq_cleanroom'),
    R('id-rel-944', 'ac_cleanroom', 'Realization', 'rq_cleanroom'),
    R('id-rel-945', 'ac_cleanroom', 'Serving', 'bp_cleanteam'),
    R('id-rel-947', 'ac_acqpss', 'Access', 'do_acqpnr', access='ReadWrite'),
    R('id-rel-948', 'ac_migr', 'Access', 'do_acqpnr', access='Read'),
    R('id-rel-949', 'ac_migr', 'Flow', 'ac_order', name='migrated orders by cohort'),
    R('id-rel-950', 'ac_migr', 'Access', 'do_xref', access='Read'),
    R('id-rel-952', 'ac_acqpss', 'Flow', 'ac_intcp', name='Tamarack booking events'),
    R('id-rel-953', 'ac_acqops', 'Flow', 'ac_ops', name='Tamarack flight status'),
    R('id-rel-955', 'ac_migr', 'Serving', 'bp_pmi'),
    R('id-rel-966', 'ba_imo', 'Assignment', 'wp_mna'),
    R('id-rel-1103', 'bc_group', 'Aggregation', 'ba_airline'),
    R('id-rel-1104', 'bc_group', 'Aggregation', 'ba_acq'),
]
