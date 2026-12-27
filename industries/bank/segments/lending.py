"""Consumer lending segment of the Larkwater Bank model."""
from archikit import R

LABEL = "Consumer lending"
DESCRIPTION = "The origination process, the agreement and the loan account."

# key -> (ArchiMate type, name, documentation)
ELEMENTS = {
    "be_submit": ("BusinessEvent", "Application submitted", "The borrower submits a complete application."),
    "bp_orig": ("BusinessProcess", "Originate a personal loan", "End-to-end process behind the value stream."),
    "bp_apply": ("BusinessProcess", "Capture application", "Collect the request and pre-fill known data."),
    "bp_verify": ("BusinessProcess", "Verify identity and income", "Confirm who the borrower is and what they earn."),
    "bp_decide": ("BusinessProcess", "Decide credit", "Apply policy, score and affordability."),
    "bp_agree": ("BusinessProcess", "Disclose and sign",
        "Present the information box and disclosure statement, then sign."),
    "bp_fund": ("BusinessProcess", "Open the account and fund the loan",
        "Create the loan account and pay the borrower."),
    "be_funded": ("BusinessEvent", "Loan funded", "The borrower has the money."),
    "bo_disc": ("BusinessObject", "Disclosure statement",
        "Principal, rate, APR, term, payments and total cost of borrowing."),
    "bo_agree": ("Contract", "Loan agreement", "The signed credit agreement."),
    "ac_los": ("ApplicationComponent", "Loan origination platform",
        "Runs the case from application to funding and calls the other services."),
    "as_orig": ("ApplicationService", "Origination service", "Create, progress and track a loan case."),
    "ac_docs": ("ApplicationComponent", "Agreement platform",
        "Generates disclosures and agreements and captures signatures."),
    "as_sign": ("ApplicationService", "Disclosure and signing service",
        "Produce the disclosure, present it and record consent and signature."),
    "ac_ledger": ("ApplicationComponent", "Cloud loan ledger", "Real-time loan accounts for new loans."),
    "as_ledger": ("ApplicationService", "Loan account service", "Open an account, post to it and report the balance."),
    "do_loan": ("DataObject", "Loan account record", "Terms, balance, interest and postings."),
    "ac_core": ("ApplicationComponent", "Legacy core banking",
        "Batch system holding existing loan accounts and the general ledger feed."),
    "ac_branch": ("ApplicationComponent", "Branch lending workstation",
        "Legacy tool that staff use to re-key applications."),
    "sd_agree": ("BusinessFunction", "Sales Product Agreement",
        "BIAN service domain. Maintains the agreement for a product sold."),
    "sd_loan": ("BusinessFunction", "Consumer Loan", "BIAN service domain. Fulfils a consumer loan facility."),
    "sd_position": ("BusinessFunction", "Position Keeping",
        "BIAN service domain. Keeps the financial transaction log and balance."),
}

PROPERTIES = {
    "do_loan": {
        "Classification": "Personal",
        "Data owner": "Head of consumer lending",
        "Retention": "7 years after closure (sample)",
    },
    "ac_los": {
        "Building block": "SBB",
    },
    "ac_docs": {
        "Building block": "SBB",
    },
    "ac_ledger": {
        "Building block": "SBB",
    },
    "sd_agree": {
        "BIAN evidence": "Listed in Service Landscape v10.0",
    },
    "sd_loan": {
        "BIAN evidence": "Named in v14.0 release notes",
    },
    "sd_position": {
        "BIAN evidence": "Named in v14.0 release notes",
    },
}

# Each relationship sits in the segment of its source element.
RELATIONSHIPS = [
    R("id-rel-201", "be_submit", "Triggering", "bp_apply"),
    R("id-rel-202", "bp_orig", "Composition", "bp_apply"),
    R("id-rel-203", "bp_orig", "Composition", "bp_verify"),
    R("id-rel-204", "bp_orig", "Composition", "bp_decide"),
    R("id-rel-205", "bp_orig", "Composition", "bp_agree"),
    R("id-rel-206", "bp_orig", "Composition", "bp_fund"),
    R("id-rel-207", "bp_orig", "Realization", "bs_loan"),
    R("id-rel-208", "bp_apply", "Triggering", "bp_verify"),
    R("id-rel-209", "bp_verify", "Triggering", "bp_decide"),
    R("id-rel-210", "bp_decide", "Triggering", "bp_agree"),
    R("id-rel-211", "bp_agree", "Triggering", "bp_fund"),
    R("id-rel-212", "bp_fund", "Triggering", "be_funded"),
    R("id-rel-213", "bp_apply", "Access", "bo_app", access="Write"),
    R("id-rel-214", "bp_verify", "Access", "bo_app", access="Read"),
    R("id-rel-215", "bp_agree", "Access", "bo_disc", access="Write"),
    R("id-rel-216", "bp_agree", "Access", "bo_agree", access="Write"),
    R("id-rel-217", "bp_fund", "Access", "bo_agree", access="Read"),
    R("id-rel-218", "ac_los", "Realization", "as_orig"),
    R("id-rel-219", "as_orig", "Serving", "bp_apply"),
    R("id-rel-220", "ac_los", "Flow", "ac_kyc", name="identity check"),
    R("id-rel-221", "ac_los", "Flow", "ac_decide", name="decision request"),
    R("id-rel-222", "ac_los", "Flow", "ac_docs", name="approved offer"),
    R("id-rel-223", "ac_los", "Flow", "ac_ledger", name="signed loan"),
    R("id-rel-224", "ac_los", "Realization", "rq_sts"),
    R("id-rel-225", "ac_los", "Serving", "sd_offer"),
    R("id-rel-226", "ac_docs", "Realization", "as_sign"),
    R("id-rel-227", "as_sign", "Serving", "bp_agree"),
    R("id-rel-228", "ac_docs", "Realization", "rq_disclose"),
    R("id-rel-229", "ac_docs", "Serving", "sd_agree"),
    R("id-rel-230", "ac_ledger", "Realization", "as_ledger"),
    R("id-rel-231", "as_ledger", "Serving", "bp_fund"),
    R("id-rel-232", "ac_ledger", "Access", "do_loan", access="ReadWrite"),
    R("id-rel-233", "ac_ledger", "Flow", "ac_payhub", name="payout request"),
    R("id-rel-234", "ac_ledger", "Flow", "ac_core", name="daily postings"),
    R("id-rel-235", "ac_ledger", "Serving", "sd_loan"),
    R("id-rel-236", "ac_ledger", "Serving", "sd_position"),
    R("id-rel-237", "sd_agree", "Realization", "cap_agree"),
    R("id-rel-238", "sd_loan", "Realization", "cap_core"),
    R("id-rel-239", "sd_position", "Realization", "cap_core"),
    R("id-rel-240", "bp_decide", "Triggering", "bp_review", name="referred"),
    R("id-rel-908", "ac_ledger", "Flow", "ac_datasvc", name="loan accounts"),
    R("id-rel-909", "ac_core", "Flow", "ac_datasvc", name="transactions"),
    R("id-rel-1102", "ac_ledger", "Flow", "ac_acct", name="loan postings"),
    R("id-rel-1103", "ac_core", "Flow", "ac_acct", name="daily totals"),
]
