"""Diagram layouts for the Larkwater Bank model."""
from archikit import box, make_view, row
from archikit.maturity import scorecard_nodes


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
    return box(key, x, 30, w, 735, [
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
              "fulfilment, model risk, evidence, fraud, data sharing, most of cyber security, finance, people and vendors need the most work.",
        height=820,
        nodes=[
            box("cap_lend", 20, 20, 1160, 140, row(["cap_orig", "cap_decide", "cap_agree", "cap_fulfil"], 60, w=200, h=75, x0=20, x1=1180)),
            box("cap_trust", 20, 180, 1160, 140,
                row(["cap_party", "cap_kyc", "cap_fraud", "cap_control", "cap_recover"], 220, w=200, h=75, x0=20, x1=1180)),
            box("cap_enable", 20, 340, 1160, 140,
                row(["cap_core", "cap_pay", "cap_liq", "cap_mrm", "cap_data", "cap_res"], 380, w=170, h=75, x0=20, x1=1180)),
            box("cap_open", 20, 500, 400, 140, row(["cap_share", "cap_partner"], 540, w=170, h=75, x0=20, x1=420)),
            box("cap_secure", 440, 500, 740, 140,
                row(["cap_access", "cap_crypto", "cap_detect", "cap_respond"], 540, w=160, h=75, x0=440, x1=1180)),
            box("cap_run", 20, 660, 1160, 140, row(["cap_r2r", "cap_p2p", "cap_h2r", "cap_vendor"], 700, w=200, h=75, x0=20, x1=1180)),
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
        blurb="Credit and fraud decisions, staff access and the security base come first. The new ledger, instant "
              "payments, open banking and the finance core follow.",
        height=1250, hide={"Flow", "Serving", "Realization"},
        nodes=[plateau("pl_base", 20, 350, ["ac_branch", "ac_core", "ac_oldfin", "ac_oldhr"]),
               plateau("pl_t1", 425, 350, ["ac_core", "ac_los", "ac_docs", "ac_decide", "ac_registry", "ac_audit", "ac_fraud",
                                          "ac_case", "ac_ciam", "ac_siem", "ac_oldfin", "ac_wd", "ac_iga"]),
               plateau("pl_tgt", 830, 350, ["ac_core", "ac_los", "ac_docs", "ac_decide", "ac_registry", "ac_audit",
                                            "ac_fraud", "ac_case", "ac_ciam", "ac_siem", "ac_ledger", "ac_payhub", "ac_bal", "ac_rtrgw",
                                            "ac_apigw", "ac_datasvc", "ac_s4", "ac_wd", "ac_acct", "ac_iga"])]
        + columns(["gap_rekey", "gap_dec"], 800, 170, 60, 10, 425) + columns(["gap_fraud", "gap_trust"], 870, 170, 60, 10, 425)
        + columns(["gap_ledger", "gap_pay"], 800, 170, 60, 10, 830) + columns(["gap_hours", "gap_share"], 870, 170, 60, 10, 830)
        + [box("gap_leaver", 425, 940, 350, 40), box("gap_fin", 830, 940, 350, 40)]
        + columns(["wp1", "wp2"], 1040, 170, 65, 10, 425) + columns(["wp6", "wp8"], 1115, 170, 65, 10, 425)
        + columns(["wp3", "wp4"], 1040, 170, 65, 10, 830) + columns(["wp5", "wp7"], 1115, 170, 65, 10, 830)
        + [box("wp9", 425, 1190, 350, 40), box("wp10", 830, 1190, 350, 40)],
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
    make_view(
        "open-motivation", "Motivation: data and security", "Why Larkwater is opening its data and raising its defences",
        viewpoint="Motivation viewpoint", std="Motivation", adm="Preliminary and Phase A: Architecture Vision",
        phases=["P/A", "RM"], segment="strategy", stakeholders="Board; CISO; Bank of Canada; account holders",
        concerns="Why open banking and security are one programme",
        blurb="Sharing data with partners opens a new way in, so the security base has to come first. The customer keeps "
              "control of the data throughout.",
        height=660,
        nodes=[box("stk_open", 45, 20, 160, 55), box("stk_boc", 235, 20, 160, 55), box("stk_ciso", 435, 20, 720, 55),
               box("drv_data", 45, 125, 350, 60), box("drv_attack", 435, 125, 450, 60), box("drv_quantum", 925, 125, 230, 60),
               box("as_scrape", 45, 235, 350, 60), box("as_flat", 435, 235, 210, 60), box("as_apart", 675, 235, 210, 60),
               box("as_crypto", 925, 235, 230, 60), box("g_open", 45, 345, 350, 60), box("g_secure", 435, 345, 720, 60),
               box("o_scrape", 45, 455, 160, 60), box("o_revoke", 235, 455, 160, 60), box("o_detect", 435, 455, 450, 60),
               box("o_crypto", 925, 455, 230, 60), box("rq_token", 45, 565, 160, 65), box("rq_revoke", 235, 565, 160, 65),
               box("rq_detect", 435, 565, 450, 65), box("rq_agile", 925, 565, 230, 65)],
    ),
    make_view(
        "sharing-stream", "Value stream: data", "Value stream: request to shared data",
        viewpoint="Value stream viewpoint", std="Layered", adm="Phase B: Business Architecture",
        phases=["P/A", "B"], segment="strategy", stakeholders="Head of open banking; account holders",
        concerns="Which capabilities each stage depends on",
        blurb="The customer agrees with the partner first, then proves who they are and confirms at the bank. They can "
              "withdraw at any time.",
        height=570,
        nodes=columns(["cap_partner", "cap_access", "cap_party", "cap_share", "cap_control"], 20, 170, 60, 60, 45)
        + [box("vs_share", 20, 150, 1160, 115, columns(["vd1", "vd2", "vd3", "vd4", "vd5"], 185, 170, 64, 60, 45))]
        + [box("cap_crypto", 620, 335, 170, 60), box("cap_detect", 850, 335, 170, 60)]
        + columns(["stk_open", "val_choice"], 470, 170, 65, 60, 45),
    ),
    make_view(
        "sharing-journey", "Data sharing (layered)", "Layered view: share account data with a partner",
        viewpoint="Layered viewpoint", std="Layered", adm="Phases B, C and D", phases=["B", "C", "D"],
        segment="openbanking", stakeholders="Product owner; solution architects; Bank of Canada",
        concerns="How consent is given, used and withdrawn through every layer",
        blurb="The customer signs in at the bank, so the partner never sees a password. Withdrawing consent also cancels "
              "the partner's tokens.",
        height=790, hide={"Flow", "Association"},
        nodes=columns(["ba_partner", "bs_share", "ba_holder", "bi_app"], 20, 200, 60, 105, 45)
        + columns(["be_dreq", None, None, "be_shared"], 130, 200, 60, 105, 45)
        + [box("bp_shareflow", 30, 235, 1140, 125,
               columns(["bp_checkpartner", "bp_signin", "bp_confirmshare", "bp_release", "bp_manage"], 275, 190, 60, 40, 45))]
        + columns(["as_partner", "as_authz", "as_consent", "as_dataapi", "as_revoke"], 410, 190, 60, 40, 45)
        + columns(["ac_partnerdir", "ac_ciam", "ac_party", "ac_apigw"], 520, 190, 60, 40, 45)
        + [box("ts_run", 45, 630, 1110, 50), box("n_k8s", 45, 720, 1110, 50)],
    ),
    make_view(
        "partner-access", "Partner access", "Application cooperation for partner access",
        viewpoint="Application cooperation viewpoint", std="Layered", adm="Phase C: Information Systems Architecture",
        phases=["C"], segment="openbanking", stakeholders="Solution architects; CISO",
        concerns="What is checked before a partner receives any data",
        blurb="On every call, the gateway checks the partner, the token and the consent. It reads from a copy, so partner "
              "traffic never reaches the ledgers or the core.",
        height=640,
        nodes=columns(["as_registry", "do_partner", "do_consent", "ac_consentui"], 30, 200, 65, 110, 35)
        + columns([None, "ac_partnerdir", "ac_party"], 160, 200, 65, 110, 35)
        + columns(["ba_partner", None, "ac_apigw", "ac_siem"], 300, 200, 65, 110, 35)
        + columns([None, "as_dataapi", "ac_datasvc", "ac_ciam"], 430, 200, 65, 110, 35)
        + columns([None, "ac_core", "do_shared", "do_token"], 560, 200, 65, 110, 35),
    ),
    make_view(
        "threats", "Threats and controls", "From threat to requirement to control to what it protects",
        viewpoint="Risk and security viewpoint", std="Layered", adm="Phase C and D, with Requirements Management",
        phases=["C", "D", "RM"], segment="security", stakeholders="CISO; chief risk officer; OSFI",
        concerns="Whether each main threat has a control, and what that control protects",
        blurb="Each column starts with a threat and ends with the part of the bank it aims at. Threats are modelled as "
              "assessments and controls as components or services.",
        height=560, hide={"Flow", "Access"},
        nodes=columns(["th_ato", "th_partner", "th_message", "th_ransom", "th_admin", "th_supply"], 30, 170, 100, 24, 30)
        + columns(["rq_mfa", "rq_token", "rq_sign", "rq_vault", "rq_priv", "rq_build"], 185, 170, 85, 24, 30)
        + [box("ac_ciam", 30, 325, 364, 65)]
        + columns([None, None, "ts_hsm", "ts_vault", "ac_pam", "ac_pipeline"], 325, 170, 65, 24, 30)
        + columns(["ac_payui", "ac_apigw", "ac_rtrgw", "ac_ledger", "ac_core", "n_k8s"], 455, 170, 65, 24, 30),
    ),
    make_view(
        "trust-zones", "Trust zones", "Trust zones and the services that guard them",
        viewpoint="Trust boundary viewpoint", std="Layered", adm="Phases C and D: Application and Technology Architecture",
        phases=["C", "D"], segment="security", stakeholders="CISO; head of infrastructure",
        concerns="Where callers are identified and which path reaches the money",
        blurb="Outside parties reach only the edge zone. Being inside a zone earns no trust, because each call still has "
              "to prove who is making it.",
        height=640,
        nodes=[box("z_out", 20, 20, 230, 380, [box("as_rtr", 40, 65, 190, 65), box("as_registry", 40, 185, 190, 65),
                                               box("ba_partner", 40, 305, 190, 65)]),
               box("z_edge", 315, 20, 230, 380, [box("ac_rtrgw", 335, 65, 190, 65), box("ac_ciam", 335, 185, 190, 65),
                                                 box("ac_apigw", 335, 305, 190, 65)]),
               box("z_service", 610, 20, 230, 380, [box("ac_payhub", 630, 65, 190, 65), box("ac_partnerdir", 630, 185, 190, 65),
                                                    box("ac_datasvc", 630, 305, 190, 65)]),
               box("z_core", 905, 20, 230, 380, [box("ac_bal", 925, 65, 190, 65), box("ac_ledger", 925, 185, 190, 65),
                                                 box("ac_core", 925, 305, 190, 65)]),
               box("z_sec", 20, 480, 1115, 130, [box("n_hsm", 40, 525, 190, 65), box("ac_siem", 335, 525, 190, 65),
                                                 box("n_vault", 630, 525, 190, 65), box("ac_pam", 925, 525, 190, 65)])],
    ),
    make_view(
        "incident-response", "Incident response", "Layered view: respond to a cyber incident",
        viewpoint="Layered viewpoint", std="Layered", adm="Phases B, C and D", phases=["B", "C", "D"],
        segment="security", stakeholders="CISO; head of fraud; OSFI",
        concerns="How the bank contains an attack, meets its deadlines and helps the customers affected",
        blurb="Security and fraud share signals both ways. When customers are affected, the incident opens fraud cases, so "
              "nobody has to report the same problem twice.",
        height=620,
        nodes=columns(["be_secalert", "br_soc", None, "be_restored"], 20, 255, 60, 30, 45)
        + [box("bp_incident", 30, 130, 1140, 120,
               columns(["bp_triage", "bp_contain", "bp_notify", "bp_restore"], 170, 255, 60, 30, 45))]
        + columns(["as_detect", "as_revoke", "as_incident", "ts_vault"], 300, 255, 60, 30, 45)
        + columns(["ac_siem", "ac_ciam", "ac_incident", "n_vault"], 410, 255, 60, 30, 45)
        + columns(["ac_fraud", "ac_profile", "ac_case", "do_incident"], 530, 255, 60, 30, 45),
    ),
    make_view(
        "security-compliance", "Data and security rules", "Open banking and security: from rule to requirement to control",
        viewpoint="Compliance viewpoint", std="Layered", adm="Phase A, with Requirements Management and Phase G",
        phases=["P/A", "G/H", "RM"], segment="risk", stakeholders="Chief compliance officer; CISO; Bank of Canada; OSFI",
        concerns="Which rule applies and what meets it",
        blurb="Two of these sources bind the bank today: the incident advisory and Guideline B-13. The open banking "
              "regulations are a draft, and the critical systems act is not in force.",
        height=500, hide={"Flow", "Serving"},
        nodes=[box("stk_boc", 20, 20, 575, 55), box("stk_osfi", 615, 20, 425, 55), box("c_cdb", 20, 120, 425, 105),
               box("c_fapi", 465, 120, 130, 105), box("c_b13", 615, 120, 130, 105), box("c_incident", 763, 120, 130, 105),
               box("c_pqc", 911, 120, 130, 105), box("c_ccspa", 1059, 120, 130, 105),
               box("rq_partner", 20, 250, 130, 90), box("rq_renew", 168, 250, 130, 90), box("rq_avail", 315, 250, 130, 90),
               box("rq_token", 465, 250, 130, 90), box("rq_detect", 615, 250, 130, 90), box("rq_report", 763, 250, 130, 90),
               box("rq_agile", 911, 250, 130, 90), box("rq_build", 1059, 250, 130, 90),
               box("ac_partnerdir", 20, 395, 130, 75), box("ac_party", 168, 395, 130, 75), box("ac_apigw", 315, 395, 130, 75),
               box("ac_ciam", 465, 395, 130, 75), box("ac_siem", 615, 395, 130, 75), box("ac_incident", 763, 395, 130, 75),
               box("ac_cryptoinv", 911, 395, 130, 75), box("ac_pipeline", 1059, 395, 130, 75)],
    ),
    make_view(
        "crypto", "Encryption", "Replaceable encryption",
        viewpoint="Technology and security viewpoint", std="Layered", adm="Phase D: Technology Architecture",
        phases=["D"], segment="security", stakeholders="CISO; head of infrastructure; OSFI",
        concerns="How the bank can change algorithms without redesigning its systems",
        blurb="Applications ask one service to sign or protect, and never choose the algorithm. The inventory shows what "
              "has to move to quantum-safe algorithms, and in which order.",
        height=440, hide={"Flow"},
        nodes=columns(["c_pqc", "rq_agile", "ac_cryptoinv", "do_crypto"], 30, 200, 65, 110, 35)
        + columns([None, "rq_cyber", "ts_key", "n_region_a"], 185, 200, 65, 110, 35)
        + columns(["ac_rtrgw", "ac_ciam", "ts_hsm", "n_hsm"], 340, 200, 65, 110, 35),
    ),
    make_view(
        "security-bian", "BIAN: data and security", "Open banking and security: capabilities, BIAN service domains and components",
        viewpoint="Reference model mapping", std="Layered", adm="Phases B and C: Business and Application Architecture",
        phases=["B", "C"], segment="security", stakeholders="Enterprise and solution architects",
        concerns="Whether service boundaries follow the industry reference model",
        blurb="Customer Consent and Partner Management were added to the BIAN landscape in version 14.0. The public "
              "BIAN list shows few security domains, so two of them cover most of this area.",
        height=420, hide={"Flow", "Access"},
        nodes=bian_lane([
            ("cap_share", "sd_consent", "ac_party"), ("cap_partner", "sd_partner", "ac_partnerdir"),
            ("cap_access", "sd_partyauth", "ac_ciam"), ("cap_access", "sd_empaccess", "ac_pam")], 25)
        + bian_lane([
            ("cap_crypto", "sd_secadvise", "ac_cryptoinv"), ("cap_detect", "sd_secassure", "ac_siem"),
            ("cap_respond", "sd_secassure", "ac_siem")], 625),
    ),
    make_view(
        "security-decisions", "Data and security decisions", "Architecture decisions for open banking and security",
        viewpoint="Decision register viewpoint", std="Layered", adm="Phase G: Implementation Governance",
        phases=["G/H"], segment="governance", stakeholders="Architecture board; CISO; head of open banking",
        concerns="Which decisions are binding, why, and who pays for them",
        blurb="Open banking stays read-only until the law allows partner payments. When it does, partners use the same "
              "payment path and fraud decision as the bank's own app.",
        height=500, hide={"Flow", "Serving", "Realization"},
        nodes=columns(["as_scrape", "p_read", "c_fapi", "p_verify", "as_apart", "rq_agile"], 20, 165, 65, 27, 35)
        + columns(["adr_010", "adr_012", "adr_011", "adr_013", "adr_014", "adr_015"], 145, 165, 115, 27, 35)
        + columns(["ac_apigw", "as_init", "ac_ciam", "ts_iam", "ac_siem", "ac_cryptoinv"], 315, 165, 60, 27, 35)
        + [box("wp7", 35, 425, 357, 50), box("wp8", 419, 425, 741, 50)],
    ),
    make_view(
        "enterprise-motivation", "Motivation: finance and people", "Why Larkwater is replacing its finance and HR systems",
        viewpoint="Motivation viewpoint", std="Motivation", adm="Preliminary and Phase A: Architecture Vision",
        phases=["P/A", "RM"], segment="strategy", stakeholders="CFO; chief people officer; OSFI",
        concerns="Why these systems change and what the bank must keep in its own hands",
        blurb="Support for the finance system is running out, staff access is managed by hand, and no vendor exit has been "
              "tested. Two principles keep the answer independent of any vendor.",
        height=760,
        nodes=columns(["stk_cfo", "stk_people", "stk_osfi"], 20, 330, 55, 60, 45)
        + columns(["drv_erp", "drv_staff", "drv_vendor"], 125, 330, 60, 60, 45)
        + columns(["as_close", "as_leaver", "as_exit"], 235, 330, 60, 60, 45)
        + columns(["g_books", "g_people", "g_vendor"], 345, 330, 60, 60, 45)
        + columns(["o_close", "o_leaver", "o_exit"], 455, 330, 60, 60, 45)
        + columns(["rq_journal", "rq_leaver", "rq_exit"], 565, 330, 60, 60, 45)
        + [box("p_clean", 45, 675, 330, 60), box("p_need", 825, 675, 330, 60)],
    ),
    make_view(
        "building-blocks", "Need to vendor", "From need to generic application, product, vendor and hosting",
        viewpoint="Building block viewpoint", std="Layered", adm="Phases C, D and E: building blocks and solution choice",
        phases=["C", "D", "E/F"], segment="enterprise", stakeholders="Chief architect; CFO; vendor manager",
        concerns="What the bank needs, what it chose, and what changes if the vendor changes",
        blurb="The upper rows name no vendor. The product, contract and hosting below them can be replaced, and the needs "
              "above stay the same.",
        height=800, hide={"Flow", "Access"},
        nodes=columns(["cap_r2r", "cap_p2p", None, "cap_h2r"], 20, 200, 60, 110, 35)
        + columns(["sd_finacct", "sd_procure"], 125, 200, 60, 110, 35)
        + columns(["sd_empcontract"], 125, 200, 60, 0, 810) + [box("sd_emppay", 1025, 125, 145, 60)]
        + [box("ac_erp", 35, 240, 510, 60), box("ac_extplat", 590, 240, 175, 60), box("ac_corehr", 810, 240, 360, 60)]
        + [box("ac_s4", 35, 365, 510, 60), box("ac_btp", 590, 365, 175, 60), box("ac_wd", 810, 365, 360, 60)]
        + [box("ct_sap", 35, 500, 200, 60), box("br_vendor", 505, 500, 200, 60), box("ct_wd", 970, 500, 200, 60)]
        + [box("ba_sap", 35, 660, 200, 60), box("ba_workday", 970, 660, 200, 60)]
        + [box("z_vendor", 325, 620, 555, 140, [box("n_sap", 345, 670, 230, 65), box("n_wd", 630, 670, 230, 65)])],
    ),
    make_view(
        "worker-journey", "Staff change (layered)", "Layered view: a staff change sets access, pay and cost",
        viewpoint="Layered viewpoint", std="Layered", adm="Phases B, C and D", phases=["B", "C", "D"],
        segment="enterprise", stakeholders="Chief people officer; CISO; CFO",
        concerns="How one record drives access, pay and cost",
        blurb="HR records a change once. Access, payroll and the general ledger follow from that record, so a leaver loses "
              "access without anyone sending an email.",
        height=680, hide={"Flow"},
        nodes=columns(["be_change", "be_accessdone", "bs_worker", "ba_worker"], 20, 255, 60, 30, 45)
        + [box("bp_worker", 30, 130, 1140, 120,
               columns(["bp_record", "bp_setaccess", "bp_paystaff", "bp_postcost"], 170, 255, 60, 30, 45))]
        + columns(["as_worker", "as_access", "as_payroll", "as_gl"], 305, 255, 60, 30, 45)
        + columns(["ac_corehr", "ac_iga", None, "ac_erp"], 420, 255, 60, 30, 45)
        + columns(["do_worker", "rq_leaver", "rq_worker", "do_journal"], 550, 255, 60, 30, 45),
    ),
    make_view(
        "enterprise-integration", "Finance and HR data flows", "Application cooperation for finance and HR",
        viewpoint="Application cooperation viewpoint", std="Layered", adm="Phase C: Information Systems Architecture",
        phases=["C"], segment="enterprise", stakeholders="Solution architects; CFO; chief people officer",
        concerns="Which system owns each record and how it reaches the others",
        blurb="HR owns the worker record and finance owns cost centers and journals. Vendor products exchange data only "
              "through the bank's hub. Loans and payments reach the ledger through the accounting hub.",
        height=560, hide={"Serving"},
        nodes=columns(["do_worker", "do_costc", "do_journal"], 30, 200, 65, 110, 35)
        + columns(["ac_corehr", "ac_int", "ac_erp"], 170, 200, 65, 110, 35)
        + columns([None, "ac_iga", "ac_acct"], 310, 200, 65, 110, 35)
        + columns([None, "ac_pam", "ac_ledger", "ac_core"], 450, 200, 65, 110, 35)
        + [box("ac_payhub", 35, 450, 200, 65)],
    ),
    make_view(
        "vendor-risk", "Vendor risk", "Vendor risk: from guideline to requirement to control",
        viewpoint="Compliance viewpoint", std="Layered", adm="Phase G: Implementation Governance, with Requirements Management",
        phases=["G/H", "RM"], segment="enterprise", stakeholders="Vendor manager; chief risk officer; OSFI",
        concerns="What the contracts must contain and how the bank would leave",
        blurb="OSFI's vendor guideline leads to four requirements. The two contracts meet three of them. The exit plan stays "
              "in the bank's own register, because a contract alone does not prove that an exit works.",
        height=590, hide={"Flow"},
        nodes=[box("stk_osfi", 35, 20, 1120, 50), box("c_b10", 35, 115, 1120, 55)]
        + columns(["rq_where", "rq_check", "rq_tell", "rq_exit"], 220, 250, 65, 40, 35)
        + [box("ct_sap", 35, 350, 395, 60), box("ct_wd", 470, 350, 395, 60), box("ac_vendorreg", 905, 350, 250, 60)]
        + [box("ba_sap", 35, 480, 170, 60), box("br_vendor", 365, 480, 170, 60), box("ba_workday", 695, 480, 170, 60),
           box("do_vendor", 905, 480, 250, 60)],
    ),
    make_view(
        "enterprise-bian", "BIAN: finance and people", "Finance, people and vendors: capabilities, BIAN service domains and components",
        viewpoint="Reference model mapping", std="Layered", adm="Phases B and C: Business and Application Architecture",
        phases=["B", "C"], segment="enterprise", stakeholders="Enterprise and solution architects",
        concerns="Whether service boundaries follow the industry reference model",
        blurb="BIAN covers the bank's internal functions too, so finance, buying and staff use the same vocabulary as "
              "lending and payments.",
        height=325, hide={"Flow", "Access"},
        nodes=bian_lane([
            ("cap_r2r", "sd_finacct", "ac_erp"), ("cap_p2p", "sd_procure", "ac_erp"),
            ("cap_vendor", "sd_supplier", "ac_vendorreg")], 25)
        + bian_lane([("cap_h2r", "sd_empcontract", "ac_corehr"), ("cap_h2r", "sd_emppay", "ac_corehr")], 625),
    ),
    make_view(
        "enterprise-decisions", "Finance and HR decisions", "Architecture decisions for finance, people and vendors",
        viewpoint="Decision register viewpoint", std="Layered", adm="Phase G: Implementation Governance",
        phases=["G/H"], segment="governance", stakeholders="Architecture board; CFO; chief people officer; vendor manager",
        concerns="Which decisions are binding, why, and who pays for them",
        blurb="Choosing two vendors means more integration to own, so the bank keeps the hub, the records and the exit plan "
              "in its own hands.",
        height=570, hide={"Flow", "Serving", "Realization", "Specialization"},
        nodes=columns(["rq_worker", "p_need", "p_clean", "c_b10"], 20, 250, 60, 40, 35)
        + columns(["adr_017", "adr_016", "adr_018", "adr_019"], 140, 250, 85, 40, 35)
        + columns(["ac_corehr", "ac_s4", "ac_extplat", "ac_int"], 285, 250, 60, 40, 35)
        + columns([None, "ac_wd", "rq_ext", "ac_vendorreg"], 375, 250, 60, 40, 35)
        + [box("wp9", 35, 490, 540, 50), box("wp10", 615, 490, 540, 50)],
    ),
    make_view(
        "maturity-scorecard", "Maturity scorecard", "Architecture maturity scorecard: nine characteristics",
        viewpoint="Architecture capability assessment", std="Layered", adm="Preliminary phase and Phase G: Implementation Governance",
        phases=["P/A", "G/H"], segment="governance", stakeholders="Board and executives; internal audit; chief architect",
        concerns="How mature the architecture practice is, on what evidence, and where it should stop",
        blurb="Each characteristic is scored on its own, beside the element that supplies its evidence. The bank starts at level 2, "
              "with four characteristics already at level 3, and aims for level 4. Only IT security goes to level 5, because OSFI "
              "already expects it to be measured and improved.",
        height=615, hide={"Realization", "Serving", "Assignment"},
        nodes=scorecard_nodes({
            "am_process": "bp_archgov", "am_develop": "p_bian", "am_business": "bo_outled", "am_senior": "stk_board",
            "am_units": "br_domarch", "am_comms": "ac_repo", "am_security": "cap_secure", "am_govern": "ac_archchk",
            "am_invest": "ac_vendorreg"}, assessor="br_matur", process="bp_matur", outcome="o_matur"),
    ),
    make_view(
        "maturity-roadmap", "Maturity roadmap", "Architecture maturity roadmap 2026 to 2029",
        viewpoint="Implementation and migration viewpoint", std="Layered",
        adm="Phases E and F: Opportunities, Solutions and Migration Planning", phases=["E/F"], segment="governance",
        stakeholders="Board and executives; chief architect",
        concerns="Which steps raise the practice, when each is funded and what proves it worked",
        blurb="WP11 has three stages, and an independent assessment comes before the money for each next step. Stage 3 follows the "
              "last plateau, because level 4 needs a year of actual results.",
        height=790, hide={"Flow", "Serving", "Assignment"},
        nodes=[box("gap_prac", 15, 15, 1170, 45)]
        + columns(["pl_base", "pl_t1", "pl_tgt", "o_matur"], 95, 270, 60, 30, 15)
        + columns([None, "dl_st1", "dl_st2", "dl_st3"], 195, 270, 70, 30, 15)
        + [box("c_b13", 15, 200, 255, 60), box("ie_acmm0", 15, 350, 230, 70),
           box("wp11", 300, 310, 890, 120, columns(["st_1", "st_2", "st_3"], 345, 255, 70, 45, 315)),
           box("ie_acmm3", 550, 480, 215, 80), box("ie_acmm4", 915, 480, 255, 80)]
        + [box("ba_arch", 15, 605, 140, 70), box("bo_outled", 170, 605, 140, 70), box("ac_repo", 325, 605, 135, 70),
           box("ac_archchk", 475, 605, 150, 70), box("br_domarch", 780, 605, 170, 70)]
        + columns(["rq_inventory", "rq_where", "rq_ext"], 720, 240, 60, 20, 170),
    ),
]
