"""Risk and compliance segment of the Larkwater Bank model."""
from archikit import R

LABEL = "Risk and compliance"
DESCRIPTION = "Rules, requirements, credit decisions, model risk and financial crime."

# key -> (ArchiMate type, name, documentation)
ELEMENTS = {
    "c_aml": ("Constraint", "PCMLTFA identity rules",
        "Proceeds of Crime (Money Laundering) and Terrorist Financing Act: verify the identity of account "
        "holders before the first transaction other than an initial deposit."),
    "c_fcpf": ("Constraint", "Consumer protection rules",
        "Financial Consumer Protection Framework Regulations (SOR/2021-181) under the Bank Act: information "
        "box, APR and disclosure statement."),
    "c_rate": ("Constraint", "35% APR ceiling",
        "Criminal rate of interest since 1 January 2025. Some commercial, pawn and payday loans have separate "
        "rules."),
    "c_l25": ("Constraint", "Quebec Law 25 on automation",
        "Section 12.1: tell people when a decision is fully automated, explain it on request and let them put "
        "their case to staff."),
    "c_cdb": ("Constraint", "Open banking rules (draft)",
        "Consumer-Driven Banking Regulations, proposed in June 2026. Lending accounts are in the proposed "
        "data scope. Watch for the final text."),
    "c_e23": ("Constraint", "OSFI E-23 model risk",
        "Guideline E-23 (2027), effective 1 May 2027. Covers AI and machine-learning models."),
    "c_e21": ("Constraint", "OSFI E-21 resilience",
        "Guideline E-21, with full adherence expected by 1 September 2026."),
    "c_b13": ("Constraint", "OSFI B-13 technology risk",
        "Guideline B-13, effective 1 January 2024: governance, technology operations and cyber security."),
    "rq_verify": ("Requirement", "Verify identity before funding",
        "No loan account is used until identity is verified and recorded."),
    "rq_disclose": ("Requirement", "Disclose cost before signing",
        "Show the information box, APR and disclosure statement before the borrower signs."),
    "rq_cap": ("Requirement", "Block offers above the ceiling", "Test the APR, including fees, on every offer."),
    "rq_reason": ("Requirement", "Give reasons and human review",
        "Every decline carries its main reasons and a route to an underwriter."),
    "rq_consent": ("Requirement", "Share data only with consent", "Record, honour and expire each consent."),
    "rq_inventory": ("Requirement", "Register and validate models",
        "No credit model runs without an inventory entry, a risk rating and an independent review."),
    "rq_tolerance": ("Requirement", "Restore lending in 2 hours",
        "Sample disruption tolerance for the origination service."),
    "rq_cyber": ("Requirement", "Protect customer data",
        "Strong workload identity, encryption and monitoring for each service."),
    "rq_audit": ("Requirement", "Keep a decision record",
        "Store inputs, policy version, model version, reasons and outcome, unchangeable once written."),
    "rq_sts": ("Requirement", "Decide without re-keying", "Data is captured once and passed between services."),
    "rq_instant": ("Requirement", "Pay out on signature",
        "Release funds as soon as the agreement is signed and checks pass."),
    "br_uw": ("BusinessRole", "Underwriter", "Decides referred cases and reviews contested decisions."),
    "br_mrm": ("BusinessRole", "Model risk team", "Reviews models independently of the people who build them."),
    "bp_review": ("BusinessProcess", "Review referred case",
        "A person decides when policy refers the case or the borrower contests it."),
    "bp_validate": ("BusinessProcess", "Validate credit model",
        "Independent review of soundness, performance and explainability."),
    "ac_kyc": ("ApplicationComponent", "Identity and AML screening",
        "Verifies identity and screens names against lists."),
    "as_kyc": ("ApplicationService", "Identity verification service",
        "Returns a verified, referred or failed result with evidence."),
    "ac_decide": ("ApplicationComponent", "Credit decision engine",
        "Combines policy rules, affordability and score. Policy is versioned separately from the model."),
    "as_decide": ("ApplicationService", "Credit decision service", "Returns approve, refer or decline with reasons."),
    "ac_model": ("ApplicationComponent", "Credit scoring model",
        "Estimates the probability of default and the main contributing factors."),
    "ac_registry": ("ApplicationComponent", "Model inventory",
        "Owner, version, risk rating, approved uses and monitoring results for each model."),
    "ac_audit": ("ApplicationComponent", "Decision evidence store", "Append-only store of decision records."),
    "as_bureau": ("ApplicationService", "Credit report service",
        "External service: credit history and score from a credit bureau."),
    "ba_bureau": ("BusinessActor", "Credit bureau", "External provider of credit reports."),
    "do_decision": ("DataObject", "Decision record", "Inputs, policy version, model version, reasons and outcome."),
    "do_model": ("DataObject", "Model inventory entry", "Model owner, version, risk rating and approved uses."),
    "sd_regcomp": ("BusinessFunction", "Regulatory Compliance",
        "BIAN service domain. Assesses compliance with regulation."),
    "sd_uw": ("BusinessFunction", "Underwriting", "BIAN service domain. Assesses the risk of a proposed loan."),
    "sd_rating": ("BusinessFunction", "Customer Credit Rating",
        "BIAN service domain. Maintains the bank's view of a customer's credit standing."),
    "sd_models": ("BusinessFunction", "Credit Risk Models",
        "BIAN service domain. Builds and maintains credit risk models."),
    "sd_archive": ("BusinessFunction", "Archive Services",
        "BIAN service domain. Keeps and retrieves archived records."),
}

