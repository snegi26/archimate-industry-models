"""Diagram layouts. Coordinates are absolute; connections are added from the model.

Each view names its closest NAF v4.1 viewpoint and DoDAF 2.02 model, so a defence reader can find
the equivalent. The match is by purpose; the views do not claim conformance to either framework.
"""
from archikit import box, make_view, row


def frameworks(naf, dodaf):
    return {"NAF v4.1 viewpoint": naf, "DoDAF 2.02 model": dodaf}


VIEWS = [
    make_view(
        "motivation", "Motivation", "Why the relief force is changing",
        viewpoint="Motivation viewpoint", std="Motivation",
        adm="Preliminary and Phase A: Architecture Vision", phases=["P/A"], segment="strategy",
        stakeholders="Defence board; relief force commander",
        concerns="Why change, and how success is measured",
        props=frameworks("C2 Enterprise Vision", "CV-1 Vision"),
        blurb="Four drivers and what today's way of working costs, the goals that answer them, and the measurable "
              "outcomes and principles every later view must honour.",
        height=690,
        nodes=row(["stk_ready", "stk_cmd", "stk_board", "stk_partner", "stk_sec"], 20, w=190, gap=40)
        + row(["drv_notice", "drv_ops", "drv_coal", "drv_threat"], 130, w=230, gap=50)
        + row(["as_ready", "as_stale", "as_slow", "as_manual"], 245, w=230, gap=50)
        + row(["g_ready", "g_picture", "g_field", "g_share"], 360, w=230, gap=50)
        + row(["o_ready", "o_fresh", "o_18m", "o_release"], 475, w=230, gap=50)
        + row(["p_judge", "p_offline", "p_open", "p_data"], 600, w=230, gap=50),
    ),
    make_view(
        "capabilities", "Capability map", "Capability map with maturity heat map",
        viewpoint="Capability map viewpoint", std="Capability Map",
        adm="Phase B: Business Architecture", phases=["B"], segment="strategy",
        stakeholders="Defence board; capability sponsor",
        concerns="Which capabilities need investment",
        props=frameworks("C1 Capability Taxonomy", "CV-2 Capability Taxonomy"),
        blurb="What the force must be able to do. The deeper the colour, the bigger the gap between current and target "
              "maturity. The five deepest are what the three increments deliver.",
        height=540,
        nodes=[box("cap_log", 20, 20, 560, 120, row(["cap_vis", "cap_demand", "cap_dist"], 60, w=165, gap=15, x0=20, x1=580)),
         box("cap_c2", 620, 20, 560, 120, row(["cap_coord", "cap_share"], 60, w=240, gap=30, x0=620, x1=1180)),
         box("res_people", 217, 170, 165, 60), box("res_stock", 397, 170, 165, 60),
         box("cap_force", 20, 410, 1160, 120, row(["cap_assess", "cap_people", "cap_equip", "cap_train"], 450, w=240, gap=40, x0=20, x1=1180)),
         box("cap_cis", 20, 260, 360, 120, row(["cap_edge", "cap_conn"], 300, w=155, gap=15, x0=20, x1=380)),
         box("cap_prot", 420, 260, 360, 120, row(["cap_dcs", "cap_assure"], 300, w=155, gap=15, x0=420, x1=780)),
         box("cap_dev", 820, 260, 360, 120, row(["cap_req", "cap_acq"], 300, w=155, gap=15, x0=820, x1=1180))],
    ),
    make_view(
        "value-stream", "Value stream", "From mission need to fielded capability",
        viewpoint="Value stream viewpoint", std="Layered",
        adm="Phases B and G: Business Architecture and Implementation Governance", phases=["B", "G/H"], segment="delivery",
        stakeholders="Capability sponsor; authorizing officer; delivery team",
        concerns="How a need becomes something units can use, and who decides",
        props=frameworks("C4 Standard Processes", "CV-6 Capability to Operational Activities Mapping"),
        blurb="Seven stages from a need seen on operations to a capability in use, the capabilities that serve each stage, and "
              "the delivery process. Security evidence is gathered during the build, so authorization is a decision, not a surprise.",
        height=860,
        nodes=row(["stk_cmd", "val_ready"], 20, w=230, gap=120)
        + [box("vs_need", 15, 115, 1150, 115, row([f"vs{i}" for i in range(1, 8)], 155, w=146, gap=14, x0=15, x1=1165))]
        + row(["cap_coord", "cap_req", "cap_dcs", "cap_acq", "cap_assure", "cap_edge", "cap_vis"], 280, w=146, gap=14, x0=15, x1=1165)
        + [box(k, 38 + i * 227, 400, 195, 55) for i, k in enumerate(["br_sponsor", "ba_team", "br_assessor", "br_ao"])]
        + [box("bp_incr", 15, 510, 1150, 110,
               row(["bp_specify", "bp_build", "bp_assess", "bp_authorize", "bp_field"], 548, w=195, h=55, gap=32, x0=15, x1=1165))]
        + [box(k, 38 + i * 227, 670, 195, 60) for i, k in enumerate(["bo_need", "ba_supplier", "bo_evidence", "bo_ato"])]
        + [box("ct_supply", 265, 765, 195, 80)],
    ),
    make_view(
        "resupply", "Resupply thread", "Resupply a relief unit, from request to receipt",
        viewpoint="Layered viewpoint", std="Layered",
        adm="Phases B and C: Business and Information Systems Architecture", phases=["B", "C"], segment="logistics",
        stakeholders="Relief force commander; supply clerks; planners",
        concerns="How a unit gets supplies when the link is down",
        props=frameworks("L4 Logical Activities", "OV-5b Operational Activity Model"),
        blurb="The operational thread. A clerk records a request on a tablet with or without a link; the coordination centre "
              "sees one picture, with the age of each report, and allocates stock.",
        height=720,
        nodes=row(["ba_unit", "br_clerk", "bs_picture", "br_planner", "ba_lcc"], 20, w=190, gap=45)
        + [box("be_low", 20, 210, 140, 60),
           box("bp_resupply", 185, 170, 995, 120,
               row(["bp_request", "bp_update", "bp_decide", "bp_move", "bp_confirm"], 210, w=165, gap=25, x0=185, x1=1180))]
        + [box("bo_request", 20, 340, 170, 60), box("bo_status", 790, 340, 170, 60)]
        + [box("do_request", 20, 455, 170, 60), box("as_request", 215, 455, 180, 60),
           box("as_picture", 490, 455, 200, 60), box("do_status", 790, 455, 170, 60)]
        + [box("ac_field", 215, 560, 180, 60), box("ac_picture", 490, 560, 200, 60), box("ac_nls", 790, 560, 170, 60)]
        + [box("ac_label", 20, 650, 150, 60), box("as_label", 215, 650, 180, 60), box("ts_sync", 490, 650, 200, 60)],
    ),
    make_view(
        "readiness", "Readiness", "Which units can go, and what to fix first",
        viewpoint="Layered viewpoint", std="Layered",
        adm="Phases B and C: Business and Information Systems Architecture", phases=["B", "C"], segment="readiness",
        stakeholders="Readiness lead; unit commanders",
        concerns="Whether a unit can leave within its notice to move, and why not",
        props=frameworks("L4 Logical Activities", "OV-5b Operational Activity Model"),
        blurb="The second thread. Four systems feed one rating service every day, and the supply picture from the first "
              "increment is one of them. The unit commander confirms or overrides each rating, and a warning order "
              "starts the choice of units to send.",
        height=780,
        nodes=[box("ba_rcell", 20, 20, 190, 60), box("br_analyst", 250, 20, 190, 60), box("br_ucmd", 550, 20, 190, 60),
               box("bs_ready", 780, 20, 190, 60), box("ba_lcc", 1000, 20, 180, 60),
               box("bp_ready", 20, 200, 960, 120,
                   row(["bp_collect", "bp_rate", "bp_judge", "bp_gap", "bp_select"], 240, w=165, gap=25, x0=20, x1=980)),
               box("be_order", 1020, 240, 160, 60),
               box("bo_rating", 415, 380, 170, 60), box("bo_plan", 605, 380, 170, 60), box("bo_ntm", 990, 380, 170, 60),
               box("as_rate", 210, 500, 180, 60), box("do_ready", 415, 500, 170, 60), box("as_match", 795, 500, 180, 60),
               box("ac_ready", 300, 610, 675, 60),
               box("do_rules", 1010, 610, 170, 60)]
        + [box(k, 300 + i * 175, 710, 150, 60) for i, k in enumerate(["ac_hr", "ac_maint", "ac_train", "ac_picture"])],
    ),
    make_view(
        "readiness-trust", "Readiness: trust & protection", "Why a rating can be trusted, and who may see it",
        viewpoint="Requirements realization viewpoint (motivation to technology)", std="Layered",
        adm="Phases A, C, D and G, with Requirements Management", phases=["P/A", "C", "D", "G/H", "RM"], segment="readiness",
        stakeholders="Readiness lead; security authority; unit commanders",
        concerns="How ratings are explained, challenged and protected",
        props=frameworks("L8 Logical Constraints", "None (fit-for-purpose view)"),
        blurb="A rating is calculated from source data against a published four-pillar model, explained, and open to a "
              "commander's override. Combined readiness data is more sensitive than its parts, so it stays on the "
              "national network and has no route to partners.",
        height=690,
        nodes=row(["stk_ready", "g_ready", "p_judge", "drv_threat"], 20, w=220, gap=70)
        + [box("c_pets", 25, 135, 220, 60), box("o_ready", 315, 135, 200, 60), box("p_data", 955, 135, 220, 60)]
        + row(["do_rules", "rq_src", "rq_why", "rq_over", "rq_agg"], 260, w=200, h=65, gap=37)
        + [box("adr_006", 725, 385, 200, 80), box("adr_007", 960, 385, 200, 80),
           box("ac_ready", 20, 385, 675, 80)]
        + [box("art_ready", 20, 510, 160, 60), box("ts_nat", 190, 510, 160, 60), box("ts_feed", 360, 510, 160, 60),
           box("as_decide", 530, 510, 165, 60), box("do_ready", 725, 510, 200, 60)]
        + [box("ss_k8s", 20, 610, 330, 60), box("ss_feed", 360, 610, 160, 60), box("ac_pdp", 530, 610, 165, 60)],
    ),
    make_view(
        "sharing", "Coalition sharing", "Release part of the picture to partners",
        viewpoint="Layered viewpoint", std="Layered",
        adm="Phases B and C: Business and Information Systems Architecture", phases=["B", "C"], segment="coalition",
        stakeholders="Partner nations; release officer; security authority",
        concerns="What partners can see, and what stops everything else",
        props=frameworks("L3 Logical Interactions", "OV-2 Operational Resource Flow Description"),
        blurb="Records leave the national network by one route. The guard asks for an access decision, removes fields that may "
              "not be released, and passes the summary to the partner gateway. A release officer handles what the rules cannot.",
        height=880,
        nodes=[box("bc_coalition", 640, 20, 540, 115, row(["ba_lcc", "ba_partner"], 58, w=220, gap=40, x0=640, x1=1180)),
         box("ct_share", 370, 35, 200, 80), box("br_release", 20, 45, 190, 60)]
        + [box("bp_release", 20, 185, 190, 60), box("bo_release", 530, 185, 190, 60), box("as_share", 960, 185, 190, 60)]
        + [box("as_decide", 210, 320, 190, 60)]
        + [box("ac_picture", 20, 450, 190, 60), box("ac_guard", 400, 450, 190, 60),
           box("ac_gateway", 750, 450, 190, 60), box("ac_psys", 990, 450, 190, 60)]
        + [box("do_status", 20, 580, 170, 60), box("do_label", 345, 580, 150, 60), box("do_release", 530, 580, 190, 60),
           box("rq_partner", 750, 580, 200, 65), box("c_fmn", 980, 580, 200, 65)]
        + [box("ac_iam", 20, 700, 170, 60), box("ac_pdp", 230, 700, 170, 60), box("do_policy", 640, 700, 190, 60),
           box("bo_policy", 880, 700, 170, 60)]
        + [box("ac_audit", 420, 805, 170, 60), box("do_audit", 640, 805, 190, 60)],
    ),
    make_view(
        "assurance", "Security & standards", "Security requirements and the public standards behind them",
        viewpoint="Requirements realization viewpoint (motivation to application)", std="Layered",
        adm="Phases A, C and G, with Requirements Management", phases=["P/A", "C", "G/H", "RM"], segment="security",
        stakeholders="Security authority; assessors; suppliers",
        concerns="Which standards apply and what meets each requirement",
        props=frameworks("A8 Architecture Standards", "StdV-1 Standards Profile"),
        blurb="The threat, the public standards adopted as constraints, the requirements drawn from them and the components that "
              "meet them. Standards were checked in December 2026; the supplier rules are changing and need rechecking.",
        height=700,
        nodes=[box("drv_threat", 590, 20, 220, 60), box("stk_sec", 930, 20, 220, 60)]
        + [box("ct_supply", 30, 130, 210, 80), box("c_supplier", 300, 130, 230, 80),
           box("bo_evidence", 640, 135, 190, 70), box("c_ctrl", 930, 135, 220, 70)]
        + [box("p_offline", 170, 270, 220, 60), box("p_data", 590, 270, 200, 60)]
        + row(["rq_offline", "rq_sync", "rq_label", "rq_access", "rq_audit"], 390, w=200, h=65, gap=30)
        + row(["ac_field", "ts_sync", "ac_label", "ac_pdp", "ac_audit"], 505, w=200, gap=30)
        + [box("ac_picture", 270, 615, 200, 60), box("rq_age", 500, 615, 200, 60), box("o_fresh", 730, 615, 200, 60)],
    ),
    make_view(
        "deployment", "Deployment", "Where the slice runs, with and without a link",
        viewpoint="Technology and physical viewpoints", std="Layered",
        adm="Phase D: Technology Architecture", phases=["D"], segment="technology",
        stakeholders="Deployed support staff; platform leads; security authority",
        concerns="Where systems run and what still works without a link",
        props=frameworks("P2 Resource Structure", "SV-1 Systems Interface Description"),
        blurb="Three places and two networks that meet only at the guard. The edge node keeps a relief site working when the "
              "satellite link drops, and the sync service reconciles when it returns.",
        height=710,
        nodes=row(["ac_field", "ac_pdp", "ac_picture", "ac_guard", "ac_gateway"], 20, w=190, gap=45)
        + [box("ts_local", 80, 145, 160, 60), box("ts_sync", 270, 145, 170, 60), box("ts_nat", 630, 145, 150, 60),
           box("ts_msn", 975, 145, 190, 60)]
        + [box("loc_area", 20, 260, 400, 280, [
               box("dv_tablet", 32, 300, 150, 215, [box("art_field", 42, 380, 130, 60)]),
               box("n_edge", 197, 300, 211, 215, [box("ss_edgedb", 207, 345, 180, 60), box("ss_sync", 207, 435, 180, 60)])]),
           box("loc_home", 450, 260, 420, 280, [
               box("n_nat", 462, 300, 235, 215, [
                   box("ss_k8s", 472, 340, 210, 160, [box("art_picture", 487, 405, 170, 60)])]),
               box("n_guard", 712, 300, 145, 215)]),
           box("loc_msn", 900, 260, 280, 280, [
               box("n_msn", 915, 300, 250, 215, [
                   box("ss_k8sm", 930, 340, 210, 160, [box("art_gateway", 945, 405, 180, 60)])])])]
        + [box("cn_field", 40, 620, 320, 60), box("cn_sat", 390, 620, 300, 60), box("cn_msn", 730, 620, 430, 60)],
    ),
    make_view(
        "roadmap", "Roadmap", "Three increments, each useful on its own",
        viewpoint="Implementation and migration viewpoint", std="Implementation and Migration",
        adm="Phases E and F: Opportunities, Solutions and Migration Planning", phases=["E/F"], segment="governance",
        stakeholders="Defence board; delivery team",
        concerns="What arrives when, and which gap it closes",
        props=frameworks("Cr Capability Roadmap", "PV-2 Project Timelines"),
        blurb="The national picture is useful on its own, so it comes first. Sharing with partners follows once labels are in "
              "daily use. The readiness view needs the supply picture as one of its four inputs, so it comes last. Dates and costs are sample values.",
        height=450,
        nodes=row(["pl_base", "pl_1", "pl_2", "pl_3"], 20, w=240, h=70, gap=60)
        + row(["gap_off", "gap_share", "gap_ready"], 145, w=210, gap=90)
        + row(["dl1", "dl2", "dl3"], 250, w=240, gap=60, x0=300, x1=1200)
        + row(["ie_fund", "wp1", "wp2", "wp3"], 365, w=240, gap=60),
    ),
    make_view(
        "decisions", "Decisions", "Architecture decisions",
        viewpoint="Architecture governance viewpoint", std="Layered",
        adm="Phase G: Implementation Governance", phases=["G/H"], segment="governance",
        stakeholders="Design authority; security authority",
        concerns="Which decisions bind the design, and why",
        props=frameworks("None (project-specific view)", "None (fit-for-purpose view)"),
        blurb="Seven proposed decisions, the design authority that holds them, and what each one binds. Select a decision to read "
              "its context, the rejected option and the consequence.",
        height=460,
        nodes=row(["ba_da"], 20, w=230)
        + [box("bo_reg", 15, 130, 1170, 165,
               row([f"adr_00{i}" for i in range(1, 8)], 170, w=155, h=115, gap=10, x0=15, x1=1185))]
        + row(["rq_offline", "coa_label", "rq_auto", "coa_incr", "c_ctrl", "rq_over", "rq_agg"], 365, w=155, h=75, gap=10, x0=15, x1=1185),
    ),
]
