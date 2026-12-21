"""Loyalty domain.

Loyalty programme business (ArcPoints after the spin-off): members, accrual and redemption, the partnership and data sharing agreements.

Elements: key -> (ArchiMate type, name, documentation).
Relationships carry their exchange-format ID explicitly, so entries can be added,
moved between domains or deleted without renumbering anything.
"""
from ._base import R

LABEL = 'Loyalty'
DESCRIPTION = 'Loyalty programme business (ArcPoints after the spin-off): members, accrual and redemption, the partnership and data sharing agreements.'

ELEMENTS = {
    'bs_loyalty': ('BusinessService', 'Loyalty earn & burn', 'Earn and spend miles.'),
    'ac_loy': ('ApplicationComponent', 'Loyalty platform', 'Frequent-flyer accounts and partner accruals.'),
    'c_cdsa': ('Constraint', 'Separate controllers for member data', 'After the spin-off SkyArc and ArcPoints are separate data controllers: sharing passenger and member data needs a contract, a lawful basis and consent (PIPEDA, Quebec Law 25, GDPR).'),
    'rq_loysep': ('Requirement', 'Separate loyalty data and systems by Day 1', 'Logical separation of member data, access rights and environments on the effective date, physical separation at TSA exit.'),
    'rq_loyapi': ('Requirement', 'Loyalty exchanges only via contracted APIs', 'No shared databases between airline and loyalty company; every exchange goes through versioned partner APIs.'),
    'ba_loyco': ('BusinessActor', 'ArcPoints Loyalty (spun-off company)', 'Fictional loyalty company that owns the programme, its members and its partners after the spin-off.'),
    'br_loyprov': ('BusinessRole', 'Loyalty programme provider', 'Operates the programme and sells points to the airline and other partners.'),
    'ct_cpa': ('Contract', 'Commercial partnership agreement', 'Ten-year agreement: points purchase price, redemption seat access, brand and data terms.'),
    'ct_dsa': ('Contract', 'Data sharing agreement', 'Which member and passenger data is shared, for what purpose, how consent and erasure are handled.'),
    'bs_points': ('BusinessService', 'Points accrual & redemption', 'Provided by ArcPoints to the airline and its customers under the partnership agreement.'),
    'ai_loyapi': ('ApplicationInterface', 'ArcPoints accrual & redemption API', 'Versioned partner API for earning, burning, member lookup and settlement.'),
    'do_member': ('DataObject', 'Loyalty member account', 'Member identity, tier, balance and consents; mastered by ArcPoints after the spin-off.'),
    'do_accrual': ('DataObject', 'Accrual & redemption transaction', 'Every earn and burn event with its points value, the basis for settlement.'),
    'as_points': ('ApplicationService', 'Points ledger service', 'Accrues, redeems and reports points balances through the partner API.'),
}

PROPERTIES = {
    'ac_loy': {'Owner (v6)': 'SkyArc under TSA, then ArcPoints', 'Building block': 'ABB'},
    'do_member': {'Classification': 'Personal', 'Data owner': 'ArcPoints (after spin-off)', 'Retention': 'Membership + 2 years'},
    'do_accrual': {'Classification': 'Confidential', 'Data owner': 'Finance director', 'Retention': '7 years'},
    'rq_loysep': {'Priority': 'Must', 'Source': 'Board decision: loyalty spin-off'},
    'rq_loyapi': {'Priority': 'Must', 'Source': 'Commercial partnership agreement'},
    'c_cdsa': {'Priority': 'Must', 'Source': 'Data sharing agreement'},
}

RELATIONSHIPS = [
    R('id-rel-089', 'bs_loyalty', 'Serving', 'br_cust'),
    R('id-rel-194', 'ac_loy', 'Realization', 'cap_loy'),
    R('id-rel-889', 'c_cdsa', 'Aggregation', 'rq_loysep'),
    R('id-rel-890', 'c_cdsa', 'Aggregation', 'rq_loyapi'),
    R('id-rel-891', 'c_cdsa', 'Association', 'c_pipeda'),
    R('id-rel-892', 'c_cdsa', 'Association', 'c_gdpr'),
    R('id-rel-894', 'rq_loysep', 'Realization', 'o_tsaexit'),
    R('id-rel-906', 'ba_loyco', 'Assignment', 'br_loyprov'),
    R('id-rel-907', 'br_loyprov', 'Assignment', 'bs_points'),
    R('id-rel-908', 'bs_points', 'Serving', 'ba_airline'),
    R('id-rel-909', 'bs_points', 'Serving', 'br_cust'),
    R('id-rel-912', 'ct_cpa', 'Association', 'ba_airline'),
    R('id-rel-913', 'ct_cpa', 'Association', 'ba_loyco'),
    R('id-rel-914', 'ct_cpa', 'Association', 'bs_points'),
    R('id-rel-919', 'ct_dsa', 'Association', 'ba_airline'),
    R('id-rel-920', 'ct_dsa', 'Association', 'ba_loyco'),
    R('id-rel-921', 'ct_dsa', 'Realization', 'rq_loyapi'),
    R('id-rel-933', 'ac_loy', 'Composition', 'ai_loyapi'),
    R('id-rel-934', 'ai_loyapi', 'Serving', 'ac_order'),
    R('id-rel-935', 'ai_loyapi', 'Serving', 'ac_offer'),
    R('id-rel-936', 'ai_loyapi', 'Serving', 'ac_agentgw'),
    R('id-rel-937', 'ac_loy', 'Access', 'do_member', access='ReadWrite'),
    R('id-rel-938', 'ac_loy', 'Access', 'do_accrual', access='Write'),
    R('id-rel-940', 'do_accrual', 'Realization', 'bo_liab'),
    R('id-rel-943', 'ac_loy', 'Flow', 'ac_cleanroom', name='hashed member IDs'),
    R('id-rel-1125', 'ac_loy', 'Realization', 'as_points'),
    R('id-rel-1126', 'as_points', 'Realization', 'bs_points'),
]