PROPERTIES = {
    "do_decision": {
        "Classification": "Personal",
        "Data owner": "Chief risk officer",
        "Retention": "7 years (sample)",
    },
    "do_model": {
        "Classification": "Internal",
        "Data owner": "Chief risk officer",
        "Retention": "Life of model plus 7 years (sample)",
    },
    "rq_verify": {
        "Priority": "Must",
        "Source": "PCMLTFA and FINTRAC guidance",
    },
    "rq_disclose": {
        "Priority": "Must",
        "Source": "SOR/2021-181",
    },
    "rq_cap": {
        "Priority": "Must",
        "Source": "Criminal Code and SOR/2024-114",
    },
    "rq_reason": {
        "Priority": "Must",
        "Source": "Quebec Law 25, section 12.1",
    },
    "rq_consent": {
        "Priority": "Should",
        "Source": "Proposed Consumer-Driven Banking Regulations",
    },
    "rq_inventory": {
        "Priority": "Must",
        "Source": "OSFI Guideline E-23 (2027)",
    },
    "rq_tolerance": {
        "Priority": "Must",
        "Source": "OSFI Guideline E-21",
    },
    "rq_cyber": {
        "Priority": "Must",
        "Source": "OSFI Guideline B-13",
    },
    "rq_audit": {
        "Priority": "Must",
        "Source": "Internal audit (sample)",
    },
    "rq_sts": {
        "Priority": "Should",
        "Source": "Programme (sample)",
    },
    "rq_instant": {
        "Priority": "Should",
        "Source": "Programme (sample)",
    },
    "ac_kyc": {
        "Building block": "ABB",
    },
    "ac_decide": {
        "Building block": "ABB",
    },
    "ac_registry": {
        "Building block": "ABB",
    },
    "ac_audit": {
        "Building block": "ABB",
    },
    "sd_regcomp": {
        "BIAN evidence": "Listed in Service Landscape v10.0",
    },
    "sd_uw": {
        "BIAN evidence": "Listed in Service Landscape v10.0",
    },
    "sd_rating": {
        "BIAN evidence": "Listed in Service Landscape v10.0",
    },
    "sd_models": {
        "BIAN evidence": "Listed in Service Landscape v10.0",
    },
    "sd_archive": {
        "BIAN evidence": "Listed in Service Landscape v10.0",
    },
}

# Each relationship sits in the segment of its source element.
RELATIONSHIPS = [
    R("id-rel-301", "c_aml", "Influence", "rq_verify", influence="+"),
    R("id-rel-302", "c_fcpf", "Influence", "rq_disclose", influence="+"),
    R("id-rel-303", "c_rate", "Influence", "rq_cap", influence="+"),
    R("id-rel-304", "c_l25", "Influence", "rq_reason", influence="+"),
    R("id-rel-305", "c_cdb", "Influence", "rq_consent", influence="+"),
    R("id-rel-306", "c_e23", "Influence", "rq_inventory", influence="+"),
    R("id-rel-307", "c_e21", "Influence", "rq_tolerance", influence="+"),
    R("id-rel-308", "c_b13", "Influence", "rq_cyber", influence="+"),
    R("id-rel-309", "rq_sts", "Realization", "o_minutes"),
    R("id-rel-310", "rq_instant", "Realization", "o_sameday"),
    R("id-rel-311", "rq_cap", "Realization", "o_loss"),
    R("id-rel-312", "rq_audit", "Realization", "o_audit"),
    R("id-rel-313", "rq_reason", "Realization", "o_audit"),
    R("id-rel-314", "br_uw", "Assignment", "bp_review"),
    R("id-rel-315", "br_mrm", "Assignment", "bp_validate"),
    R("id-rel-316", "bp_review", "Access", "do_decision", access="ReadWrite"),
    R("id-rel-317", "bp_validate", "Access", "do_model", access="ReadWrite"),
    R("id-rel-318", "bp_review", "Realization", "rq_reason"),
    R("id-rel-319", "bp_validate", "Realization", "rq_inventory"),
    R("id-rel-320", "ac_kyc", "Realization", "as_kyc"),
    R("id-rel-321", "as_kyc", "Serving", "bp_verify"),
    R("id-rel-322", "ac_kyc", "Realization", "rq_verify"),
    R("id-rel-323", "ac_kyc", "Serving", "sd_regcomp"),
    R("id-rel-324", "ac_decide", "Realization", "as_decide"),
    R("id-rel-325", "as_decide", "Serving", "bp_decide"),
    R("id-rel-326", "ac_decide", "Realization", "rq_cap"),
    R("id-rel-327", "ac_decide", "Flow", "ac_audit", name="decision record"),
    R("id-rel-328", "ac_decide", "Serving", "sd_uw"),
    R("id-rel-329", "ac_decide", "Serving", "sd_rating"),
    R("id-rel-330", "ac_model", "Serving", "ac_decide"),
    R("id-rel-331", "ac_registry", "Flow", "ac_model", name="approved version"),
    R("id-rel-332", "ac_registry", "Access", "do_model", access="ReadWrite"),
    R("id-rel-333", "ac_registry", "Realization", "rq_inventory"),
    R("id-rel-334", "ac_registry", "Serving", "sd_models"),
    R("id-rel-335", "ac_audit", "Access", "do_decision", access="Write"),
    R("id-rel-336", "ac_audit", "Realization", "rq_audit"),
    R("id-rel-337", "ac_audit", "Serving", "sd_archive"),
    R("id-rel-338", "ba_bureau", "Association", "as_bureau"),
    R("id-rel-339", "as_bureau", "Serving", "ac_decide"),
    R("id-rel-340", "sd_regcomp", "Realization", "cap_kyc"),
    R("id-rel-341", "sd_uw", "Realization", "cap_decide"),
    R("id-rel-342", "sd_rating", "Realization", "cap_decide"),
    R("id-rel-343", "sd_models", "Realization", "cap_mrm"),
    R("id-rel-344", "sd_archive", "Realization", "cap_data"),
]
