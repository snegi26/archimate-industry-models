"""Diagram layouts for the Larkwater Bank model."""
from archikit import box, make_view, row


def columns(keys, y, w, h, gap, x0):
    """A left-aligned row; None leaves a column empty."""
    return [box(k, x0 + i * (w + gap), y, w, h) for i, k in enumerate(keys) if k]


def journey(keys, y, h=60):
    return columns(keys, y, 160, h, 30, 45)


def rules(keys, y, h=90):
    return columns(keys, y, 138, h, 8, 20)


def bian_lane(triples, x):
    """Capability | service domain | component, one lane per row. A repeated end spans its rows."""
    nodes = []
    for column in range(3):
        start = 0
        for i in range(1, len(triples) + 1):
            if i == len(triples) or triples[i][column] != triples[start][column]:
                nodes.append(box(triples[start][column], x + column * 195, 30 + start * 95, 160, (i - start) * 95 - 25))
                start = i
    return nodes


def plateau(key, x, w, components):
    return box(key, x, 30, w, 465, [
        box(c, x + 15 + (i % 2) * 165, 70 + (i // 2) * 69, 155, 62) for i, c in enumerate(components)])


VIEWS = [
    make_view(
        "motivation", "Motivation: lending", "Why Larkwater is changing its lending",
        viewpoint="Motivation viewpoint", std="Motivation", adm="Preliminary and Phase A: Architecture Vision",
        phases=["P/A", "RM"], segment="strategy", stakeholders="Board; regulators; borrowers",
        concerns="Why the bank is changing and what it commits to",
        blurb="Drivers and findings lead to three goals: fund faster, stay within risk appetite, and prove every "
              "decision. Outcomes make the goals measurable and requirements make them buildable.",
        height=660,
        nodes=columns(["stk_cust", "stk_board", "stk_osfi", "stk_fcac"], 20, 255, 55, 30, 45)
        + columns(["drv_speed", "drv_cost", "drv_core", "drv_reg"], 125, 255, 60, 30, 45)
        + columns(["as_manual", "as_batch", "as_model"], 235, 330, 60, 60, 45)
        + columns(["g_fast", "g_risk", "g_trust"], 345, 330, 60, 60, 45)
        + columns(["o_minutes", "o_sameday", "o_loss", "o_audit"], 455, 255, 60, 30, 45)
        + columns(["rq_sts", "rq_instant", "rq_cap", "rq_reason", "rq_audit"], 565, 204, 60, 22, 45),
    ),
    make_view(
        "value-stream", "Value stream: loan", "Value stream: application to funded loan",
        viewpoint="Value stream viewpoint", std="Layered", adm="Phase B: Business Architecture",
        phases=["P/A", "B"], segment="strategy", stakeholders="Head of consumer lending; borrowers",
        concerns="Which capabilities each stage depends on",
        blurb="Five stages take a borrower from request to money. Each stage is served by the capabilities above and below it.",
        height=570,
        nodes=columns(["cap_orig", "cap_kyc", "cap_decide", "cap_agree", "cap_fulfil"], 20, 170, 60, 60, 45)
        + [box("vs_loan", 20, 150, 1160, 115, columns(["vs1", "vs2", "vs3", "vs4", "vs5"], 185, 170, 64, 60, 45))]
        + columns(["cap_party", None, "cap_mrm", "cap_data"], 335, 170, 60, 60, 45)
        + [box("cap_core", 935, 335, 110, 60), box("cap_pay", 1060, 335, 110, 60)]
        + columns(["stk_cust", "val_funds"], 470, 170, 65, 60, 45),
    ),
    make_view(
        "capabilities", "Capability map", "Capability map with maturity heat map",
        viewpoint="Capability map viewpoint", std="Capability Map", adm="Phase B: Business Architecture",
        phases=["B"], segment="strategy", stakeholders="Board; investment committee",
        concerns="Where to invest first",
        blurb="The deeper the colour, the bigger the gap between current and target maturity. Origination, decisioning, "
              "fulfilment, loan accounting, model risk, decision evidence and both fraud capabilities need the most work.",
        height=500,
        nodes=[
            box("cap_lend", 20, 20, 1160, 140, row(["cap_orig", "cap_decide", "cap_agree", "cap_fulfil"], 60, w=200, h=75, x0=20, x1=1180)),
            box("cap_trust", 20, 180, 1160, 140,
                row(["cap_party", "cap_kyc", "cap_fraud", "cap_control", "cap_recover"], 220, w=200, h=75, x0=20, x1=1180)),
            box("cap_enable", 20, 340, 1160, 140,
                row(["cap_core", "cap_pay", "cap_liq", "cap_mrm", "cap_data", "cap_res"], 380, w=170, h=75, x0=20, x1=1180)),
        ],
    ),
    make_view(
        "bian", "BIAN: lending", "Lending: capabilities, BIAN service domains and components",
        viewpoint="Reference model mapping", std="Layered", adm="Phases B and C: Business and Application Architecture",
        phases=["B", "C"], segment="strategy", stakeholders="Enterprise and solution architects",
        concerns="Whether service boundaries follow the industry reference model",
        blurb="Each lane reads left to right: a capability, the BIAN service domain that realises it, and the component "
              "that serves the domain. Service domains are modelled here as business functions.",
        height=610, hide={"Flow"},
        nodes=bian_lane([
            ("cap_orig", "sd_offer", "ac_los"), ("cap_party", "sd_party", "ac_party"), ("cap_kyc", "sd_regcomp", "ac_kyc"),
            ("cap_agree", "sd_agree", "ac_docs"), ("cap_fulfil", "sd_disb", "ac_payhub"),
            ("cap_pay", "sd_payinit", "ac_payhub")], 25)
        + bian_lane([
            ("cap_decide", "sd_uw", "ac_decide"), ("cap_decide", "sd_rating", "ac_decide"),
            ("cap_mrm", "sd_models", "ac_registry"), ("cap_core", "sd_loan", "ac_ledger"),
            ("cap_core", "sd_position", "ac_ledger"), ("cap_data", "sd_archive", "ac_audit")], 625),
    ),
    make_view(
        "journey", "Loan journey (layered)", "Layered view: originate a personal loan",
        viewpoint="Layered viewpoint", std="Layered", adm="Phases B, C and D", phases=["B", "C", "D"],
        segment="lending", stakeholders="Product owner; solution architects",
        concerns="How one loan runs through every layer",
        blurb="The borrower's service, the process behind it, the application services that support each step, and the "
              "platform they run on.",
        height=790, hide={"Flow"},
        nodes=journey(["bi_app", "ba_cust", "bs_loan", None, "pr_loan"], 20)
        + journey(["be_submit", "bo_app", None, "bo_disc", "bo_agree", "be_funded"], 130)
        + [box("bp_orig", 30, 235, 1140, 125,
               journey(["bp_apply", "bp_verify", "bp_decide", "bp_agree"], 275) + [box("bp_fund", 805, 275, 350, 60)])]
        + journey(["as_orig", "as_kyc", "as_decide", "as_sign", "as_ledger", "as_pay"], 410)
        + journey(["ac_los", "ac_kyc", "ac_decide", "ac_docs", "ac_ledger", "ac_payhub"], 520)
        + [box("ts_run", 45, 630, 1110, 50), box("n_k8s", 45, 720, 1110, 50)],
    ),
    make_view(
        "decisioning", "Credit decision", "Credit decision, evidence and model risk",
        viewpoint="Decision control viewpoint", std="Layered", adm="Phase C, with Requirements Management",
        phases=["C", "RM"], segment="risk", stakeholders="Chief risk officer; model risk team; internal audit",
        concerns="Whether each automated decision is explainable, reviewed and reproducible",
        blurb="The engine applies policy and calls a registered model. Referred or contested cases go to an "
              "underwriter. Every decision is written to an append-only evidence store.",
        height=690,
        nodes=columns([None, "br_uw", None, "br_mrm"], 20, 210, 55, 90, 45)
        + columns(["bp_decide", "bp_review", None, "bp_validate"], 125, 210, 60, 90, 45)
        + columns(["as_decide", "rq_reason", None, "rq_inventory"], 245, 210, 60, 90, 45)
        + columns(["ac_decide", None, "ac_model", "ac_registry"], 365, 210, 60, 90, 45)
        + columns(["as_bureau", "ac_audit", "rq_audit", "do_model"], 485, 210, 60, 90, 45)
        + columns(["ba_bureau", "do_decision"], 605, 210, 60, 90, 45),
    ),
    make_view(
        "applications", "Applications", "Application cooperation for lending",
        viewpoint="Application cooperation viewpoint", std="Layered", adm="Phase C: Information Systems Architecture",
        phases=["C"], segment="lending", stakeholders="Solution architects; data owners",
        concerns="Which systems exchange what",
        blurb="The origination platform runs the case. The new ledger opens the account, asks the payment hub to pay "
              "out, and sends daily postings to the legacy core.",
        height=640,
        nodes=columns(["do_party", "ac_kyc", None, "do_pay"], 30, 200, 65, 110, 35)
        + columns(["ac_party", None, "ac_docs", "ac_rtrgw"], 130, 200, 65, 110, 35)
        + columns(["ac_channel", "ac_los", None, "ac_payhub"], 290, 200, 65, 110, 35)
        + [box("ac_ledger", 655, 300, 200, 45)]
        + columns(["as_bureau", "ac_decide", "do_loan", "ac_core"], 430, 200, 65, 110, 35)
        + columns(["ac_model", "ac_audit"], 550, 200, 65, 110, 35),
    ),
    make_view(
        "technology", "Technology & resilience", "Cloud regions, platform services and the legacy core",
        viewpoint="Technology and resilience viewpoint", std="Layered", adm="Phase D: Technology Architecture",
        phases=["D"], segment="technology", stakeholders="Head of infrastructure; CISO; OSFI",
        concerns="Where lending runs and how it recovers",
        blurb="New services run in a Canadian cloud region with a second region for recovery. The legacy core stays "
              "in the bank's data centre until its loans run off.",
        height=690, hide={"Flow"},
        nodes=columns([None, "ac_ledger", "ac_los", "ac_audit"], 20, 165, 65, 20, 35)
        + columns(["ts_run", "ts_db", "ts_event", "ts_worm"], 170, 165, 60, 20, 35)
        + [box("n_region_a", 20, 290, 760, 130, columns(["n_k8s", "ss_db", "ss_kafka"], 335, 165, 60, 20, 35)),
           box("ts_key", 35, 480, 195, 60), box("ts_iam", 250, 480, 195, 60), box("ts_obs", 465, 480, 195, 60),
           box("rq_cyber", 35, 600, 625, 55),
           box("rq_tolerance", 810, 20, 165, 65),
           box("n_region_b", 800, 170, 185, 250, [box("n_k8s2", 815, 215, 155, 70), box("ss_db2", 815, 335, 155, 60)]),
           box("ac_core", 1010, 20, 165, 65), box("ts_batch", 1010, 170, 165, 60),
           box("fac_dc", 1000, 290, 185, 130, [box("n_main", 1015, 335, 155, 60)]),
           box("cn_link", 690, 480, 495, 60)],
    ),
    make_view(
        "compliance", "Lending compliance", "Lending: from rule to requirement to control",
        viewpoint="Compliance viewpoint", std="Layered", adm="Phase A, with Requirements Management and Phase G",
        phases=["P/A", "G/H", "RM"], segment="risk", stakeholders="Chief compliance officer; OSFI; FCAC; FINTRAC",
        concerns="Which rule applies and what meets it",
        blurb="Each column takes one Canadian rule to the requirement it creates and the component that meets it. "
              "The open banking column is a draft rule to watch.",
        height=520,
        nodes=rules(["stk_fintrac", "stk_fcac"], 20, 55) + [box("stk_osfi", 750, 20, 430, 55)]
        + rules(["c_aml", "c_fcpf", "c_rate", "c_l25", "c_cdb", "c_e23", "c_e21", "c_b13"], 125)
        + rules(["rq_verify", "rq_disclose", "rq_cap", "rq_reason", "rq_consent", "rq_inventory", "rq_tolerance", "rq_cyber"], 265)
        + rules(["ac_kyc", "ac_docs", "ac_decide", "bp_review", "ac_party", "ac_registry", "n_region_b", "ts_iam"], 405),
    ),
    make_view(
        "decisions", "Lending decisions", "Architecture decisions for lending",
        viewpoint="Decision register viewpoint", std="Layered", adm="Phase G: Implementation Governance",
        phases=["G/H"], segment="governance", stakeholders="Architecture board; domain owners",
        concerns="Which decisions are binding, why, and who pays for them",
        blurb="Five decisions link the principles above them to the components and work packages below them.",
        height=560, hide={"Flow", "Realization"},
        nodes=columns(["p_bian", "p_explain", None, "p_thin", "coa_strangle"], 20, 190, 60, 45, 35)
        + columns(["adr_001", "adr_002", "adr_003", "adr_004", "adr_005"], 150, 190, 105, 45, 35)
        + columns(["ac_los", "ac_decide", "ac_audit", "ac_ledger", "ac_payhub"], 320, 190, 60, 45, 35)
        + columns([None, "ac_model", None, None, "as_rtr"], 405, 190, 50, 45, 35)
        + columns(["wp1", "wp2", None, "wp3", "wp4"], 480, 190, 55, 45, 35),
    ),
    make_view(
        "roadmap", "Roadmap", "Plateaus, gaps and work packages",
        viewpoint="Implementation and migration viewpoint", std="Layered",
        adm="Phases E and F: Opportunities, Solutions and Migration Planning", phases=["E/F"], segment="governance",
        stakeholders="Investment committee; programme director", concerns="What is delivered when, and which gap it closes",
        blurb="Credit and fraud decisions go digital first, on the legacy core. The new ledger, round-the-clock balances "
              "and instant payments follow, once the fraud engine is live.",
        height=820, hide={"Flow", "Serving", "Realization"},
        nodes=[plateau("pl_base", 20, 350, ["ac_branch", "ac_core"]),
               plateau("pl_t1", 425, 350, ["ac_core", "ac_los", "ac_docs", "ac_decide", "ac_registry", "ac_audit", "ac_fraud",
                                          "ac_case"]),
               plateau("pl_tgt", 830, 350, ["ac_core", "ac_los", "ac_docs", "ac_decide", "ac_registry", "ac_audit",
                                            "ac_fraud", "ac_case", "ac_ledger", "ac_payhub", "ac_bal", "ac_rtrgw"])]
        + columns(["gap_rekey", "gap_dec", "gap_fraud"], 540, 110, 100, 10, 425)
        + columns(["gap_ledger", "gap_pay", "gap_hours"], 540, 110, 100, 10, 830)
        + columns(["wp1", "wp2", "wp6"], 690, 110, 110, 10, 425) + columns(["wp3", "wp4", "wp5"], 690, 110, 110, 10, 830),
    ),
    make_view(
        "payments-motivation", "Motivation: payments", "Why Larkwater is changing payments and fraud control",
        viewpoint="Motivation viewpoint", std="Motivation", adm="Preliminary and Phase A: Architecture Vision",
        phases=["P/A", "RM"], segment="strategy", stakeholders="Board; FCAC; payers and payees",
        concerns="Why payments and fraud must change together",
        blurb="Instant payments are final and run at any hour, so the bank needs balances at any hour and a fraud "
              "decision before the money leaves.",
        height=660,
        nodes=columns(["stk_payer", "stk_board", "stk_fcac"], 20, 330, 55, 60, 45)
        + columns(["drv_anyhour", "drv_final", "drv_scam"], 125, 330, 60, 60, 45)
        + columns(["as_night", "as_late", "as_split"], 235, 330, 60, 60, 45)
        + [box("g_pay", 45, 345, 330, 60), box("g_safe", 435, 345, 720, 60)]
        + columns(["o_pay", "o_fraud", "o_friction"], 455, 330, 60, 60, 45)
        + columns(["rq_anyhour", "rq_once"], 565, 157, 75, 16, 45) + columns(["rq_payee", "rq_score"], 565, 157, 75, 16, 435)
        + [box("rq_fast", 825, 565, 330, 75)],
    ),
    make_view(
        "payment-stream", "Value stream: payment", "Value stream: instruction to confirmed payment",
        viewpoint="Value stream viewpoint", std="Layered", adm="Phase B: Business Architecture",
        phases=["P/A", "B"], segment="strategy", stakeholders="Head of payments; payers and payees",
        concerns="Which capabilities each stage depends on",
        blurb="Two of the five stages are checks, and both come before the payment is sent.",
        height=570,
        nodes=columns(["cap_pay", "cap_party", "cap_fraud", "cap_liq", "cap_control"], 20, 170, 60, 60, 45)
        + [box("vs_pay", 20, 150, 1160, 115, columns(["vp1", "vp2", "vp3", "vp4", "vp5"], 185, 170, 64, 60, 45))]
        + columns([None, None, "cap_mrm", "cap_res", "cap_recover"], 335, 170, 60, 60, 45)
        + columns(["stk_payer", "val_sure"], 470, 170, 65, 60, 45),
    ),
    make_view(
        "payment-journey", "Payment journey (layered)", "Layered view: make an instant payment",
        viewpoint="Layered viewpoint", std="Layered", adm="Phases B, C and D", phases=["B", "C", "D"],
        segment="payments", stakeholders="Product owner; solution architects",
        concerns="How one payment runs through every layer",
        blurb="The payee check and the fraud decision come before the payment reaches the rail. Everything after that "
              "step is final.",
        height=790, hide={"Flow"},
        nodes=journey(["bi_app", "ba_payer", "bs_pay"], 20)
        + journey(["be_pay", "bo_instr", None, None, "be_settled"], 130)
        + [box("bp_payflow", 30, 235, 1140, 125,
               journey(["bp_instr", "bp_cop", "bp_assess", "bp_send", "bp_confirm", "bp_recon"], 275))]
        + journey(["as_init", "as_payee", "as_fraud", "as_send", "as_alert", "as_liq"], 410)
        + journey(["ac_payhub", "ac_party", "ac_fraud", "ac_rtrgw", "ac_alert", "ac_liq"], 520)
        + [box("ts_run", 45, 630, 1110, 50), box("n_k8s", 45, 720, 1110, 50)],
    ),
    make_view(
        "payment-rail", "Rail and balances", "Application cooperation for instant payments",
        viewpoint="Application cooperation viewpoint", std="Layered", adm="Phase C: Information Systems Architecture",
        phases=["C"], segment="payments", stakeholders="Solution architects; head of payments",
        concerns="How a payment stays single, funded and traceable",
        blurb="The hub reserves funds, asks for a fraud decision, then releases the payment to the gateway. If the "
              "rail's status report is lost, the gateway asks for the status and does not send the payment again.",
        height=620,
        nodes=columns(["as_cop", "as_score", "as_batchrail"], 30, 200, 65, 110, 35)
        + columns(["ac_party", "ac_fraud", "do_msg", "do_query"], 160, 200, 65, 110, 35)
        + columns(["ac_payui", "ac_payhub", "ac_rtrgw", "as_rtr"], 300, 200, 65, 110, 35)
        + columns(["ac_alert", "ac_bal", "do_status", "ac_liq"], 430, 200, 65, 110, 35)
        + columns([None, "ac_core"], 530, 200, 65, 110, 35),
    ),
    make_view(
        "fraud-check", "Fraud decision", "Fraud decision before a payment is sent",
        viewpoint="Decision control viewpoint", std="Layered", adm="Phase C, with Requirements Management",
        phases=["C", "RM"], segment="fraud", stakeholders="Head of fraud; model risk team",
        concerns="Whether each payment is assessed in time, by a model the bank can defend",
        blurb="The engine combines the bank's own model and behaviour profile with the central score and risk list. "
              "An analyst reviews payments it holds. The fraud model follows the same rules as the credit model.",
        height=690,
        nodes=columns([None, "br_fraud", None, "br_mrm"], 20, 210, 55, 90, 45)
        + columns(["bp_assess", "bp_hold", None, "bp_validate"], 125, 210, 60, 90, 45)
        + columns(["as_fraud", "as_score", "as_risklist", "rq_inventory"], 245, 210, 60, 90, 45)
        + columns(["ac_fraud", None, "ac_fmodel", "ac_registry"], 365, 210, 60, 90, 45)
        + columns(["rq_score", "ac_profile", "do_signal"], 485, 210, 60, 90, 45)
        + columns(["rq_fast"], 600, 210, 60, 90, 45),
    ),
    make_view(
        "fraud-response", "Fraud response", "Layered view: respond to fraud",
        viewpoint="Layered viewpoint", std="Layered", adm="Phases B and C", phases=["B", "C"],
        segment="fraud", stakeholders="Head of fraud; customer care; FCAC",
        concerns="How the bank helps a victim, tries to recover funds and reports",
        blurb="A held payment and a reported scam enter the same process. Recovery depends on the receiving institution, "
              "because the rail payment itself is final.",
        height=720, hide={"Flow"},
        nodes=columns([None, "ba_payer", "bs_help"], 20, 255, 55, 30, 45)
        + columns(["be_alert", "be_claim", None, "be_closed"], 125, 255, 60, 30, 45)
        + [box("bp_respond", 30, 235, 1140, 120,
               columns(["bp_hold", "bp_contact", "bp_recover", "bp_report"], 275, 255, 60, 30, 45))]
        + columns(["as_case", "as_alert", "as_return", "as_report"], 405, 255, 60, 30, 45)
        + columns(["ac_case", "ac_alert", "ac_rtrgw", "ac_report"], 515, 255, 60, 30, 45)
        + columns(["do_case", "rq_controls", None, "rq_share"], 625, 255, 60, 30, 45),
    ),
    make_view(
        "fraud-compliance", "Payments compliance", "Payments and fraud: from rule to requirement to control",
        viewpoint="Compliance viewpoint", std="Layered", adm="Phase A, with Requirements Management and Phase G",
        phases=["P/A", "G/H", "RM"], segment="risk", stakeholders="Chief compliance officer; Payments Canada; FCAC; FINTRAC",
        concerns="Which rule applies and what meets it",
        blurb="Three sources of rules lead to six requirements. The Bank Act rules are law but not yet in force, and their "
              "regulations are still a proposal.",
        height=490, hide={"Flow"},
        nodes=[box("stk_paycan", 35, 20, 550, 55), box("stk_fintrac", 605, 20, 170, 55), box("stk_fcac", 795, 20, 360, 55),
               box("c_rtr13", 35, 120, 550, 85), box("c_str", 605, 120, 170, 85), box("c_fraudact", 795, 120, 360, 85)]
        + columns(["rq_payee", "rq_score", "rq_share", "rq_str", "rq_controls", "rq_victim"], 250, 170, 80, 20, 35)
        + [box("ac_party", 35, 390, 170, 70), box("ac_fraud", 225, 390, 170, 70), box("ac_report", 415, 390, 360, 70),
           box("ac_alert", 795, 390, 170, 70), box("ac_case", 985, 390, 170, 70)],
    ),
    make_view(
        "payments-bian", "BIAN: payments", "Payments and fraud: capabilities, BIAN service domains and components",
        viewpoint="Reference model mapping", std="Layered", adm="Phases B and C: Business and Application Architecture",
        phases=["B", "C"], segment="payments", stakeholders="Enterprise and solution architects",
        concerns="Whether service boundaries follow the industry reference model",
        blurb="Four of these service domains were added to the BIAN landscape in version 14.0, which reworked payments.",
        height=515, hide={"Flow"},
        nodes=bian_lane([
            ("cap_pay", "sd_orch", "ac_payhub"), ("cap_pay", "sd_payconf", "ac_payhub"), ("cap_pay", "sd_rail", "ac_rtrgw"),
            ("cap_liq", "sd_paysettle", "ac_liq"), ("cap_party", "sd_payee", "ac_party")], 25)
        + bian_lane([
            ("cap_fraud", "sd_fraudeval", "ac_fraud"), ("cap_mrm", "sd_fraudmodel", "ac_registry"),
            ("cap_recover", "sd_fraudres", "ac_case"), ("cap_recover", "sd_case", "ac_case"),
            ("cap_control", "sd_entitle", "ac_alert")], 625),
    ),
    make_view(
        "payment-decisions", "Payment decisions", "Architecture decisions for payments and fraud",
        viewpoint="Decision register viewpoint", std="Layered", adm="Phase G: Implementation Governance",
        phases=["G/H"], segment="governance", stakeholders="Architecture board; head of payments; head of fraud",
        concerns="Which decisions are binding, why, and who pays for them",
        blurb="Four decisions make a final payment safe: funds at any hour, no blind resend, one fraud decision, and a "
              "clear warning on a payee mismatch.",
        height=500, hide={"Flow", "Serving", "Realization"},
        nodes=columns(["p_thin", "rq_once", "p_check", "c_rtr13"], 20, 240, 60, 45, 35)
        + columns(["adr_006", "adr_007", "adr_008", "adr_009"], 145, 240, 95, 45, 35)
        + columns(["ac_bal", "ac_rtrgw", "ac_fraud", "ac_party"], 300, 240, 60, 45, 35)
        + [box("wp5", 35, 415, 525, 55), box("wp6", 605, 415, 525, 55)],
    ),
]
