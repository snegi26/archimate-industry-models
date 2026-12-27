"""Payments segment of the Larkwater Bank model."""
from archikit import R

LABEL = "Payments"
DESCRIPTION = "Paying the loan out."

# key -> (ArchiMate type, name, documentation)
ELEMENTS = {
    "ac_payhub": ("ApplicationComponent", "Payment hub", "Chooses the rail, sends the payment and tracks its status."),
    "as_pay": ("ApplicationService", "Payout service", "Pay an amount to a verified account and confirm the result."),
    "as_rtr": ("ApplicationService", "Real-Time Rail",
        "External service run by Payments Canada for instant, irrevocable payments. Launched in late 2026 "
        "with an initial limit of CAD 100,000 per transaction."),
    "do_pay": ("DataObject", "Payout instruction", "Payer, payee, amount, rail and status."),
    "sd_disb": ("BusinessFunction", "Disbursement", "BIAN service domain. Releases funds for a product."),
    "sd_payinit": ("BusinessFunction", "Payment Order Initiation",
        "BIAN service domain. Captures and starts a payment order."),
}

PROPERTIES = {
    "do_pay": {
        "Classification": "Personal",
        "Data owner": "Head of payments",
        "Retention": "7 years (sample)",
    },
    "ac_payhub": {
        "Building block": "ABB",
    },
    "sd_disb": {
        "BIAN evidence": "Listed in Service Landscape v10.0",
    },
    "sd_payinit": {
        "BIAN evidence": "Renamed from Payment Initiation in v14.0",
    },
}

# Each relationship sits in the segment of its source element.
RELATIONSHIPS = [
    R("id-rel-401", "ac_payhub", "Realization", "as_pay"),
    R("id-rel-402", "as_pay", "Serving", "bp_fund"),
    R("id-rel-403", "ac_payhub", "Access", "do_pay", access="ReadWrite"),
    R("id-rel-404", "ac_payhub", "Realization", "rq_instant"),
    R("id-rel-405", "ac_payhub", "Serving", "sd_disb"),
    R("id-rel-406", "ac_payhub", "Serving", "sd_payinit"),
    R("id-rel-407", "as_rtr", "Serving", "ac_payhub"),
    R("id-rel-408", "sd_disb", "Realization", "cap_fulfil"),
    R("id-rel-409", "sd_payinit", "Realization", "cap_pay"),
]
