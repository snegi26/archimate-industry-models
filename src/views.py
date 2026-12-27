"""Diagram layouts for the SkyArc Airways ArchiMate model.

Every view is a list of nodes with absolute coordinates (as the exchange format
expects). A node is (element key, x, y, w, h, [children]). Connections are not
listed: build_model.py adds every model relationship whose two ends are on the
view, except those already shown by nesting.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "framework"))

from archikit.maturity import scorecard_nodes  # noqa: E402

W = 1200  # canvas width shared by all views


def row(keys, y, w=170, h=60, gap=20, x0=0, x1=W):
    """Centre a row of equally sized nodes between x0 and x1."""
    total = len(keys) * w + (len(keys) - 1) * gap
    x = x0 + (x1 - x0 - total) // 2
    out = []
    for k in keys:
        out.append((k, x, y, w, h, []))
        x += w + gap
    return out


def box(key, x, y, w, h, children=None):
    return (key, x, y, w, h, children or [])


VIEWS = []


TABS = {"motivation": "Motivation", "capabilities": "Capability map", "value-stream": "Value stream",
        "booking": "Booking (layered)", "disruption": "Disruption process", "applications": "Applications",
        "data-governance": "Data governance", "data-platform": "Data platform", "ai-solutions": "AI solutions",
        "technology": "Technology & physical", "cloud-platform": "Cloud capabilities",
        "arch-governance": "Architecture governance", "solution-delivery": "Solution delivery",
        "compliance": "Compliance & cyber", "ecosystem": "Ecosystem & interline",
        "class1-na": "North America & AI RM", "loyalty-spinoff": "Loyalty spin-off (v6)",
        "acquisition": "Acquisition (v6)", "outcome-vs": "Outcome value stream", "touchpoints": "Touchpoints", "decisions": "Decision register", "roadmap": "Roadmap", "cyber-risk": "Cyber risk", "cyber-ot": "Cyber & OT security", "erp-hr": "ERP & HR", "programme-trace": "Programme trace", "change-governance": "Contracts & change",
        "organization": "Organisation", "locations": "Locations",
        "maturity-scorecard": "Maturity scorecard", "maturity-roadmap": "Maturity roadmap"}
ENABLING_DATA = ["cap_dgov", "cap_dplat", "cap_ai", "cap_xops", "cap_arch"]
ENABLING_CLOUD = ["cap_plat", "cap_iam", "cap_sec", "cap_obs", "cap_finops"]
COLS = [35 + i * 230 for i in range(5)]  # x of each enabling capability column (w=210)


def enabling_tier(y):
    return box("cap_enable", 20, y, 1160, 190,
               row(ENABLING_DATA, y + 38, w=210, h=60, gap=20, x0=20, x1=1180)
               + row(ENABLING_CLOUD, y + 112, w=210, h=60, gap=20, x0=20, x1=1180))


def view(key, name, viewpoint, adm, blurb, height, nodes):
    VIEWS.append({
        "key": key, "tab": TABS[key], "name": name, "viewpoint": viewpoint, "adm": adm,
        "blurb": blurb, "w": W, "h": height, "nodes": nodes,
    })


# 1. Motivation -----------------------------------------------------------
view(
    "motivation", "Why SkyArc is changing", "Motivation viewpoint",
    "Preliminary and Phase A: Architecture Vision",
    "Stakeholders raise drivers; assessments of today's estate turn those drivers into goals. "
    "Measurable outcomes realise the goals, and the requirements, principles and constraints "
    "below them are what every later view must honour.",
    640,
    row(["stk_pax", "stk_reg", "stk_board"], 20, w=190, h=55)
    + row(["drv_digital", "drv_rights", "drv_cost", "drv_retail", "drv_ai"], 125, w=200)
    + row(["as_disr", "as_anc", "as_tix"], 235, w=250)
    + row(["g_cx", "g_ops", "g_rev"], 345, w=230)
    + row(["p_cust", "o_self", "o_rebook", "p_api", "o_anc"], 455, w=200)
    + row(["c_gdpr", "rq_rt", "rq_notify", "rq_ndc", "c_pss"], 565, w=200),
)

# 2. Capability map -------------------------------------------------------
_cm = []
_cm.append(box("cap_comm", 20, 20, 400, 330, [
    box("cap_offer", 35, 60, 180, 80), box("cap_order", 225, 60, 180, 80),
    box("cap_rm", 35, 155, 180, 80), box("cap_dist", 225, 155, 180, 80),
    box("cap_ns", 35, 250, 180, 80), box("cap_cargo", 225, 250, 180, 80),
]))
_cm.append(box("cap_cx", 440, 20, 260, 330, [
    box("cap_cs", 455, 60, 230, 80), box("cap_loy", 455, 155, 230, 80),
    box("cap_data", 455, 250, 230, 80),
]))
_cm.append(box("cap_opsx", 720, 20, 460, 330, [
    box("cap_airport", 735, 55, 430, 110, [
        box("cap_checkin", 750, 90, 195, 60), box("cap_bag", 955, 90, 195, 60)]),
    box("cap_flops", 735, 175, 430, 110, [
        box("cap_occ", 750, 210, 195, 60), box("cap_disp", 955, 210, 195, 60)]),
    box("cap_crew", 735, 295, 205, 45), box("cap_mro", 960, 295, 205, 45),
]))
view(
    "capabilities", "Capability map with maturity heat map", "Capability map viewpoint",
    "Phase B: Business Architecture",
    "What the airline must be able to do, independent of who does it or which system supports it. "
    "Colour shows the gap between current and target maturity: the deeper the colour, the bigger the "
    "investment. The bottom tier holds the enabling cloud and data capabilities every business capability "
    "relies on. Offer, order, disruption management, data governance and the cloud platform are the hot spots.",
    670,
    _cm + [box("res_slots", 35, 370, 180, 55), box("res_data", 480, 370, 180, 55),
           box("res_crew", 735, 370, 180, 55), box("res_fleet", 985, 370, 180, 55),
           enabling_tier(460)],
)

# 3. Value stream ---------------------------------------------------------
_stage_x = [30 + i * 192 for i in range(6)]
_vs = [box("vs_fly", 15, 110, 1170, 110,
           [(f"vs{i + 1}", _stage_x[i], 140, 178, 64, []) for i in range(6)])]
_caps = [("cap_rm", "cap_offer"), ("cap_order", "cap_dist"), ("cap_cs", "cap_data"),
         ("cap_checkin", "cap_bag"), ("cap_flops", "cap_crew"), ("cap_loy", None)]
for i, (a, b) in enumerate(_caps):
    _vs.append(box(a, _stage_x[i] + 4, 280, 170, 60))
    if b:
        _vs.append(box(b, _stage_x[i] + 4, 380, 170, 60))
view(
    "value-stream", "Value stream: fly a passenger", "Value stream viewpoint",
    "Phase B: Business Architecture",
    "The six stages a passenger goes through, each served by the capabilities it depends on. "
    "This is how the capability map is read from the customer's side, and where the "
    "transformation money lands: shopping, booking and the day of travel.",
    470,
    row(["stk_pax", "val_trip"], 20, w=200, h=55) + _vs,
)

# 4. Layered view: booking --------------------------------------------------
view(
    "booking", "Layered view: booking a journey", "Layered viewpoint",
    "Phases B, C and D: Business, Information Systems and Technology",
    "One customer journey traced through every layer: the customer and the agency, the services "
    "they use, the process behind them, the information it creates, the application services and "
    "components that automate it, and the platforms they run on.",
    1000,
    row(["ba_pax", "br_cust", "br_seller", "ba_ta"], 20, w=180, h=55, gap=60)
    + row(["bi_app", "bs_book", "bs_ancil", "bi_ndc", "pr_fare"], 120, w=180, h=55, gap=30)
    + [box("be_search", 20, 245, 130, 60),
       box("bp_book", 180, 220, 1000, 110,
           row(["bp_shop", "bp_select", "bp_pay", "bp_order"], 255, w=200, h=60, gap=40, x0=180, x1=1180))]
    + row(["bo_offer", "bo_pax", "bo_order"], 360, w=170, h=55, gap=120)
    + row(["as_shop", "as_profile", "as_pay", "as_order"], 450, w=190, h=55, gap=50)
    + row(["ac_apigw", "ac_offer", "ac_cdp", "ac_pay", "ac_order", "ac_pss"], 560, w=170, h=60, gap=24)
    + row(["ts_api", "ts_cont", "ts_db", "ts_host"], 680, w=190, h=55, gap=60)
    + [box("n_cloud", 20, 790, 780, 180, [
        box("ss_apim", 40, 840, 170, 60), box("n_k8s", 230, 825, 360, 125, [
            box("art_offer", 245, 870, 160, 55), box("art_order", 415, 870, 160, 55)]),
        box("n_db", 610, 840, 170, 60)]),
       box("n_pss", 840, 830, 300, 90)],
)

# 5. Disruption process -------------------------------------------------------
view(
    "disruption", "Process view: managing a disruption", "Business process cooperation viewpoint",
    "Phases B and C: Business and Information Systems Architecture",
    "When a flight is delayed or cancelled, an event-driven process takes over. Each step is served by "
    "an application service, so re-booking and notification happen in minutes rather than the 40+ "
    "minutes of manual work recorded in the assessment.",
    700,
    row(["ba_occ", "br_duty", "ba_care", "bs_rebook", "br_cust"], 20, w=180, h=55, gap=40)
    + [box("be_delay", 20, 155, 130, 60),
       box("bp_disr", 175, 125, 860, 120,
           row(["bp_detect", "bp_elig", "bp_reacc", "bp_inform", "bp_care", "bp_settle"], 160, w=132, h=60, gap=10, x0=175, x1=1035)),
       box("be_done", 1055, 155, 130, 60)]
    + row(["bo_sched", "bo_order", "bo_pax"], 280, w=170, h=55, gap=150)
    + [box("ae_status", 20, 380, 150, 60), box("as_status", 200, 380, 180, 55),
       box("ap_reacc", 410, 380, 180, 60), box("as_reacc", 620, 380, 180, 55),
       box("as_notify", 830, 380, 190, 55)]
    + row(["ac_ops", "ac_disr", "ac_order", "ac_notify", "ac_cdp"], 490, w=180, h=60, gap=40)
    + row(["coa_auto", "o_rebook", "rq_notify"], 610, w=220, h=60, gap=60),
)

# 6. Application cooperation ------------------------------------------------
def _grp(key, x, y, w, h, comps, cw=170):
    return box(key, x, y, w, h, row(comps, y + 40, w=cw, h=60, gap=18, x0=x, x1=x + w))


view(
    "applications", "Application cooperation", "Application cooperation viewpoint",
    "Phase C: Information Systems Architecture (Application)",
    "The application landscape grouped by domain, with the information flows between systems. "
    "New retail and operations services sit beside the hosted PSS, which keeps inventory and "
    "departure control until its contract ends in 2028. Retail, customer and operations events also "
    "flow into the analytics platform, whose lineage feeds the data catalogue.",
    730,
    [_grp("grp_chan", 20, 20, 550, 120, ["ac_web", "ac_apigw", "ac_intcp"], cw=160),
     _grp("grp_cust", 590, 20, 590, 120, ["ac_cdp", "ac_consent", "ac_loy", "ac_notify"], cw=130),
     _grp("grp_retail", 20, 200, 780, 120, ["ac_offer", "ac_pay", "ac_order", "ac_rms"]),
     _grp("grp_pss", 830, 200, 350, 120, ["ac_pss", "ac_dcs"], cw=150),
     _grp("grp_ops", 20, 400, 1160, 120, ["ac_crew", "ac_mro", "ac_ops", "ac_disr", "ac_bag"], cw=190),
     _grp("grp_data", 20, 580, 880, 120, ["ac_mdm", "ac_lake", "ac_catalog", "ac_mlp"], cw=195),
     box("bo_event", 930, 580, 250, 55), box("rq_event", 930, 650, 250, 65)],
)

# 6b. Data governance ----------------------------------------------------------
view(
    "data-governance", "Data governance", "Data governance viewpoint (motivation, business, application)",
    "Phases B and C, with Requirements Management",
    "Who owns SkyArc's data and how it is kept lawful. Roles from the data governance office and the "
    "business run one governance process; it is backed by the catalogue, consent and analytics systems. "
    "Every data object carries a classification, an owner and a retention period (select one to see them), "
    "and the EU-residency constraint is traced to the cloud regions that satisfy it.",
    820,
    row(["g_trust", "p_dataasset", "rq_sor", "rq_class", "rq_privacy", "rq_erase", "c_gdpr"], 20, w=155, h=70, gap=12)
    + row(["ba_comm", "br_owner", "ba_dgo", "br_steward", "br_dpo"], 130, w=180, h=55, gap=50)
    + [box("bp_dg", 20, 230, 1160, 110,
           row(["bp_classify", "bp_dq", "bp_access", "bp_retain"], 265, w=200, h=60, gap=60, x0=20, x1=1180))]
    + row(["bo_policy", "bo_sor", "bo_edm", "do_order", "do_profile", "do_pnr", "do_leg"], 380, w=155, h=65, gap=12)
    + row(["as_catalog", "as_analytics", "as_consent"], 490, w=200, h=55, gap=150)
    + row(["ac_catalog", "ac_lake", "ac_order", "ac_consent", "ac_cdp"], 590, w=180, h=60, gap=50)
    + [box("n_cloud", 680, 720, 240, 70), box("n_cloud2", 940, 720, 240, 70)],
)

# 6c. Data platform -------------------------------------------------------------
view(
    "data-platform", "Data & analytics platform", "Information structure and application cooperation viewpoints",
    "Phase C: Information Systems Architecture (Data)",
    "A lakehouse on Azure and Databricks. Data Factory lands raw data in bronze and keeps an operational "
    "data store current; dbt models on Spark build a Data Vault 2.0 silver layer and dimensional gold marts; "
    "a semantic layer certifies metrics for Power BI and every AI consumer, with aggregate tables and "
    "caching keeping dashboards fast and cheap. Real-time operations analytics read the operational store. "
    "Master and reference data come from one hub, and lineage flows to the data catalogue.",
    740,
    row(["ac_order", "ac_cdp", "ac_ops", "ac_mdm"], 20, w=200, h=60, gap=60)
    + [box("ac_lake", 20, 120, 1160, 115,
           row(["ac_adf", "ac_dbt", "ac_semantic"], 160, w=230, h=60, gap=120, x0=20, x1=1180))]
    + row(["do_ods", "do_bronze", "do_silver", "do_gold", "do_agg", "do_metric", "do_ref"], 275, w=152, h=65, gap=15)
    + row(["ac_opsan", "ac_catalog", "ac_bi", "as_metrics", "as_ref"], 385, w=190, h=55, gap=45)
    + row(["ts_fn", "ts_stream", "ts_spark", "ts_cache", "ts_analytics"], 490, w=190, h=55, gap=45)
    + [box("n_cloud", 20, 590, 700, 120, row(["ss_kafka", "ss_lake", "ss_cache"], 630, w=200, h=60, gap=20, x0=20, x1=720)),
       box("rq_metric", 740, 590, 140, 85), box("rq_perf", 895, 590, 140, 85), box("cap_dplat", 1050, 590, 130, 85)],
)

# 6d. AI solutions --------------------------------------------------------------
view(
    "ai-solutions", "AI and generative AI solutions", "Layered viewpoint (motivation to technology)",
    "Phases C and D, traced to the Architecture Vision",
    "Two kinds of AI on one governed platform. Predictive models (demand forecasting, disruption "
    "prediction) are trained from lakehouse features and served to revenue management and operations. "
    "A generative AI agent answers customers, grounded by retrieval over the knowledge base, checked by "
    "guardrails and handed to a person when needed. MLOps and LLMOps run through the same CI/CD.",
    800,
    row(["g_ai", "o_fc", "o_agent", "p_rai", "rq_mlreg", "rq_agent"], 20, w=180, h=70, gap=16)
    + row(["bp_enq", "ba_care", "bp_detect", "cap_ai"], 130, w=200, h=60, gap=80)
    + row(["as_agentsvc", "as_feature", "as_predict"], 240, w=210, h=55, gap=150)
    + row(["ac_rag", "ac_agent", "ac_guard", "ac_mlp", "ac_fc", "ac_dp"], 340, w=175, h=60, gap=19)
    + row(["do_kb", "ac_agentgw", "do_ods", "ac_lake", "do_model", "ac_rms"], 450, w=175, h=60, gap=19)
    + row(["ts_vector", "ts_llm", "ts_cicd", "ts_mltrain"], 560, w=200, h=55, gap=60)
    + [box("n_cloud", 20, 650, 1160, 120,
           row(["ss_vector", "ss_llm", "ss_devops", "ss_lake"], 690, w=220, h=60, gap=50, x0=20, x1=1180))],
)

# 7. Technology and physical ------------------------------------------------
view(
    "technology", "Technology and physical view", "Technology and physical viewpoints",
    "Phase D: Technology Architecture",
    "Where the applications run and how the airline's physical world connects: cloud platforms, the "
    "PSS provider, the on-premises data centre, airport devices on the community network, the fleet "
    "and the fuel that flies it.",
    900,
    row(["ac_apigw", "ac_offer", "ac_order", "ac_disr", "ac_pss", "ac_dcs", "ac_crew"], 20, w=150, h=55, gap=17)
    + row(["ts_api", "ts_cont", "ts_stream", "ts_db", "ts_host", "ts_vm"], 120, w=170, h=55, gap=22)
    + [box("n_cloud", 20, 220, 640, 250, [
        box("n_k8s", 35, 260, 380, 195, [
            box("art_offer", 50, 300, 165, 55), box("art_order", 235, 300, 165, 55),
            box("art_disr", 50, 380, 165, 55)]),
        box("ss_apim", 435, 260, 210, 55), box("ss_kafka", 435, 330, 210, 55),
        box("n_db", 435, 400, 210, 55)]),
       box("n_pss", 690, 230, 230, 90), box("n_dc", 950, 230, 230, 90),
       box("n_cloud2", 690, 370, 230, 90),
       box("cn_inet", 20, 510, 640, 50), box("cn_air", 690, 510, 490, 50),
       box("fac_hub", 20, 610, 560, 150, [
           box("dv_kiosk", 60, 660, 200, 70), box("dv_gate", 320, 660, 200, 70)]),
       box("fac_hangar", 600, 610, 180, 70),
       box("eq_nb", 800, 610, 380, 150, [box("dv_efb", 890, 665, 200, 65)]),
       box("eq_wb", 600, 700, 180, 60),
       box("dn_fuel", 200, 810, 260, 60), box("mat_fuel", 660, 810, 260, 60), box("bp_fly", 950, 810, 230, 60)],
)

# 7b. Cloud platform capabilities --------------------------------------------
_cp = row(["n_k8s", "ss_kafka", "ss_apim", "n_db", "ss_iam"], 520, w=175, h=60, gap=17, x0=20, x1=990) \
    + row(["ss_obs", "ss_lake", "ss_llm", "ss_vector", "ss_devops"], 600, w=175, h=60, gap=17, x0=20, x1=990)
_svc = {  # services placed under the capability column they realise
    0: ["ts_cont", "ts_db", "ts_stream"], 1: ["ts_iam", "ts_api"], 2: ["ts_sec", "ts_cicd"],
    3: ["ts_obs", "ts_dr"], 4: ["ts_cost", "ts_fn"]}
view(
    "cloud-platform", "Cloud platform capabilities", "Capability realisation viewpoint (strategy and technology)",
    "Phase D: Technology Architecture",
    "The enabling tier of the capability map, traced to the Azure services and platforms that realise it. "
    "It shows where platform engineering, identity, security, observability, FinOps and DevOps actually "
    "come from, and how disaster recovery, access control and EU data residency are met.",
    800,
    [enabling_tier(20)]
    + [box(k, COLS[c] + (j % 2) * 0, 240 + j * 75, 210, 55) for c, ks in _svc.items() for j, k in enumerate(ks)]
    + [box("n_cloud", 20, 475, 970, 200, _cp), box("n_cloud2", 1010, 475, 170, 90),
       box("rq_rto", 1010, 590, 170, 85),
       box("as_nfr", 20, 710, 220, 70), box("rq_nfr", 260, 710, 200, 70),
       box("c_gdpr", 600, 710, 180, 70), box("rq_rbac", 800, 710, 180, 70)],
)

# 7c. Architecture governance ---------------------------------------------------
view(
    "arch-governance", "Architecture governance", "Architecture governance viewpoint (motivation and business)",
    "Preliminary phase and Phase G: Implementation Governance",
    "How architecture is run as a practice: the review board and architect roles, the process from "
    "evaluating emerging technology to publishing reference patterns and reviewing designs, the "
    "artefacts it produces, and the repository that holds this model.",
    660,
    row(["p_stdpat", "p_api", "p_dataasset", "p_rai"], 20, w=220, h=60, gap=40)
    + row(["br_ea", "ba_arb", "br_sa"], 130, w=200, h=55, gap=120)
    + [box("bp_govarch", 20, 230, 1160, 110,
           row(["bp_eval", "bp_std", "bp_review", "bp_comply", "bp_exc"], 265, w=200, h=60, gap=30, x0=20, x1=1180))]
    + [box("bo_scorecard", 20, 400, 170, 60), box("bo_tradar", 210, 400, 170, 60),
       box("bo_refarch", 400, 380, 570, 160, [
           box("bo_ra_data", 415, 410, 265, 55), box("bo_ra_rt", 690, 410, 265, 55),
           box("bo_ra_ai", 415, 475, 265, 55), box("bo_ra_cloud", 690, 475, 265, 55)]),
       box("bo_adr", 990, 400, 190, 60)]
    + row(["cap_arch", "ac_ea", "wp_prog", "bo_policy"], 575, w=220, h=60, gap=60),
)

# 7d. Solution delivery and advisory -------------------------------------------
view(
    "solution-delivery", "Solution delivery and advisory", "Stakeholder and business process viewpoints",
    "Phases E to H, applied to each programme",
    "How a solution architect works on a programme: advising executives, product owners, engineering "
    "leads and partner teams; taking each solution from inception through conceptual architecture, "
    "detailed design and implementation; and closing the loop with a post-implementation review that "
    "improves the standards and the solution templates. Mentoring raises the practice's maturity.",
    720,
    row(["stk_exec", "br_po", "br_englead", "br_deliv", "ba_partner"], 20, w=190, h=60, gap=45)
    + row(["br_sa", "bs_advice", "ac_ea", "br_ea"], 125, w=200, h=60, gap=90)
    + [box("bp_deliver", 20, 225, 1160, 110,
           row(["bp_incep", "bp_concept", "bp_detail", "bp_impl", "bp_pir"], 260, w=190, h=60, gap=30, x0=20, x1=1180))]
    + row(["bo_invest", "bo_sad", "dl_sad", "bo_lessons"], 370, w=200, h=60, gap=80)
    + [box("bo_tmpl", 20, 470, 760, 130, row(["bo_t_pred", "bo_t_genai", "bo_t_rt", "bo_t_dp"], 515, w=170, h=65, gap=16, x0=20, x1=780)),
       box("bp_review", 820, 480, 170, 60), box("bp_std", 1010, 480, 170, 60)]
    + row(["bp_mentor", "o_maturity", "cap_arch"], 640, w=230, h=60, gap=80),
)

# 7e. v4 views (layouts as authored in the v4 file) ---------------------------
def _grid(items):
    return [box(k, x, y, w, h) for k, x, y, w, h in items]


view(
    "compliance", "Regulatory compliance and cyber governance (2026)", "Compliance and governance viewpoint",
    "Preliminary, Phases A, C, D and G",
    "Traces 2026 European aviation regulation and industry standards (EASA Part-IS and NIS2, the EU AI Act, "
    "PCI-DSS v4.0.1, ReFuelEU Aviation, IATA order-only settlement and ONE ID) to the capabilities, processes, "
    "applications, data and the work package that meet them. Constraints aggregate the requirements that "
    "make them concrete.",
    620,
    _grid([("stk_reg", 20, 20, 180, 60), ("c_partis", 220, 20, 220, 60), ("c_aiact", 460, 20, 220, 60),
           ("drv_esg", 700, 20, 220, 60), ("c_refuel", 940, 20, 220, 60),
           ("rq_isms", 20, 120, 210, 60), ("rq_aidisc", 250, 120, 210, 60), ("rq_pci", 480, 120, 210, 60),
           ("cap_settle", 710, 120, 210, 60), ("cap_esg", 940, 120, 220, 60),
           ("bp_secinc", 20, 220, 210, 60), ("bo_aireg", 250, 220, 210, 60), ("bp_comply", 480, 220, 210, 60),
           ("bp_settle", 710, 220, 210, 60), ("bp_ci", 940, 220, 220, 60),
           ("ac_siem", 20, 330, 180, 60), ("ac_agentgw", 215, 330, 180, 60), ("ac_pay", 410, 330, 175, 60),
           ("ac_settle", 600, 330, 180, 60), ("ac_oneid", 795, 330, 180, 60), ("ac_lake", 990, 330, 170, 60),
           ("ts_sec", 20, 440, 210, 60), ("do_acct", 600, 440, 210, 60), ("do_emiss", 950, 440, 210, 60),
           ("wp6", 200, 540, 280, 60), ("dl6", 520, 540, 280, 60), ("pl_tgt", 840, 540, 280, 60)]),
)

view(
    "ecosystem", "Ecosystem retailing, interline, cargo and FinOps (2029)", "Target ecosystem viewpoint",
    "Phases B, C, D, E and F",
    "The 2029 target: product catalogue and stock keeper decoupled from the PSS, offer and order interlining "
    "with partner airlines under SRSIA through a legacy translator, IATA ONE Record for cargo, and FinOps "
    "FOCUS 1.5 unit-cost governance covering cloud and AI tokens.",
    640,
    _grid([("cap_interline", 20, 20, 210, 60), ("cap_offer", 250, 20, 200, 60), ("cap_cargo", 470, 20, 200, 60),
           ("rq_onerec", 690, 20, 220, 60), ("rq_focus", 930, 20, 230, 60),
           ("ba_partner_air", 20, 120, 210, 60), ("br_supplier", 250, 120, 200, 60), ("ct_srsia", 470, 120, 220, 60),
           ("p_finops", 710, 120, 210, 60), ("cap_finops", 940, 120, 220, 60),
           ("ai_ooil", 20, 230, 175, 60), ("ac_iltrans", 210, 230, 175, 60), ("ac_prodcat", 400, 230, 175, 60),
           ("ac_stock", 590, 230, 175, 60), ("ac_onerec", 780, 230, 180, 60), ("ac_finops", 975, 230, 185, 60),
           ("ac_apigw", 20, 340, 175, 60), ("ac_settle", 210, 340, 175, 60), ("ac_offer", 400, 340, 175, 60),
           ("ac_order", 590, 340, 175, 60), ("ac_lake", 860, 340, 220, 60),
           ("do_proddef", 360, 445, 190, 60), ("do_cargo", 570, 445, 190, 60), ("do_focus", 780, 445, 190, 60),
           ("ts_cost", 990, 445, 170, 50), ("ts_llm", 990, 510, 170, 50),
           ("wp7", 20, 555, 280, 60), ("dl7", 330, 555, 280, 60), ("pl_tgt", 640, 555, 160, 60),
           ("pl_eco", 820, 555, 150, 60)]),
)

view(
    "class1-na", "North American compliance and AI network planning (v5)", "Compliance and capability realisation viewpoint",
    "Phases A, B, C, D and G",
    "SkyArc as a Class 1 North American carrier. Left: the Canadian and US regulatory stack (Bill C-8 CCSPA, "
    "APPR and Bill C-31, US DOT, PIPEDA and Quebec Law 25) met by evidence, cyber records and a Canadian Azure "
    "region. Right: AI-enabled network planning and revenue management, from schedule and tail optimisation "
    "to class-less continuous pricing, delivered by work package 8.",
    620,
    _grid([("c_ccspa", 20, 20, 210, 60), ("c_appr", 245, 20, 210, 60), ("c_pipeda", 470, 20, 210, 60),
           ("cap_schedopt", 710, 20, 210, 60), ("cap_contprice", 940, 20, 220, 60),
           ("rq_canrec", 20, 120, 210, 60), ("rq_evid", 245, 120, 210, 60), ("bp_elig", 470, 120, 210, 60),
           ("as_predict", 710, 120, 210, 60), ("o_anc", 940, 120, 220, 60),
           ("ac_siem", 20, 230, 180, 60), ("ac_ops", 215, 230, 180, 60), ("ac_mro", 410, 230, 175, 60),
           ("ac_tail", 600, 230, 180, 60), ("ac_schedopt", 795, 230, 180, 60), ("ac_contprice", 990, 230, 170, 60),
           ("n_cloud_ca", 20, 340, 260, 60), ("ac_compint", 410, 340, 180, 60), ("ac_rms", 605, 340, 180, 60),
           ("ac_offer", 990, 340, 170, 60),
           ("do_schedplan", 605, 440, 220, 60), ("do_bidprice", 860, 440, 220, 60),
           ("wp8", 200, 540, 280, 60), ("dl8", 520, 540, 280, 60), ("pl_eco", 840, 540, 280, 60)]),
)

# 7f. v6 scenarios ---------------------------------------------------------------
view(
    "loyalty-spinoff", "Loyalty spin-off: ArcPoints as a separate company (v6)", "Scenario impact viewpoint",
    "Phases A to F, with Requirements Management",
    "The frequent-flyer programme moves into ArcPoints, a separate (fictional) company. SkyArc becomes a customer "
    "of its points service under a partnership agreement, runs the loyalty platform for ArcPoints under a time-boxed "
    "TSA, and shares member data only through a contracted API and a clean room. Work package 9 ends with the "
    "platform on ArcPoints' own tenant.",
    786,
    row(["stk_loyco", "drv_loyval", "as_loyent", "g_loyrev", "o_tsaexit", "coa_spin"], 20, w=175, h=74, gap=17)
    + row(["c_cdsa", "c_tsa", "rq_loysep", "rq_loyapi", "rq_tsaexit", "cap_partner"], 132, w=175, h=74, gap=17)
    + row(["ba_airline", "br_tsaprov", "ba_loyco", "br_loyprov", "bs_points"], 244, w=190, h=74, gap=30)
    + row(["ct_tsa", "bo_tsasched", "ct_cpa", "ct_dsa", "bp_carve", "bo_liab"], 356, w=175, h=74, gap=17)
    + row(["ac_cdp", "ac_cleanroom", "ac_loy", "as_points", "ai_loyapi", "ac_order", "ac_settle"], 468, w=152, h=74, gap=14)
    + row(["do_member", "do_accrual", "n_cloud", "ts_xtenant", "n_loyten"], 580, w=190, h=74, gap=30)
    + row(["ie_spin", "wp9", "dl9", "pl_d1", "gap_loy"], 692, w=190, h=74, gap=30),
)

view(
    "acquisition", "Acquiring and integrating Tamarack Air (v6)", "Scenario impact viewpoint",
    "Phases A to G",
    "SkyArc buys Tamarack Air, a fictional regional and leisure carrier. Before close only a clean team sees its data. "
    "On Day 1 the airlines interline and share events through the control plane while Tamarack keeps its own PSS; its "
    "bookings then migrate to SkyArc orders cohort by cohort, and work package 10 retires the second PSS.",
    880,
    row(["stk_comp", "stk_acqstaff", "drv_scale", "as_acqest", "g_synergy", "o_syn", "o_onepss"], 20, w=152, h=74, gap=14)
    + row(["c_merger", "rq_cleanroom", "rq_dayone", "coa_acq", "cap_mna", "res_acqfleet"], 132, w=175, h=74, gap=17)
    + row(["ba_airline", "bc_group", "ba_acq", "ba_imo", "bp_cleanteam", "bp_pmi", "bo_synergy"], 244, w=152, h=74, gap=14)
    + row(["ac_cleanroom", "ac_acqpss", "ac_acqops", "ac_intcp", "ac_migr", "ac_order", "ac_ops"], 356, w=152, h=74, gap=14)
    + row(["do_acqpnr", "do_xref", "ac_mdm", "ai_ooil", "bo_sor"], 468, w=190, h=74, gap=30)
    + row(["n_acqdc", "cn_acq", "n_cloud", "ac_siem"], 580, w=200, h=74, gap=50)
    + row(["ie_close", "wp10", "dl10", "pl_d1", "gap_acq", "pl_eco"], 692, w=175, h=74, gap=17)
    + [box("wp_mna", 214, 800, 175, 60)],
)

# 7h. Outcome value stream -------------------------------------------------------
from model import OUTCOME_STAGES as _OS
_ox = [30 + i * 192 for i in range(6)]
_ov = [box("vs_out", 15, 110, 1170, 110, [(s[0], _ox[i], 140, 178, 64, []) for i, s in enumerate(_OS)])]
for _i, _st in enumerate(_OS):
    _ov.append(box(_st[3], _ox[_i], 20, 178, 64))
    _cw = 170 if len(_st[7]) == 1 else 84
    for _j, _c in enumerate(_st[7]):
        _ov.append(box(_c, _ox[_i] + 4 + _j * 86, 270, _cw, 90))
    for _j, _o in enumerate(_st[8]):
        _ov.append(box(_o, _ox[_i] + 4, 410 + _j * 80, 170, 64))
view(
    "outcome-vs", "Value stream: realise the 2029 outcomes", "Value stream viewpoint",
    "Phase A: Architecture Vision and Phase B: Business Architecture",
    "Six stages, from sensing demand to governing change, each realising the measurable outcomes the board signed up to. "
    "The value each stage creates is on top, the capabilities that serve it in the middle and the outcomes it realises "
    "at the bottom, so every investment can be traced to a stage and a number.",
    660,
    _ov,
)

# 7i. Customer touchpoints and service realisation (v7) ----------------------------
view(
    "touchpoints", "Customer touchpoints and service realisation", "Service realisation viewpoint",
    "Phase B: Business Architecture and Phase C: Information Systems Architecture",
    "How customers and partners reach SkyArc: the business services they use, the interfaces they use them through, "
    "the processes and objects behind them, and the application services and components that realise them.",
    640,
    row(["br_cust", "br_seller", "ba_gh", "ba_care", "br_agent"], 20, w=200, h=60, gap=30)
    + row(["bs_checkin", "bs_loyalty", "bs_rebook", "bi_kiosk", "bi_contact"], 125, w=200, h=60, gap=30)
    + row(["bp_ci", "bo_bpass", "rep_bpass", "pr_fare", "ct_coc"], 230, w=200, h=60, gap=30)
    + row(["as_checkin", "as_pricing", "as_inv", "ai_ndc", "ai_mobile"], 345, w=200, h=60, gap=30)
    + row(["ac_dcs", "ac_rms", "ac_pss", "ac_offer", "ac_apigw", "ac_web"], 450, w=175, h=60, gap=17)
    + row(["do_offer", "bo_offer"], 555, w=200, h=60, gap=60),
)

# 7g. Decision register ---------------------------------------------------------
_adr_keys = [f"adr_{i:03d}" for i in range(1, 25)]
view(
    "decisions", "Architecture decision register (ADR-001 to ADR-024)", "Architecture governance viewpoint",
    "Phase G: Implementation Governance, and Phase H",
    "The twenty-four binding decisions the architecture board governs (ADR-016 to ADR-020 are new in v6, ADR-021 in v8, ADR-022 to ADR-024 in v9, and ADR-018 supersedes ADR-002), kept in the EA repository. Select an ADR to "
    "see the elements it decides about and the work packages that fund it; the register below the diagrams lists "
    "them all. Deviations go through the time-boxed exception process.",
    692,
    row(["ba_arb", "br_ea", "bp_exc", "ac_ea", "bo_adr"], 20, w=200, h=60, gap=30)
    + [box("bo_adrreg", 20, 120, 1160, 552,
           sum((row(_adr_keys[i:i + 5], 160 + (i // 5) * 102, w=212, h=95, gap=13, x0=20, x1=1180) for i in range(0, 24, 5)), []))],
)

# 8. Roadmap ------------------------------------------------------------------
view(
    "roadmap", "Migration roadmap 2026 to 2030", "Implementation and migration viewpoint",
    "Phases E, F and G: Opportunities and Solutions, Migration Planning, Implementation Governance",
    "Five plateaus show what the estate looks like at each stage, the gaps between baseline and "
    "target, and the work packages and deliverables that close them. The programme trace view links "
    "the same work packages back to the courses of action, outcomes and goals.",
    720,
    [box("pl_base", 20, 20, 220, 300, row(["ac_pss"], 67, w=196, h=60, x0=20, x1=240)
         + row(["do_pnr", "do_ticket"], 147, w=95, h=60, gap=6, x0=20, x1=240)
         + row(["ac_legacyerp"], 227, w=196, h=60, x0=20, x1=240)),
     box("pl_tr", 255, 20, 220, 300, row(["ac_apigw", "ac_offer"], 67, w=95, h=60, gap=6, x0=255, x1=475)
         + row(["ac_order", "ac_pss"], 147, w=95, h=60, gap=6, x0=255, x1=475)),
     box("pl_tgt", 490, 20, 220, 300, row(["ac_apigw", "ac_offer"], 67, w=95, h=60, gap=6, x0=490, x1=710)
         + row(["ac_order", "ac_disr"], 147, w=95, h=60, gap=6, x0=490, x1=710)),
     box("pl_eco", 725, 20, 220, 300, row(["ac_prodcat", "ac_stock"], 67, w=95, h=55, gap=6, x0=725, x1=945)
         + row(["ac_onerec", "ac_finops"], 128, w=95, h=55, gap=6, x0=725, x1=945)
         + row(["ac_schedopt", "ac_tail"], 189, w=95, h=55, gap=6, x0=725, x1=945)
         + row(["ac_contprice", "ac_sf"], 250, w=95, h=55, gap=6, x0=725, x1=945)),
     box("pl_core", 960, 20, 220, 300, row(["ac_s4"], 67, w=196, h=60, x0=960, x1=1180)
         + row(["ac_sf", "ac_btp"], 147, w=95, h=60, gap=6, x0=960, x1=1180))]
    + [box("gap_ret", 130, 345, 200, 55), box("gap_dis", 500, 345, 200, 55), box("gap_erp", 870, 345, 200, 55)]
    + row(["dl1", "dl2", "dl3", "dl4", "dl5", "dl6", "dl7", "dl8", "dl12"], 425, w=104, h=115, gap=7, x0=180, x1=1180)
    + [box("ie_fund", 20, 600, 130, 60),
       box("wp_prog", 180, 555, 1000, 140,
           row(["wp1", "wp2", "wp3", "wp4", "wp5", "wp6", "wp7", "wp8", "wp12"], 605, w=104, h=75, gap=7, x0=180, x1=1180))]
)

# 7h. Cyber security (v8) --------------------------------------------------------
view(
    "cyber-risk", "Cyber risk: threats, risks and controls", "Risk and security overlay",
    "Phase A: Architecture Vision and Requirements Management",
    "Uses the ArchiMate risk and security overlay. Threat agents cause threat events, which together with "
    "vulnerabilities create risks. Risks drive control objectives, and control measures realise them. The "
    "cyber and OT architecture view shows what implements each measure. Each risk carries its likelihood, "
    "impact and inherent and residual rating, and each measure its NIST CSF 2.0 function.",
    850,
    row(["ta_crime", "ta_state", "ta_insider", "stk_ciso", "drv_cyber", "p_assume"], 20, w=175, h=70, gap=17)
    + row(["te_phish", "te_ransom", "te_ddos", "te_ato"], 125, w=275, h=55, gap=20)
    + row(["te_ot", "te_load", "te_gnss", "te_prompt"], 190, w=275, h=55, gap=20)
    + row(["vu_3p", "vu_pwd", "vu_flat", "vu_legacy", "c_airsec"], 300, w=200, h=70, gap=30)
    + row(["rk_outage", "rk_fraud", "rk_breach", "rk_ai", "rk_ot", "rk_nav"], 410, w=180, h=70, gap=12)
    + row(["co_contain", "co_recover", "co_ident", "co_otsafe", "g_ops"], 525, w=200, h=60, gap=30)
    + row(["cm_segment", "cm_edr", "cm_vuln", "cm_3prm", "cm_backup", "cm_mfa"], 640, w=180, h=70, gap=12)
    + row(["cm_pam", "cm_ddos", "cm_aiguard", "cm_otmon", "cm_air", "cm_gnss"], 745, w=180, h=70, gap=12),
)

view(
    "cyber-ot", "Cyber and OT security architecture", "Security and OT architecture",
    "Phases B to D, with Phase E for the resilience programme",
    "The NIST CSF 2.0 functions as capabilities, the cyber security function and its processes, the security "
    "platforms that implement the controls, and the OT and aircraft estate: hub baggage and hangar systems in "
    "IEC 62443 zones behind an IT/OT DMZ, aircraft networks, flight bags and signed software loads.",
    910,
    [box("cap_cyber", 20, 20, 1160, 110,
         row(["cap_csf_gv", "cap_csf_id", "cap_csf_pr", "cap_csf_de", "cap_csf_rs", "cap_csf_rc", "cap_otsec"], 58, w=150, h=58, gap=12, x0=20, x1=1180))]
    + row(["ba_ciso", "br_soc", "br_csirt", "br_otsec", "bo_riskreg", "bo_playbook"], 150, w=175, h=60, gap=17)
    + [box("bf_cyber", 20, 230, 1160, 110,
           row(["bp_threatintel", "bp_vuln", "bp_tprm", "bp_otsec", "bp_secinc", "bp_cyberrec"], 268, w=175, h=60, gap=13, x0=20, x1=1180))]
    + row(["as_detect", "ac_siem", "ac_edr", "ac_cnapp", "ac_pam", "ac_vuln", "ac_otmon", "ac_backup", "ac_waf"], 365, w=120, h=70, gap=10)
    + [box("loc_hub", 20, 465, 620, 300,
           [box("fac_hub", 35, 505, 180, 120, [box("eq_bhs", 47, 545, 156, 65)]),
            box("fac_hangar", 230, 505, 180, 120, [box("eq_test", 242, 545, 156, 65)]),
            box("n_otdmz", 430, 525, 190, 65),
            box("cn_ot", 35, 660, 375, 60)]),

       box("eq_nb", 660, 465, 250, 150, [box("eq_acnet", 680, 510, 210, 70)]),
       box("eq_wb", 930, 465, 250, 70),
       box("dev_efb", 930, 550, 250, 65),
       box("cn_datalink", 660, 640, 250, 60), box("ar_lsap", 930, 640, 120, 60), box("ac_mro", 1060, 640, 120, 60),
       box("n_cloud", 660, 715, 250, 50), box("n_dc", 930, 715, 250, 50)]
    + row(["wp11", "dl11", "ctr_wp11", "adr_021", "cr_004", "gap_cyber"], 810, w=175, h=70, gap=17),
)

# 7i. ERP and HR (v9) -------------------------------------------------------------
view(
    "erp-hr", "ERP and HR: needs, building blocks and vendors", "Building blocks and vendor viewpoint",
    "Phases B to E: Business, Information Systems and Technology Architecture, Opportunities and Solutions",
    "Separates what the business needs from who supplies it. Capabilities and processes name no vendor; the "
    "generic ERP and core HR are architecture building blocks; SAP S/4HANA and SuccessFactors are the solution "
    "building blocks that specialise them, under one SAP contract and hosted by SAP outside the Azure boundary. "
    "Named flows show what each system masters. Changing vendor replaces only the bottom rows.",
    900,
    [box("cap_corp", 20, 20, 1160, 105, row(["cap_r2r", "cap_p2p", "cap_h2r"], 55, w=250, h=55, gap=40, x0=20, x1=1180))]
    + row(["ba_fin", "bp_r2r", "bp_p2p", "ba_people", "bp_h2r", "be_jml"], 145, w=175, h=60, gap=17)
    + row(["as_gl", "as_proc", "as_worker", "rq_sorworker", "rq_cleancore"], 230, w=200, h=60, gap=30)
    + row(["ac_erp", "ac_hcm", "do_journal", "do_po", "do_worker"], 315, w=200, h=60, gap=30)
    + row(["ac_s4", "ac_sf", "ac_btp", "ba_sap", "ct_sap"], 400, w=200, h=80, gap=30)
    + [box("loc_ca", 20, 500, 560, 120, row(["n_sap_pce", "n_sap_sf"], 540, w=240, h=60, gap=40, x0=20, x1=580)),
       box("n_dc", 880, 500, 300, 120, [box("ac_legacyerp", 930, 540, 200, 60)])]
    + row(["ss_iam", "ac_crew", "ac_settle", "ac_mro", "ac_lake", "ac_intcp"], 645, w=175, h=60, gap=17)
    + row(["adr_022", "adr_023", "adr_024", "cr_005"], 735, w=270, h=60, gap=20)
    + row(["wp12", "dl12", "ctr_wp12", "gap_erp"], 815, w=270, h=60, gap=20),
)

# 8b. Programme trace (v7) ------------------------------------------------------
view(
    "programme-trace", "Programme trace: work packages to strategy", "Strategy and motivation trace",
    "Phases E and F: Opportunities and Solutions, Migration Planning",
    "Every funded work package traced to the course of action it realises and on to the outcomes and goals on the "
    "motivation view, so the investment committee can see why each package exists.",
    560,
    row(["g_rev", "g_cx", "g_ops", "g_ai", "g_trust", "g_synergy", "g_loyrev"], 20, w=152, h=60, gap=14)
    + row(["o_anc", "o_self", "o_rebook", "o_fc", "o_agent", "o_maturity", "o_syn", "o_onepss", "o_tsaexit"], 120, w=118, h=70, gap=10)
    + row(["coa_retail", "coa_auto", "coa_ai", "coa_acq", "coa_spin"], 230, w=200, h=60, gap=30)
    + [box("wp_prog", 20, 330, 860, 140,
           row(["wp1", "wp2", "wp3", "wp4", "wp5", "wp6", "wp7", "wp8", "wp13"], 375, w=85, h=75, gap=8, x0=20, x1=880)),
       box("wp_mna", 900, 330, 280, 140,
           row(["wp9", "wp10"], 375, w=125, h=75, gap=10, x0=900, x1=1180))]
    + row(["ie_fund", "ie_spin", "ie_close", "as_trans", "rq_transition"], 490, w=200, h=55, gap=30),
)

# 8c. Architecture contracts and change (v7) ---------------------------------------
_cr_adrs = ["adr_011", "adr_013", "adr_014", "adr_015", "adr_016", "adr_017", "adr_018", "adr_019", "adr_020"]
view(
    "change-governance", "Architecture contracts and change requests", "Architecture governance viewpoint",
    "Phase G: Implementation Governance and Phase H: Architecture Change Management",
    "Each work package delivers under an architecture contract between the board and the delivery team; design "
    "reviews read the contract. Change requests are logged, assessed in Phase H and recorded against the ADRs "
    "and work packages they changed.",
    520,
    row(["ba_arb", "br_ea", "bp_review", "bp_change", "bp_govarch"], 20, w=200, h=60, gap=30)
    + [box("bo_crlog", 20, 110, 560, 120, row(["cr_001", "cr_002", "cr_003", "cr_006"], 150, w=130, h=70, gap=8, x0=20, x1=580))]
    + row(_cr_adrs[:5], 110, w=110, h=55, gap=8, x0=600, x1=1180)
    + row(_cr_adrs[5:], 175, w=110, h=55, gap=8, x0=600, x1=1180)
    + row([f"ctr_wp{i}" for i in range(1, 11)], 290, w=108, h=90, gap=7)
    + row([f"wp{i}" for i in range(1, 11)], 430, w=108, h=60, gap=7),
)

# 8d. Organisation: functions and collaborations (v7) -------------------------------
view(
    "organization", "Organisation: business functions and collaborations", "Organization viewpoint",
    "Phase B: Business Architecture",
    "Who does the work: the divisions assigned to each business function, the processes each function groups, the "
    "capabilities they realise, and the collaborations SkyArc takes part in (alliance and interline partners, and "
    "the group after the acquisition).",
    600,
    row(["ba_comm", "ba_occ", "ba_care", "ba_fin", "ba_dgo"], 20, w=200, h=60, gap=30)
    + [box("bf_sales", 25, 115, 210, 130, [box("bp_book", 45, 160, 170, 60)]),
       box("bf_occ", 255, 115, 210, 130, [box("bp_disr", 275, 160, 170, 60)]),
       box("bf_care", 485, 115, 210, 130, [box("bp_enq", 495, 160, 92, 60), box("bp_care", 593, 160, 92, 60)]),
       box("bf_revacct", 715, 115, 210, 130, [box("bp_pay", 725, 160, 92, 60), box("bp_settle", 823, 160, 92, 60)]),
       box("bf_data", 945, 115, 210, 130, [box("bp_dg", 965, 160, 170, 60)])]
    + row(["cap_dist", "cap_occ", "cap_cs", "cap_settle", "cap_dgov"], 270, w=200, h=60, gap=30)
    + row(["ba_partner_air", "ba_airline", "ba_acq"], 370, w=200, h=60, gap=90, x0=290)
    + row(["bc_alliance", "ct_srsia", "bc_group"], 480, w=200, h=60, gap=90, x0=290)
    + [box("acol_interline", 20, 450, 250, 130, [box("ac_iltrans", 30, 495, 110, 60), box("ac_apigw", 150, 495, 110, 60)])],
)

# 8e. Locations and jurisdictions (v7) -------------------------------------------------
view(
    "locations", "Locations and jurisdictions", "Physical and jurisdiction viewpoint",
    "Phase D: Technology Architecture, with Requirements Management",
    "Where SkyArc runs and which rules apply there: EU cloud regions under EU law, the Canadian region, hub and "
    "head office under Canadian law, and US flying under US rules.",
    560,
    [box("loc_eu", 20, 20, 360, 200, row(["n_cloud", "n_cloud2"], 70, w=150, h=60, gap=20, x0=20, x1=380)),
     box("loc_ca", 400, 20, 520, 330, row(["n_cloud_ca", "n_loyten", "ba_airline"], 60, w=150, h=70, gap=15, x0=400, x1=920)
         + [box("loc_hub", 420, 150, 480, 180, row(["fac_hub", "fac_hangar"], 200, w=180, h=60, gap=30, x0=420, x1=900))]),
     box("loc_us", 940, 20, 240, 200)]
    + row(["c_gdpr", "c_refuel", "c_aiact", "c_partis"], 380, w=170, h=70, gap=12, x0=0, x1=720)
    + row(["c_pipeda", "c_ccspa", "c_appr"], 470, w=170, h=70, gap=20, x0=520, x1=1200),
)

# 8f. Architecture maturity (v10) ---------------------------------------------------------
view(
    "maturity-scorecard", "Architecture maturity scorecard: nine characteristics", "Architecture capability assessment",
    "Preliminary phase: Architecture Capability",
    "The Architecture Capability Maturity Model (ACMM) scores nine characteristics separately. Each is shown with its "
    "level today and its target for 2030, next to the part of the model that supplies the evidence. Select one to see "
    "its level for every year, what holds it back and why the target stops where it does.",
    615,
    scorecard_nodes({
        "am_process": "bp_govarch", "am_develop": "ac_ea", "am_business": "bo_outled", "am_senior": "stk_exec",
        "am_units": "br_domarch", "am_comms": "bp_mentor", "am_security": "cap_cyber", "am_govern": "ac_archchk",
        "am_invest": "cm_3prm"}, assessor="br_matur", process="bp_matur", outcome="o_maturity"),
)

view(
    "maturity-roadmap", "Architecture maturity roadmap 2026 to 2030", "Implementation and migration viewpoint",
    "Preliminary phase, and Phases E to H",
    "Three funded stages take the architecture practice from level 2 to level 4, in step with the programme's plateaus. "
    "An independent assessment opens the first stage, releases the money for the third and confirms the result. "
    "Automated checks and outcome baselines come first, because checks are cheap and a baseline cannot be measured later.",
    780,
    [box("gap_prac", 20, 15, 1160, 45)]
    + row(["pl_base", "pl_tr", "pl_tgt", "pl_eco", "pl_core"], 95, w=212, h=65, gap=25)
    + [box("dl_st1", 240, 195, 260, 80), box("dl_st2", 520, 195, 270, 80), box("dl_st3", 810, 195, 165, 80),
       box("ctr_wp13", 985, 185, 205, 110),
       box("ie_acmm0", 15, 350, 196, 65),
       box("wp13", 230, 310, 960, 120,
           [box("st_1", 240, 345, 260, 70), box("st_2", 520, 345, 360, 70), box("st_3", 900, 345, 280, 70)]),
       box("cr_007", 15, 465, 196, 100), box("ie_acmm3", 890, 470, 145, 85), box("ie_acmm4", 1045, 470, 145, 85),
       box("bo_outled", 130, 590, 160, 90), box("ac_archchk", 305, 590, 190, 90), box("br_domarch", 515, 590, 125, 90),
       box("as_trans", 650, 590, 150, 90), box("as_nfr", 810, 590, 180, 90)]
    + row(["rq_class", "rq_mlreg", "rq_focus"], 705, w=230, h=60, gap=20, x0=0, x1=800),
)


# View metadata (v7): standard ArchiMate viewpoint declared on the view, plus the TOGAF /
# ISO 42010 stakeholders and concerns each view answers. Mixed cross-layer views use the
# Layered viewpoint (all concepts allowed); their purpose is kept as the custom viewpoint name.
VIEW_META = {
    "motivation": ("Motivation", "Executive board; regulators; passengers", "Why the airline is changing and what it has committed to"),
    "capabilities": ("Capability Map", "Executive board; investment committee", "Which capabilities need investment and how much"),
    "value-stream": ("Layered", "Passengers; commercial and operations leaders", "Which capabilities each stage of the customer journey depends on"),
    "booking": ("Layered", "Product owners; solution architects", "How a booking flows from channel to infrastructure"),
    "disruption": ("Layered", "Operations control; customer care", "How disruption is detected, re-booked and communicated"),
    "applications": ("Layered", "Solution and enterprise architects", "Which applications exist and how they exchange data"),
    "data-governance": ("Layered", "Chief data officer; data owners; DPO", "Who owns, classifies and retains each data object"),
    "data-platform": ("Layered", "Chief data officer; data engineers", "How data moves from source to certified metrics"),
    "ai-solutions": ("Layered", "AI platform lead; CISO; DPO", "How AI and agentic solutions are built, governed and served"),
    "technology": ("Layered", "Infrastructure and cloud leads; airport operations", "Where systems run and how sites connect"),
    "cloud-platform": ("Layered", "Cloud platform lead; FinOps lead", "Which platform capabilities cloud services provide"),
    "arch-governance": ("Layered", "Architecture review board; enterprise architects", "How standards, reviews and exceptions are governed"),
    "solution-delivery": ("Layered", "Delivery leads; product owners; architects", "How a solution moves from inception to post-implementation review"),
    "compliance": ("Layered", "CISO; DPO; regulators", "Which EU and industry rules apply and what meets them"),
    "ecosystem": ("Layered", "Commercial director; alliance lead; cargo director", "How retailing, interline and cargo work in the 2029 ecosystem"),
    "class1-na": ("Layered", "General counsel; VP network planning; VP revenue management", "North American compliance and AI-enabled network and pricing"),
    "loyalty-spinoff": ("Layered", "Board; ArcPoints; DPO; integration office", "What the loyalty spin-off changes in every layer"),
    "acquisition": ("Layered", "Board; competition authorities; integration office", "What the acquisition changes in every layer"),
    "touchpoints": ("Layered", "Customer experience director; product owners", "Which services customers use, through which touchpoints, and what realises them"),
    "outcome-vs": ("Outcome Realization", "Executive board; investment committee", "Which stages and capabilities realise each committed outcome"),
    "decisions": ("Layered", "Architecture review board; domain owners", "Which decisions are binding and who owns them"),
    "roadmap": ("Implementation and Migration", "Programme directors; investment committee", "How plateaus, work packages and deliverables close the gaps"),
    "cyber-risk": ("Layered", "CISO; executive board; regulators", "Which threats and weaknesses create each cyber risk and which controls reduce it"),
    "cyber-ot": ("Layered", "CISO; OT and infrastructure leads; maintenance and engineering", "How cyber and OT security is organised, implemented and funded"),
    "erp-hr": ("Layered", "CFO; chief people officer; CISO; enterprise architects", "Which back-office needs exist, which products meet them, and what changes if the vendor changes"),
    "programme-trace": ("Layered", "Investment committee; programme directors", "Why each work package exists and which outcomes it serves"),
    "change-governance": ("Layered", "Architecture review board; delivery leads", "Which contract governs each work package and how changes are handled"),
    "organization": ("Layered", "Executive board; divisional heads", "Who performs each business function and which collaborations SkyArc takes part in"),
    "locations": ("Layered", "Infrastructure lead; DPO; general counsel", "Where systems and sites are, and which jurisdiction's rules apply"),
    "maturity-scorecard": ("Layered", "Executive board; internal audit; enterprise architects", "How mature the architecture practice is, on what evidence, and where it should stop"),
    "maturity-roadmap": ("Layered", "Executive board; investment committee; enterprise architects", "Which steps raise the practice, when each is funded and what proves it worked"),
}
for _v in VIEWS:
    _v["std_viewpoint"], _v["stakeholders"], _v["concerns"] = VIEW_META[_v["key"]]

# Domain segment that owns each view (exchange-file Views folder).
VIEW_DOMAIN = {
    "motivation": "strategy", "capabilities": "strategy", "value-stream": "strategy", "outcome-vs": "strategy",
    "booking": "commercial", "ecosystem": "commercial", "touchpoints": "customer", "loyalty-spinoff": "loyalty",
    "disruption": "operations", "class1-na": "operations", "applications": "technology",
    "data-governance": "data_ai", "data-platform": "data_ai", "ai-solutions": "data_ai",
    "technology": "technology", "cloud-platform": "technology", "compliance": "security",
    "acquisition": "corpdev", "arch-governance": "governance", "solution-delivery": "governance",
    "decisions": "governance", "roadmap": "governance", "programme-trace": "governance", "cyber-risk": "security", "cyber-ot": "security", "erp-hr": "people",
    "change-governance": "governance", "organization": "strategy", "locations": "technology",
    "maturity-scorecard": "governance", "maturity-roadmap": "governance",
}
for _v in VIEWS:
    _v["domain"] = VIEW_DOMAIN[_v["key"]]
