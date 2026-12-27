"""Open banking segment of the Larkwater Bank model."""
from archikit import R

LABEL = "Open banking"
DESCRIPTION = "Sharing customer data with accredited partners, with consent."

# key -> (ArchiMate type, name, documentation)
ELEMENTS = {
    "ba_partner": ("BusinessActor", "Accredited partner",
        "A company that the Bank of Canada has accredited to receive customer data."),
    "bs_share": ("BusinessService", "Data sharing service",
        "Share chosen account data with a chosen company, for a limited time."),
    "be_dreq": ("BusinessEvent", "Data access requested",
        "A partner sends the customer to the bank to approve a request."),
    "be_shared": ("BusinessEvent", "Data released", "The partner has received the data agreed."),
    "bp_shareflow": ("BusinessProcess", "Share account data", "End-to-end process behind the value stream."),
    "bp_checkpartner": ("BusinessProcess", "Check the partner",
        "Confirm that the partner is listed and its status allows sharing."),
    "bp_signin": ("BusinessProcess", "Sign the customer in",
        "The customer signs in at the bank. The partner never sees the password."),
    "bp_confirmshare": ("BusinessProcess", "Confirm accounts", "The customer confirms the accounts, data and period."),
    "bp_release": ("BusinessProcess", "Release the data", "Send only what the consent covers."),
    "bp_manage": ("BusinessProcess", "Renew or withdraw", "The customer renews yearly or stops access at any time."),
    "ac_apigw": ("ApplicationComponent", "Open banking gateway",
        "Single entry for partners. Checks token, consent and rate limit on every call."),
    "ac_datasvc": ("ApplicationComponent", "Shared data store",
        "Read-only copy of the data in scope, so partner traffic never reaches the core."),
    "ac_partnerdir": ("ApplicationComponent", "Partner directory",
        "Local copy of partner status, keys and contacts, refreshed from the public registry."),
    "as_dataapi": ("ApplicationService", "Account data API",
        "Read-only accounts, balances and transactions, for at least 24 months. Follows the FDX standard."),
    "as_partner": ("ApplicationService", "Partner check service", "Return whether a partner may receive data now."),
    "as_registry": ("ApplicationService", "Public registry",
        "External Bank of Canada list of participants and their status."),
    "do_shared": ("DataObject", "Shared account data", "Accounts, balances and transactions in scope."),
    "do_partner": ("DataObject", "Partner entry", "Legal name, accreditation status, public keys and contacts."),
    "do_token": ("DataObject", "Access token",
        "Short-lived proof of what one partner may read, tied to that partner's key."),
    "sd_partner": ("BusinessFunction", "Partner Management",
        "BIAN service domain. Modelled here as checking and overseeing partners."),
}

PROPERTIES = {
    "do_shared": {
        "Classification": "Personal",
        "Data owner": "Chief customer officer",
        "Retention": "24 months available to share",
    },
    "do_partner": {
        "Classification": "Internal",
        "Data owner": "Head of open banking",
        "Retention": "5 years after exit (sample)",
    },
    "do_token": {
        "Classification": "Restricted",
        "Data owner": "Chief information security officer",
        "Retention": "10 minutes (sample)",
    },
    "ac_apigw": {
        "Building block": "SBB",
    },
    "ac_datasvc": {
        "Building block": "ABB",
    },
    "ac_partnerdir": {
        "Building block": "ABB",
    },
    "sd_partner": {
        "BIAN evidence": "Added in v14.0",
    },
}

# Each relationship sits in the segment of its source element.
RELATIONSHIPS = [
    R("id-rel-979", "bs_share", "Serving", "ba_holder"),
    R("id-rel-980", "bs_share", "Serving", "ba_partner"),
    R("id-rel-981", "bp_shareflow", "Realization", "bs_share"),
    R("id-rel-982", "ba_partner", "Association", "be_dreq"),
    R("id-rel-983", "be_dreq", "Triggering", "bp_checkpartner"),
    R("id-rel-984", "bp_shareflow", "Composition", "bp_checkpartner"),
    R("id-rel-985", "bp_shareflow", "Composition", "bp_signin"),
    R("id-rel-986", "bp_shareflow", "Composition", "bp_confirmshare"),
    R("id-rel-987", "bp_shareflow", "Composition", "bp_release"),
    R("id-rel-988", "bp_shareflow", "Composition", "bp_manage"),
    R("id-rel-989", "bp_checkpartner", "Triggering", "bp_signin"),
    R("id-rel-990", "bp_signin", "Triggering", "bp_confirmshare"),
    R("id-rel-991", "bp_confirmshare", "Triggering", "bp_release"),
    R("id-rel-992", "bp_release", "Triggering", "be_shared"),
    R("id-rel-993", "be_shared", "Triggering", "bp_manage"),
    R("id-rel-994", "ac_partnerdir", "Realization", "as_partner"),
    R("id-rel-995", "as_partner", "Serving", "bp_checkpartner"),
    R("id-rel-996", "as_registry", "Serving", "ac_partnerdir"),
    R("id-rel-997", "ac_partnerdir", "Access", "do_partner", access="ReadWrite"),
    R("id-rel-998", "ac_partnerdir", "Realization", "rq_partner"),
    R("id-rel-999", "ac_partnerdir", "Serving", "ac_apigw"),
    R("id-rel-1000", "ac_partnerdir", "Serving", "sd_partner"),
    R("id-rel-1001", "sd_partner", "Realization", "cap_partner"),
    R("id-rel-1002", "ac_apigw", "Realization", "as_dataapi"),
    R("id-rel-1003", "as_dataapi", "Serving", "bp_release"),
    R("id-rel-1004", "ba_partner", "Association", "ac_apigw", name="calls"),
    R("id-rel-1005", "ac_apigw", "Realization", "rq_consent"),
    R("id-rel-1006", "ac_apigw", "Realization", "rq_avail"),
    R("id-rel-1007", "ac_apigw", "Access", "do_token", access="Read"),
    R("id-rel-1008", "ac_apigw", "Flow", "ac_siem", name="partner calls"),
    R("id-rel-1009", "ac_datasvc", "Serving", "ac_apigw"),
    R("id-rel-1010", "ac_datasvc", "Access", "do_shared", access="ReadWrite"),
]
