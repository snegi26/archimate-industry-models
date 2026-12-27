"""Customer and channels segment of the Larkwater Bank model."""
from archikit import R

LABEL = "Customer and channels"
DESCRIPTION = "Customers, the channels and the party record."

# key -> (ArchiMate type, name, documentation)
ELEMENTS = {
    "ba_cust": ("BusinessActor", "Borrower", "An individual applying for a personal loan."),
    "bi_app": ("BusinessInterface", "Mobile and web banking", "Where the borrower applies, signs and tracks the loan."),
    "bs_loan": ("BusinessService", "Personal loan service", "Apply for, agree and receive an unsecured personal loan."),
    "pr_loan": ("Product", "Personal loan", "Fixed-rate, fixed-term unsecured loan. Sample product."),
    "bo_app": ("BusinessObject", "Loan application", "Amount, term, purpose, income and consent."),
    "ac_channel": ("ApplicationComponent", "Digital lending app", "Lending journey inside mobile and web banking."),
    "ac_party": ("ApplicationComponent", "Party and consent master",
        "One record per customer, with consents and their expiry."),
    "do_party": ("DataObject", "Party record", "Name, contact details, identifiers and consents."),
    "sd_party": ("BusinessFunction", "Party Reference Data Directory",
        "BIAN service domain. Maintains reference data about each party."),
    "sd_offer": ("BusinessFunction", "Customer Offer",
        "BIAN service domain. Orchestrates an offer from application to acceptance."),
    "ba_payer": ("BusinessActor", "Payer", "A customer sending money from their account."),
    "bs_pay": ("BusinessService", "Instant payment service",
        "Send money to another account at any hour and know the result."),
    "ac_payui": ("ApplicationComponent", "Digital payments app", "Payment journey inside mobile and web banking."),
    "sd_entitle": ("BusinessFunction", "Customer Access Entitlement",
        "BIAN service domain. Maintains what a customer may do through each channel."),
    "ba_holder": ("BusinessActor", "Account holder", "A customer who shares account data with a company they choose."),
    "ac_consentui": ("ApplicationComponent", "Sharing dashboard",
        "Shows who has access, to what and until when. One button stops it."),
    "as_consent": ("ApplicationService", "Consent service", "Record, check, renew and withdraw a consent."),
    "do_consent": ("DataObject", "Consent record",
        "Partner, accounts, data types, purpose, start, expiry and withdrawal."),
    "sd_consent": ("BusinessFunction", "Customer Consent",
        "BIAN service domain. Modelled here as keeping what a customer has agreed to."),
    "sd_partyauth": ("BusinessFunction", "Party Authentication",
        "BIAN service domain. Modelled here as proving who a customer is."),
}

PROPERTIES = {
    "do_party": {
        "Classification": "Personal",
        "Data owner": "Chief customer officer",
        "Retention": "Life of relationship plus 7 years (sample)",
    },
    "ac_channel": {
        "Building block": "SBB",
    },
    "ac_party": {
        "Building block": "ABB",
    },
    "sd_party": {
        "BIAN evidence": "Listed in Service Landscape v10.0",
    },
    "sd_offer": {
        "BIAN evidence": "Listed in Service Landscape v10.0",
    },
    "ac_payui": {
        "Building block": "SBB",
    },
    "sd_entitle": {
        "BIAN evidence": "Listed in Service Landscape v10.0",
    },
    "do_consent": {
        "Classification": "Personal",
        "Data owner": "Chief customer officer",
        "Retention": "5 years, as proposed in the draft regulations",
    },
    "ac_consentui": {
        "Building block": "ABB",
    },
    "sd_consent": {
        "BIAN evidence": "Added in v14.0",
    },
    "sd_partyauth": {
        "BIAN evidence": "Listed in Service Landscape v10.0",
    },
}

# Each relationship sits in the segment of its source element.
RELATIONSHIPS = [
    R("id-rel-101", "bs_loan", "Serving", "ba_cust"),
    R("id-rel-102", "bi_app", "Assignment", "bs_loan"),
    R("id-rel-103", "bi_app", "Serving", "ba_cust"),
    R("id-rel-104", "pr_loan", "Aggregation", "bs_loan"),
    R("id-rel-105", "pr_loan", "Aggregation", "bo_agree"),
    R("id-rel-106", "ac_channel", "Flow", "ac_los", name="application"),
    R("id-rel-107", "ac_channel", "Serving", "bi_app"),
    R("id-rel-108", "ac_party", "Access", "do_party", access="ReadWrite"),
    R("id-rel-109", "ac_party", "Serving", "ac_los"),
    R("id-rel-110", "ac_party", "Realization", "rq_consent"),
    R("id-rel-111", "ac_party", "Serving", "sd_party"),
    R("id-rel-112", "sd_party", "Realization", "cap_party"),
    R("id-rel-113", "sd_offer", "Realization", "cap_orig"),
    R("id-rel-694", "bs_pay", "Serving", "ba_payer"),
    R("id-rel-695", "bi_app", "Assignment", "bs_pay"),
    R("id-rel-696", "bi_app", "Serving", "ba_payer"),
    R("id-rel-697", "ac_payui", "Serving", "bi_app"),
    R("id-rel-698", "ac_payui", "Flow", "ac_payhub", name="instruction"),
    R("id-rel-699", "ac_party", "Realization", "as_payee"),
    R("id-rel-700", "ac_party", "Realization", "rq_payee"),
    R("id-rel-701", "ac_party", "Serving", "ac_payhub"),
    R("id-rel-702", "ac_party", "Serving", "sd_payee"),
    R("id-rel-703", "sd_entitle", "Realization", "cap_control"),
    R("id-rel-896", "ac_consentui", "Serving", "bi_app"),
    R("id-rel-897", "ac_consentui", "Flow", "ac_party", name="renew or withdraw"),
    R("id-rel-898", "ac_party", "Realization", "as_consent"),
    R("id-rel-899", "as_consent", "Serving", "bp_confirmshare"),
    R("id-rel-900", "as_consent", "Serving", "bp_manage"),
    R("id-rel-901", "ac_party", "Access", "do_consent", access="ReadWrite"),
    R("id-rel-902", "ac_party", "Realization", "rq_renew"),
    R("id-rel-903", "ac_party", "Serving", "ac_apigw"),
    R("id-rel-904", "ac_party", "Serving", "sd_consent"),
    R("id-rel-905", "sd_consent", "Realization", "cap_share"),
    R("id-rel-906", "sd_partyauth", "Realization", "cap_access"),
    R("id-rel-907", "bi_app", "Assignment", "bs_share"),
]
