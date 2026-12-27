"""Diagram layouts. Coordinates are absolute; connections are added from the model.

Each view names its closest NAF v4.1 viewpoint and DoDAF 2.02 model, so a defence reader can find
the equivalent. The match is by purpose; the views do not claim conformance to either framework.
"""
from archikit import box, make_view, row
from archikit.maturity import scorecard_nodes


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
        nodes=row(["stk_ready", "stk_cmd", "stk_board", "stk_partner", "stk_sec"], 20, w=205, gap=30)
        + [box("drv_notice", 27, 130, 205, 60), box("drv_ops", 262, 130, 205, 60),
           box("drv_coal", 732, 130, 205, 60), box("drv_threat", 967, 130, 205, 60)]
        + row(["as_ready", "as_stale", "as_slow", "as_manual"], 245, w=205, gap=30, x0=27, x1=937)
        + row(["g_ready", "g_picture", "g_field", "g_share", "g_resil"], 360, w=205, gap=30)
        + row(["o_ready", "o_fresh", "o_18m", "o_release", "o_contain"], 475, w=205, gap=30)
        + row(["p_judge", "p_offline", "p_open", "p_data"], 600, w=205, gap=30, x0=27, x1=937),
    ),
    make_view(
        "capabilities", "Capability map", "Capability map with maturity heat map",
        viewpoint="Capability map viewpoint", std="Capability Map",
        adm="Phase B: Business Architecture", phases=["B"], segment="strategy",
        stakeholders="Defence board; capability sponsor",
        concerns="Which capabilities need investment",
        props=frameworks("C1 Capability Taxonomy", "CV-2 Capability Taxonomy"),
        blurb="What the force must be able to do. The deeper the colour, the bigger the gap between current and target "
              "maturity. The seven deepest are what the four increments deliver.",
        height=760,
        nodes=[box("cap_log", 20, 20, 560, 120, row(["cap_vis", "cap_demand", "cap_dist"], 60, w=165, gap=15, x0=20, x1=580)),
         box("cap_c2", 620, 20, 560, 120, row(["cap_coord", "cap_share"], 60, w=240, gap=30, x0=620, x1=1180)),
         box("res_people", 217, 170, 165, 60), box("res_stock", 397, 170, 165, 60),
         box("cap_cis", 20, 260, 300, 200, [box("cap_edge", 45, 300, 250, 60), box("cap_conn", 45, 385, 250, 60)]),
         box("cap_prot", 340, 260, 520, 200,
             row(["cap_assure", "cap_dcs"], 300, w=230, gap=20, x0=340, x1=860)
             + row(["cap_cyber", "cap_ot"], 385, w=230, gap=20, x0=340, x1=860)),
         box("cap_dev", 880, 260, 300, 200, [box("cap_req", 905, 300, 250, 60), box("cap_acq", 905, 385, 250, 60)]),
         box("cap_force", 20, 490, 1160, 120, row(["cap_assess", "cap_people", "cap_equip", "cap_train"], 530, w=240, gap=40, x0=20, x1=1180)),
         box("cap_corp", 20, 630, 1160, 120, row(["cap_h2r", "cap_p2p", "cap_r2r"], 670, w=240, gap=40, x0=300, x1=1180))],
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
        "cyber-risks", "Cyber risks", "Four threats, the harm they could do and what answers each",
        viewpoint="Risk and security overlay (Open Group W172)", std="Layered",
        adm="Phases A and C, with Requirements Management", phases=["P/A", "C", "RM"], segment="cyber",
        stakeholders="Security authority; cyber defence team; defence board",
        concerns="What could go wrong, how bad it would be and which control answers it",
        props=frameworks("None (project-specific view)", "None (fit-for-purpose view)"),
        blurb="Read each column downwards: threat event, risk, control and the system that provides it. Select a risk to see "
              "its likelihood, impact and residual risk. Technique numbers come from MITRE ATT&CK. False data keeps the "
              "highest residual risk, because a plausible wrong number is hard to spot.",
        height=580,
        nodes=[box("ba_attacker", 40, 20, 1120, 55)]
        + row(["te_supply", "te_partner", "te_data", "te_stolen"], 135, w=230, gap=60, x0=0, x1=1200)
        + row(["rk_supply", "rk_partner", "rk_data", "rk_stolen"], 250, w=230, gap=60, x0=0, x1=1200)
        + row(["rq_signed", "rq_access", "rq_integrity", "rq_revoke"], 365, w=230, h=65, gap=60, x0=0, x1=1200)
        + row(["ac_sign", "ac_pdp", "ac_audit", "ac_iam"], 485, w=230, gap=60, x0=0, x1=1200),
    ),
    make_view(
        "cyber-response", "Incident response", "Contain an attack without stopping relief",
        viewpoint="Layered viewpoint", std="Layered",
        adm="Phases B and C: Business and Information Systems Architecture", phases=["B", "C"], segment="cyber",
        stakeholders="Cyber defence team; mission duty officer; relief force commander",
        concerns="How to contain an attack while a site keeps working",
        props=frameworks("L4 Logical Activities", "OV-5b Operational Activity Model"),
        blurb="Before a site is isolated, the mission duty officer checks which relief tasks depend on it. Isolation stops the "
              "site's sync and refuses its identities, and the site carries on with its own local data. It is rebuilt "
              "from signed images, and its held reports are checked before they are merged.",
        height=880,
        nodes=[box("ba_soc", 200, 20, 980, 50), box("br_duty", 390, 110, 170, 55), box("be_alert", 20, 240, 130, 60),
               box("bp_respond", 185, 200, 995, 120,
                   row(["bp_detect", "bp_impact", "bp_isolate", "bp_rebuild", "bp_learn"], 240, w=170, gap=25, x0=185, x1=1180)),
               box("bo_map", 390, 380, 170, 60), box("bo_play", 950, 380, 110, 60), box("bo_incident", 1070, 380, 110, 60),
               box("as_detect", 195, 480, 170, 60), box("as_isolate", 585, 480, 330, 60), box("c_ir", 950, 480, 230, 80),
               box("ac_sense", 20, 610, 130, 60), box("ac_audit", 290, 610, 130, 60), box("ac_orch", 585, 610, 230, 60),
               box("ac_iam", 990, 610, 190, 60), box("adr_008", 290, 720, 200, 80), box("rq_isolate", 585, 720, 230, 65),
               box("g_resil", 950, 720, 230, 65), box("o_contain", 760, 810, 240, 60)],
    ),
    make_view(
        "ot-zones", "OT zones", "Water, power and cold storage, kept apart from the site network",
        viewpoint="Technology and physical viewpoints", std="Layered",
        adm="Phase D: Technology Architecture", phases=["D"], segment="ot",
        stakeholders="Field engineers; security authority; suppliers",
        concerns="What can reach the controllers that people's safety depends on",
        props=frameworks("P2 Resource Structure", "SV-1 Systems Interface Description"),
        blurb="Operational technology (OT) means the controllers that run machines. They sit in their own zone, joined to the "
              "site network by one conduit, following ISA/IEC 62443. Readings leave through a one-way gateway. The only way "
              "in is a maintenance access point that stays unplugged unless a job is under way.",
        height=840,
        nodes=[box("adr_009", 300, 20, 225, 80), box("rq_zone", 605, 25, 210, 70), box("ac_picture", 910, 25, 240, 60),
               box("z_ot", 20, 170, 520, 390,
                   row(["eq_water", "eq_power", "eq_cold"], 210, w=150, gap=17, x0=20, x1=540)
                   + [box("dv_plc", 35, 320, 485, 60), box("dv_panel", 35, 460, 170, 70), box("cn_ot", 270, 440, 250, 100)]),
               box("z_dmz", 590, 170, 240, 390, [box("n_diode", 605, 355, 210, 60), box("n_jump", 605, 460, 210, 60)]),
               box("z_site", 880, 170, 300, 390, [box("ac_util", 910, 355, 240, 60), box("n_edge", 910, 460, 240, 60)]),
               box("rq_vendor", 605, 620, 210, 65), box("rq_passive", 910, 620, 240, 65), box("ac_sense", 910, 740, 240, 60),
               box("c_ot", 270, 612, 250, 80)],
    ),
    make_view(
        "ot-safety", "OT safety", "Safe to run by hand when every network is off",
        viewpoint="Layered viewpoint with risk overlay", std="Layered",
        adm="Phases A and B, with Requirements Management", phases=["P/A", "B", "RM"], segment="ot",
        stakeholders="Field engineers; site safety officer; relief units",
        concerns="Whether water, power and medicines stay safe during an attack",
        props=frameworks("L4 Logical Activities", "OV-5b Operational Activity Model"),
        blurb="In OT, safety comes before availability, and both come before secrecy. Field engineers and the site safety officer "
              "can cut the controllers off and run every utility by hand. That limits the harm even if a remote "
              "connection is abused.",
        height=740,
        nodes=[box("ba_eng", 40, 20, 540, 55), box("br_safety", 610, 20, 190, 55),
               box("bp_util", 20, 130, 700, 120, row(["bp_operate", "bp_maint", "bp_manual"], 170, w=200, gap=30, x0=20, x1=720)),
               box("bs_util", 780, 170, 180, 60), box("ba_unit", 1010, 170, 170, 60),
               box("as_util", 40, 320, 200, 60), box("rq_vendor", 270, 320, 200, 65), box("rq_manual", 500, 320, 200, 65),
               box("p_safe", 750, 320, 190, 65), box("rq_zone", 980, 320, 200, 65),
               box("ac_util", 40, 440, 200, 60), box("rk_ot", 270, 440, 430, 60), box("g_safe", 750, 440, 190, 60),
               box("rk_bridge", 980, 440, 200, 60),
               box("te_ot", 270, 550, 430, 60), box("te_bridge", 980, 550, 200, 60), box("ba_attacker", 270, 660, 910, 55)],
    ),
    make_view(
        "corporate-blocks", "ERP & HR building blocks", "What the force needs, apart from who supplies it",
        viewpoint="Layered viewpoint", std="Layered",
        adm="Phases B, C and E: from capability to solution building blocks", phases=["B", "C", "E/F"], segment="corporate",
        stakeholders="Corporate services lead; defence board; buyers",
        concerns="What stays the same when a vendor changes",
        props=frameworks("P1 Resource Types", "None (fit-for-purpose view)"),
        blurb="Read from top to bottom: capability, generic application (architecture building block), product (solution "
              "building block), contract, then vendor and hosting. No product is named. The existing systems and the new "
              "products specialize the same two blocks, so replacing one leaves the capabilities untouched.",
        height=590,
        nodes=[box("cap_r2r", 40, 20, 230, 60), box("cap_p2p", 300, 20, 230, 60), box("cap_h2r", 670, 20, 490, 60),
               box("abb_erp", 40, 140, 490, 60), box("abb_hr", 670, 140, 490, 60),
               box("ac_fin", 40, 260, 210, 65), box("sb_erp", 300, 260, 230, 65),
               box("sb_hr", 670, 260, 230, 65), box("ac_hr", 950, 260, 210, 65),
               box("ct_erp", 335, 385, 195, 80), box("ct_hr", 670, 385, 195, 80),
               box("n_erp", 40, 510, 190, 65), box("ba_erpv", 300, 510, 230, 65),
               box("ba_hrv", 670, 510, 230, 65), box("n_hr", 970, 510, 190, 65)],
    ),
    make_view(
        "worker-record", "Worker record", "One change to a person, passed to every system that needs it",
        viewpoint="Layered viewpoint", std="Layered",
        adm="Phases B and C: Business and Information Systems Architecture", phases=["B", "C"], segment="corporate",
        stakeholders="Corporate services lead; HR officers; security authority",
        concerns="Who owns data about people, and what happens when someone joins, moves or leaves",
        props=frameworks("L4 Logical Activities", "OV-5b Operational Activity Model"),
        blurb="HR changes the worker record once. That change opens or closes access, refreshes the unit's readiness and charges "
              "the right budget. Other systems receive a copy and never change it. The vendor's system holds no readiness rating.",
        height=750,
        nodes=[box("br_hr", 230, 20, 200, 55), box("br_fin", 935, 20, 200, 55), box("be_move", 15, 170, 150, 65),
               box("bp_people", 195, 130, 985, 120,
                   row(["bp_worker", "bp_access", "bp_avail", "bp_payw"], 170, w=200, gap=35, x0=195, x1=1170))]
        + [box(k, 230 + i * 235, 310, 200, 60) for i, k in enumerate(["as_hr", "as_acct", "as_rate", "as_fin"])]
        + [box("ac_iam", 465, 420, 200, 60), box("ac_ready", 700, 420, 200, 60), box("sb_erp", 935, 420, 200, 60),
           box("rq_leaver", 15, 455, 170, 65), box("sb_hr", 230, 550, 905, 60),
           box("do_worker", 230, 665, 200, 65), box("adr_011", 465, 660, 200, 75), box("rq_worker", 700, 665, 200, 65)],
    ),
    make_view(
        "vendor-risks", "Vendor risks", "Four vendor risks, and what limits each one",
        viewpoint="Risk and security overlay (Open Group W172)", std="Layered",
        adm="Phases A, C and G, with Requirements Management", phases=["P/A", "C", "G/H", "RM"], segment="corporate",
        stakeholders="Corporate services lead; security authority; buyers",
        concerns="What happens if a vendor fails, is attacked or has to be replaced",
        props=frameworks("L8 Logical Constraints", "None (fit-for-purpose view)"),
        blurb="Read each column downwards: risk, requirement and what meets it. Contracts cover exit and data location. Our own "
              "extension layer keeps the products easy to upgrade, and local hosting keeps relief work going when a vendor is down.",
        height=560,
        nodes=row(["stk_corp", "as_corp", "g_corp", "o_leave"], 20, w=230, gap=60, x0=0, x1=1200)
        + row(["rk_lock", "rk_upg", "rk_vout", "rk_vdata"], 140, w=230, gap=60, x0=0, x1=1200)
        + row(["rq_exit", "rq_std", "rq_alone", "rq_home"], 250, w=230, h=65, gap=60, x0=0, x1=1200)
        + row(["ct_erp", "ac_ext", "ts_local", "ct_hr"], 370, w=230, h=65, gap=60, x0=0, x1=1200)
        + [box("c_clause", 50, 485, 1100, 60)],
    ),
    make_view(
        "vendor-boundary", "Vendor boundary", "What crosses to the vendors, and what stays home",
        viewpoint="Layered viewpoint", std="Layered",
        adm="Phases C and D: Information Systems and Technology Architecture", phases=["C", "D"], segment="corporate",
        stakeholders="Security authority; platform leads; corporate services lead",
        concerns="Which data leaves our boundary, and where it is kept",
        props=frameworks("P2 Resource Structure", "SV-1 Systems Interface Description"),
        blurb="The vendors run their products in their own hosting, so every crossing is a named data flow. Goods received and "
              "repair costs go out. Changes to people come back and drive access and readiness. Worker data stays in "
              "approved national regions.",
        height=710,
        nodes=[box("z_own", 20, 20, 380, 545,
                   [box("ac_maint", 50, 65, 240, 60), box("ac_nls", 50, 150, 240, 60), box("ac_ext", 50, 235, 240, 140),
                    box("ac_iam", 50, 400, 240, 60), box("ac_ready", 50, 485, 240, 60)]),
               box("z_vend", 700, 20, 480, 545,
                   [box("sb_erp", 730, 65, 200, 220), box("n_erp", 980, 65, 170, 220),
                    box("sb_hr", 730, 325, 200, 220), box("n_hr", 980, 325, 170, 220)]),
               box("c_resid", 560, 620, 330, 75), box("rq_home", 960, 620, 220, 75)],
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
        "roadmap", "Roadmap", "Four increments, each useful on its own",
        viewpoint="Implementation and migration viewpoint", std="Implementation and Migration",
        adm="Phases E and F: Opportunities, Solutions and Migration Planning", phases=["E/F"], segment="governance",
        stakeholders="Defence board; delivery team",
        concerns="What arrives when, and which gap it closes",
        props=frameworks("Cr Capability Roadmap", "PV-2 Project Timelines"),
        blurb="The national picture is useful on its own, so it comes first. Sharing with partners follows once labels are in "
              "daily use. The readiness view needs the supply picture as one of its four inputs, so it follows. ERP "
              "and HR come last, because relief work does not wait for them. "
              "Cyber defence and OT security start with the first increment, because no site is authorized without them. Dates and costs are sample values.",
        height=450,
        nodes=row(["pl_base", "pl_1", "pl_2", "pl_3", "pl_4"], 20, w=212, h=70, gap=25)
        + [box(k, 153 + i * 237, 145, 180, 60) for i, k in enumerate(["gap_off", "gap_share", "gap_ready", "gap_corp"])]
        + row(["ie_fund", "dl1", "dl2", "dl3", "dl4"], 240, w=212, h=80, gap=25)
        + row(["wp4", "wp1", "wp2", "wp3", "wp5"], 365, w=212, gap=25),
    ),
    make_view(
        "decisions", "Decisions", "Architecture decisions",
        viewpoint="Architecture governance viewpoint", std="Layered",
        adm="Phase G: Implementation Governance", phases=["G/H"], segment="governance",
        stakeholders="Design authority; security authority",
        concerns="Which decisions bind the design, and why",
        props=frameworks("None (project-specific view)", "None (fit-for-purpose view)"),
        blurb="Thirteen proposed decisions, the design authority that holds them, and what each one binds. Select a decision to read "
              "its context, the rejected option and the consequence.",
        height=590,
        nodes=row(["rq_offline", "coa_label", "rq_auto", "coa_incr", "c_ctrl", "rq_over", "rq_agg"], 20, w=155, h=70, gap=10, x0=15, x1=1185)
        + [box("bo_reg", 15, 135, 1170, 290,
               row([f"adr_00{i}" for i in range(1, 8)], 175, w=155, h=112, gap=10, x0=15, x1=1185)
               + [box(f"adr_{i + 8:03d}", 27 + i * 165, 300, 155, 112) for i in range(6)])]
        + row(["rq_isolate", "rq_zone", "rq_exit", "rq_worker", "rq_std", "rq_alone", "ba_da"], 490, w=155, h=75, gap=10, x0=15, x1=1185),
    ),
    make_view(
        "maturity-scorecard", "Maturity scorecard", "Architecture maturity scorecard: nine characteristics",
        viewpoint="Architecture capability assessment", std="Layered",
        adm="Preliminary phase and Phase G: Implementation Governance", phases=["P/A", "G/H"], segment="governance",
        stakeholders="Defence board; design authority",
        concerns="How mature the architecture practice is, on what evidence, and where it should stop",
        props=frameworks("None (project-specific view)", "None (fit-for-purpose view)"),
        blurb="Each characteristic is scored on its own, beside the element that supplies its evidence. The force starts at level 1, "
              "because its decisions are still proposals, and aims for level 3. IT security and architecture governance go to "
              "level 4, because every increment needs that evidence to be authorized. Nothing goes to level 5.",
        height=615, hide={"Realization", "Serving", "Aggregation"},
        nodes=scorecard_nodes({
            "am_process": "ba_da", "am_develop": "bo_reg", "am_business": "bo_outled", "am_senior": "stk_board",
            "am_units": "br_contact", "am_comms": "bo_notes", "am_security": "cap_assure", "am_govern": "bo_ato",
            "am_invest": "ct_supply"}, assessor="br_matur", process="bp_matur", outcome="o_matur"),
    ),
    make_view(
        "maturity-roadmap", "Maturity roadmap", "Architecture maturity roadmap 2027 to 2031",
        viewpoint="Implementation and migration viewpoint", std="Layered",
        adm="Phases E and F: Opportunities, Solutions and Migration Planning", phases=["E/F"], segment="governance",
        stakeholders="Defence board; design authority; delivery team",
        concerns="Which steps raise the practice, when each is funded and what proves it worked",
        props=frameworks("Cr Capability Roadmap", "PV-2 Project Timelines"),
        blurb="WP6 has two stages beside the four increments. An independent assessment at the end of 2028 decides whether stage 2 is "
              "funded. The checks test labels and controls, so their results can be reused for each authorization.",
        height=800, hide={"Flow", "Serving", "Aggregation"},
        nodes=[box("gap_prac", 15, 15, 1170, 45)]
        + row(["pl_base", "pl_1", "pl_2", "pl_3", "pl_4"], 95, w=212, h=70, gap=25)
        + [box("dl_st1", 250, 205, 270, 75), box("dl_st2", 900, 205, 285, 75),
           box("ie_acmm0", 15, 355, 210, 70),
           box("wp6", 250, 315, 940, 120, [box("st_1", 265, 350, 355, 70), box("st_2", 660, 350, 515, 70)]),
           box("ie_acmm2", 645, 485, 205, 80), box("ie_acmm3", 965, 485, 210, 80)]
        + [box(k, 15 + i * 142, 605, 132, 80)
           for i, k in enumerate(["bo_reg", "bo_notes", "bo_outled", "br_contact", "ac_archchk"])]
        + [box("rq_label", 335, 725, 230, 60), box("c_ctrl", 580, 725, 230, 60), box("o_matur", 825, 725, 270, 60)],
    ),
]
