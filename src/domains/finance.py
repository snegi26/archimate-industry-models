"""Finance domain.

Payments, order accounting and settlement, points liability and revenue accounting.

Elements: key -> (ArchiMate type, name, documentation).
Relationships carry their exchange-format ID explicitly, so entries can be added,
moved between domains or deleted without renumbering anything.
"""
from ._base import R

LABEL = 'Finance'
DESCRIPTION = 'Payments, order accounting and settlement, points liability and revenue accounting.'

ELEMENTS = {
    'bp_pay': ('BusinessProcess', 'Take payment', 'Authorise and capture payment.'),
    'ac_pay': ('ApplicationComponent', 'Payment platform', 'Cards, wallets and fraud screening.'),
    'as_pay': ('ApplicationService', 'Payment service', 'Authorise, capture and refund.'),
    'bp_settle': ('BusinessProcess', 'Settle & audit', 'Pay compensation and refunds and keep an audit trail of every decision.'),
    'ac_settle': ('ApplicationComponent', 'Order accounting & settlement engine', 'Processes IATA ONE Order financial settlement, revenue recognition, interline billing and automated disruption payouts.'),
    'do_acct': ('DataObject', 'Order accounting & settlement record', 'Financial ledger entries, settlement status, taxes and refund/EU261 disbursements linked to each Order.'),
    'bo_liab': ('BusinessObject', 'Points liability & settlement statement', 'Points bought, redeemed and expired, settled monthly between SkyArc and ArcPoints.'),
    'ba_fin': ('BusinessActor', 'Finance division', 'Owns payments, revenue accounting and settlement.'),
    'bf_revacct': ('BusinessFunction', 'Revenue accounting function', 'Takes payment, accounts for orders and settles with partners.'),
}

PROPERTIES = {
    'do_acct': {'Classification': 'Personal', 'Data owner': 'Finance director', 'Retention': '10 years (tax and audit)'},
    'ac_pay': {'Building block': 'ABB'},
    'ac_settle': {'Building block': 'ABB'},
}

RELATIONSHIPS = [
    R('id-rel-107', 'bp_pay', 'Triggering', 'bp_order'),
    R('id-rel-141', 'ac_pay', 'Realization', 'as_pay'),
    R('id-rel-156', 'as_pay', 'Serving', 'bp_pay'),
    R('id-rel-167', 'ac_pay', 'Serving', 'ac_order'),
    R('id-rel-614', 'bp_settle', 'Triggering', 'be_done'),
    R('id-rel-616', 'bp_settle', 'Access', 'bo_order', access='ReadWrite'),
    R('id-rel-638', 'ac_settle', 'Realization', 'cap_settle'),
    R('id-rel-640', 'ac_pay', 'Flow', 'ac_settle', name='payment captures & refunds'),
    R('id-rel-641', 'ac_settle', 'Access', 'do_acct', access='ReadWrite'),
    R('id-rel-642', 'ac_settle', 'Serving', 'bp_settle'),
    R('id-rel-643', 'ac_pay', 'Realization', 'rq_pci'),
    R('id-rel-939', 'ac_settle', 'Access', 'do_accrual', access='Read'),
    R('id-rel-1118', 'ba_fin', 'Assignment', 'bf_revacct'),
    R('id-rel-1119', 'bf_revacct', 'Aggregation', 'bp_pay'),
    R('id-rel-1120', 'bf_revacct', 'Aggregation', 'bp_settle'),
    R('id-rel-1121', 'bf_revacct', 'Realization', 'cap_settle'),
]
