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
    'bp_r2r': ('BusinessProcess', 'Close the books', 'Post journals from revenue accounting and procurement, close the month and report.'),
    'bp_p2p': ('BusinessProcess', 'Buy and pay suppliers', 'Requisition, order, receive, match the invoice and pay.'),
    'ac_erp': ('ApplicationComponent', 'ERP (finance & procurement)', 'Architecture building block: general ledger, controlling, procurement and payables.'),
    'ac_s4': ('ApplicationComponent', 'SAP S/4HANA Cloud Private Edition', 'Solution building block for the ERP, run by SAP under a RISE with SAP subscription.'),
    'ac_btp': ('ApplicationComponent', 'SAP Business Technology Platform (extensions)', 'Where airline-specific ERP and HR extensions live, outside the standard core, using released APIs.'),
    'as_gl': ('ApplicationService', 'General ledger & financial close', 'Posts journals and supports the monthly close.'),
    'as_proc': ('ApplicationService', 'Purchasing & payables', 'Purchase orders, goods receipt, invoice matching and supplier payment.'),
    'do_journal': ('DataObject', 'Journal entry', 'Summarised revenue, settlement and payroll postings to the general ledger.'),
    'do_po': ('DataObject', 'Purchase order & supplier invoice', 'Fuel, parts and service purchases with their matched invoices.'),
    'ba_sap': ('BusinessActor', 'SAP (vendor)', 'Supplier of the ERP and core HR software and the cloud services that run them.'),
    'ct_sap': ('Contract', 'SAP cloud subscription (RISE with SAP & SuccessFactors)', 'One vendor agreement covering both services: service levels, data location, audit rights and exit.'),
    'n_sap_pce': ('Node', 'SAP-managed private cloud (S/4HANA)', 'Vendor-run hosting outside the SkyArc Azure boundary, in an SAP Canadian data centre.'),
    'n_sap_sf': ('Node', 'SAP SuccessFactors SaaS tenant', 'Vendor-run multi-tenant service outside the SkyArc Azure boundary, in an SAP Canadian data centre.'),
    'ac_legacyerp': ('ApplicationComponent', 'Legacy on-premises finance & HR systems', 'Ageing ERP and HR packages in the airline data centre, retired by WP12.'),
}

PROPERTIES = {
    'do_acct': {'Classification': 'Personal', 'Data owner': 'Finance director', 'Retention': '10 years (tax and audit)'},
    'ac_pay': {'Building block': 'ABB'},
    'ac_settle': {'Building block': 'ABB'},
    'ac_erp': {'Building block': 'ABB'},
    'ac_s4': {'Building block': 'SBB'},
    'ac_btp': {'Building block': 'SBB'},
    'ac_legacyerp': {'Building block': 'SBB'},
    'n_sap_pce': {'Building block': 'SBB'},
    'n_sap_sf': {'Building block': 'SBB'},
    'do_journal': {'Classification': 'Internal', 'Data owner': 'Chief financial officer', 'Retention': '10 years'},
    'do_po': {'Classification': 'Internal', 'Data owner': 'Chief procurement officer', 'Retention': '10 years'},
    'ct_sap': {'Service level': 'Availability, support and recovery targets per SAP service description (sample)', 'Data location': 'SAP data centres in Canada for both services; EU staff data under GDPR transfer terms', 'Audit rights': "SAP's independent audit reports (SOC 1, SOC 2) plus contractual audit clauses", 'Exit terms': 'Data export in standard formats and an assisted exit period (sample)'},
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
    R('id-rel-1401', 'bp_r2r', 'Realization', 'cap_r2r'),
    R('id-rel-1402', 'bp_p2p', 'Realization', 'cap_p2p'),
    R('id-rel-1404', 'ba_fin', 'Assignment', 'bp_r2r'),
    R('id-rel-1405', 'ba_fin', 'Assignment', 'bp_p2p'),
    R('id-rel-1407', 'bp_settle', 'Triggering', 'bp_r2r'),
    R('id-rel-1410', 'ac_s4', 'Specialization', 'ac_erp'),
    R('id-rel-1412', 'ac_erp', 'Realization', 'as_gl'),
    R('id-rel-1413', 'ac_erp', 'Realization', 'as_proc'),
    R('id-rel-1415', 'as_gl', 'Serving', 'bp_r2r'),
    R('id-rel-1416', 'as_proc', 'Serving', 'bp_p2p'),
    R('id-rel-1418', 'ac_erp', 'Access', 'do_journal', accessType='Write'),
    R('id-rel-1419', 'ac_erp', 'Access', 'do_po', accessType='Write'),
    R('id-rel-1421', 'ac_btp', 'Serving', 'ac_s4'),
    R('id-rel-1422', 'ac_btp', 'Serving', 'ac_sf'),
    R('id-rel-1423', 'ba_sap', 'Association', 'ct_sap', name='party to'),
    R('id-rel-1425', 'ct_sap', 'Association', 'ac_s4', name='covers'),
    R('id-rel-1426', 'ct_sap', 'Association', 'ac_sf', name='covers'),
    R('id-rel-1427', 'ct_sap', 'Association', 'ac_btp', name='covers'),
    R('id-rel-1428', 'ct_sap', 'Association', 'n_sap_pce', name='covers'),
    R('id-rel-1429', 'ct_sap', 'Association', 'n_sap_sf', name='covers'),
    R('id-rel-1430', 'ba_sap', 'Association', 'n_sap_pce', name='operates'),
    R('id-rel-1431', 'ba_sap', 'Association', 'n_sap_sf', name='operates'),
    R('id-rel-1432', 'n_sap_pce', 'Realization', 'ac_s4'),
    R('id-rel-1433', 'n_sap_sf', 'Realization', 'ac_sf'),
    R('id-rel-1436', 'ct_sap', 'Association', 'c_pipeda', name='data terms'),
    R('id-rel-1437', 'ct_sap', 'Association', 'c_gdpr', name='data terms'),
    R('id-rel-1442', 'ac_settle', 'Flow', 'ac_s4', name='revenue and settlement journals'),
    R('id-rel-1444', 'ac_s4', 'Flow', 'ac_mro', name='purchase orders and receipts'),
    R('id-rel-1445', 'ac_s4', 'Flow', 'ac_lake', name='finance data products'),
    R('id-rel-1450', 'ac_btp', 'Realization', 'rq_cleancore'),
    R('id-rel-1468', 'ac_legacyerp', 'Realization', 'as_gl'),
]
