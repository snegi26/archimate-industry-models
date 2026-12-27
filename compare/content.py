"""What the comparison page says about the models.

Names, descriptions, statuses, counts and figures are never typed here: build.py reads them from the published
exchange files. This module only holds the judgement a model cannot supply, which is what counts as the same
pattern or the same question. It refers to elements by key, and the build stops if a key no longer exists.
"""

SITE = "https://snegi26.github.io/archimate-industry-models/"

# key -> (short name, what it is, exchange file under docs/, page address)
MODELS = {
    "airline": ("SkyArc Airways", "Airline, full enterprise model", "skyarc-airways-archimate.xml", SITE),
    "bank": ("Larkwater Bank", "Bank, lending, payments, security, finance and HR", "bank/larkwater-bank-archimate.xml", SITE + "bank/"),
    "defense": ("Valmere Defence Force", "Defence, supply, readiness, security, finance and HR",
                "defense/valmere-defence-archimate.xml", SITE + "defense/"),
}

# One comparable thread per model. Each element must be related, in the model, to one that comes before it.
THREAD = [
    ("Why change", {"airline": ["drv_digital"], "bank": ["drv_core"], "defense": ["drv_coal"]}),
    ("What is wrong today", {"airline": ["as_disr"], "bank": ["as_batch"], "defense": ["as_manual"]}),
    ("Goal", {"airline": ["g_ops"], "bank": ["g_fast"], "defense": ["g_share"]}),
    ("Measured by", {"airline": ["o_rebook"], "bank": ["o_sameday"], "defense": ["o_release"]}),
    ("What it takes", {"airline": ["coa_auto", "cap_occ"], "bank": ["rq_instant"], "defense": ["rq_auto"]}),
    ("Application", {"airline": ["ac_disr"], "bank": ["ac_payhub"], "defense": ["ac_guard"]}),
    ("Runs on", {"airline": ["ts_cont"], "bank": ["ts_run"], "defense": ["n_guard"]}),
    ("Delivered by", {"airline": ["wp3"], "bank": ["wp4"], "defense": ["pl_2", "dl2", "wp2"]}),
]

# (phase letters, title, what the phase produces in every model, figures as (label, selector))
# A selector is an ArchiMate type, or a key prefix ending in "_".
PHASES = [
    (("P", "A"), "Preliminary and A: Architecture Vision",
     "Drivers and findings lead to goals, and principles and constraints bind every later view.",
     [("drivers", "Driver"), ("goals", "Goal"), ("principles", "Principle"), ("constraints", "Constraint")]),
    (("B",), "B: Business Architecture",
     "A capability map with a maturity heat map, then one value stream worked through in detail.",
     [("capabilities", "Capability"), ("business processes", "BusinessProcess")]),
    (("C",), "C: Information Systems Architecture",
     "Components realise capabilities, and most data objects carry a classification and an owner.",
     [("components", "ApplicationComponent"), ("data objects", "DataObject")]),
    (("D",), "D: Technology Architecture",
     "Technology services describe what the hosts offer, so applications rarely depend on a named host.",
     [("nodes", "Node"), ("technology services", "TechnologyService")]),
    (("E", "F"), "E and F: Opportunities, Solutions and Migration Planning",
     "Plateaus list their building blocks, so the gap matrix is derived instead of written by hand.",
     [("plateaus", "Plateau"), ("work packages", "WorkPackage"), ("gaps", "Gap")]),
    (("G",), "G: Implementation Governance",
     "Decisions are model elements, linked to what they decide about.",
     [("decisions", "adr_"), ("architecture contracts", "ctr_")]),
    (("H",), "H: Architecture Change Management",
     "Change requests record what reopened the ADM and which decisions moved.",
     [("change requests", "cr_")]),
    (("RM",), "Requirements Management",
     "Requirements sit between outcomes and the components that meet them.",
     [("requirements", "Requirement")]),
]

# (pattern, the problem it solves, {model: (how it looks there, [element keys])})
PATTERNS = [
    ("Old and new run side by side",
     "The legacy system can't stop while its replacement is built.", {
         "airline": ("A register says which system owns each record, by carrier and by stage. Bookings move in cohorts.",
                     ["bo_sor", "ac_pss", "ac_order", "ac_migr"]),
         "bank": ("New loans open on the new ledger. Existing loans stay on the old core.",
                  ["coa_strangle", "ac_ledger", "ac_core"]),
         "defense": ("The national system stays the system of record, and new services are fielded around it.",
                     ["coa_incr", "ac_nls", "ac_picture"]),
     }),
    ("Evidence kept as the work happens",
     "A regulator or auditor will ask why, long after the event.", {
         "airline": ("The cause of each disruption is recorded for passenger-rights claims.",
                     ["rq_evid", "bp_elig", "ac_ops"]),
         "bank": ("Inputs, policy version, model version and reasons are stored together.",
                  ["rq_audit", "ac_audit", "do_decision"]),
         "defense": ("Every release and access decision is logged, even without a link, and merged later.",
                     ["rq_audit", "ac_audit", "do_audit"]),
     }),
    ("A person decides the hard cases",
     "Automation handles the routine, but someone must own the exceptions.", {
         "airline": ("AI agents need approval for consequential actions and hand over to staff.",
                     ["p_rai", "rq_agent", "ac_agentgw"]),
         "bank": ("Referred and contested applications go to an underwriter.",
                  ["rq_reason", "bp_review", "br_uw"]),
         "defense": ("A release officer owns the rules and decides what the rules cannot.",
                     ["br_release", "ac_guard"]),
     }),
    ("Rules kept apart from the software",
     "Rules change on a different clock from the systems that apply them.", {
         "airline": ("Compensation eligibility is evaluated against external rules for each regime.",
                     ["bp_elig", "c_appr"]),
         "bank": ("Credit policy is versioned and approved separately from the scoring model.",
                  ["ac_decide", "ac_model", "p_explain"]),
         "defense": ("The security policy is data that a decision service reads, at each site.",
                     ["do_policy", "ac_pdp"]),
     }),
    ("One controlled way to share data",
     "Another organisation needs part of the data, and only that part.", {
         "airline": ("A sharing agreement, a partner API and a clean room separate the airline from its loyalty company.",
                     ["ct_dsa", "ai_loyapi", "ac_cleanroom"]),
         "bank": ("Partners read a copy through one gateway, and only what the customer agreed to.",
                  ["rq_consent", "ac_apigw", "ac_datasvc"]),
         "defense": ("One guard checks each label and removes what may not leave the national network.",
                     ["ct_share", "ac_guard", "ac_gateway"]),
     }),
    ("Being inside earns no trust",
     "An attacker who gets in should not find every door open.", {
         "airline": ("Every identity is verified, and vendor access is brokered, recorded and limited in time.",
                     ["co_ident", "cm_mfa", "cm_pam", "ac_pam"]),
         "bank": ("Every call proves who is calling, whatever zone it comes from.",
                  ["z_service", "as_authz", "ac_pam"]),
         "defense": ("Each request is checked against its label and clearance, not its network.",
                     ["rq_access", "ac_pdp", "ac_iam"]),
     }),
    ("Threats traced to controls",
     "Security work is easy to list and hard to justify, so controls are tied to the threats they answer.", {
         "airline": ("Malware reaching hub machinery leads to a rated risk, an objective and monitoring.",
                     ["te_ot", "rk_ot", "co_otsafe", "cm_otmon", "ac_otmon"]),
         "bank": ("Misused staff access leads to access granted per task, then approved and recorded.",
                  ["th_admin", "rq_priv", "ac_pam"]),
         "defense": ("Malware crossing from the site network leads to a one-way gateway.",
                     ["te_bridge", "rk_bridge", "rq_zone", "n_diode"]),
     }),
    ("A planned way to keep working",
     "Something will fail, so the fallback is designed and given a target.", {
         "airline": ("A second cloud region stands by, with recovery targets for the main services.",
                     ["rq_rto", "n_cloud2", "ts_dr"]),
         "bank": ("A second Canadian region takes over within the disruption tolerance.",
                  ["rq_tolerance", "n_region_b", "n_k8s2"]),
         "defense": ("Each site has its own server and data, because losing the link is normal.",
                     ["rq_offline", "n_edge", "ss_sync"]),
     }),
    ("An industry standard as shared language",
     "Partners and suppliers should not need a private dictionary.", {
         "airline": ("IATA standards for selling, interline and cargo.", ["rq_ndc", "ai_ooil", "ac_onerec"]),
         "bank": ("BIAN service domains set the service boundaries.", ["p_bian", "sd_disb", "sd_payinit"]),
         "defense": ("NATO label formats and mission network profiles.", ["p_open", "rq_label", "c_fmn"]),
     }),
    ("A maturity target that fits the organisation",
     "The top level of a maturity model costs money and rarely pays everywhere, so each model says where to stop.", {
         "airline": ("Level 2 to level 4 by 2030, held back by an acquisition. Level 5 only where law or automated checks "
                     "already supply the data.", ["as_practice", "am_units", "am_security", "am_govern"]),
         "bank": ("Level 2 to level 4 by 2029, a year sooner, because its regulator already expects a framework. Level 5 only "
                  "in security.", ["as_practice", "c_b13", "am_security"]),
         "defense": ("Level 1 to level 3 by 2031, because its decisions are still proposals. Level 4 only where "
                     "authorization needs the evidence.", ["as_practice", "bo_reg", "am_security", "am_govern"]),
     }),
]

# The finance and HR vendor choice, in the same shape as PATTERNS: (aspect, note, {model: (text, [element keys])})
VENDORS = [
    ("The need", "Capabilities come first and name no vendor.", {
        "airline": ("The same three capabilities.", ["cap_r2r", "cap_p2p", "cap_h2r"]),
        "bank": ("The same three capabilities.", ["cap_r2r", "cap_p2p", "cap_h2r"]),
        "defense": ("The same three capabilities.", ["cap_r2r", "cap_p2p", "cap_h2r"]),
    }),
    ("The choice", "All three are still proposals.", {
        "airline": ("One suite from one vendor.", ["ac_s4", "ac_sf"]),
        "bank": ("One product for finance and one for HR, from two vendors.", ["ac_s4", "ac_wd"]),
        "defense": ("No product yet. Suites and single products compete on the same terms.", ["sb_erp", "sb_hr"]),
    }),
    ("What it gains", "The reason to choose it.", {
        "airline": ("One agreement covers both services, and there is less to integrate.", ["ba_sap", "ct_sap"]),
        "bank": ("Each product is chosen for its own job, under its own contract.", ["ct_sap", "ct_wd"]),
        "defense": ("The needs stay the same whichever vendor wins.", ["abb_erp", "abb_hr"]),
    }),
    ("What it costs", "The part that is easy to leave out.", {
        "airline": ("Finance and HR both depend on one vendor, and one renewal covers both.", ["ct_sap", "ac_btp"]),
        "bank": ("The bank has more integration to own, and two vendors to oversee.", ["ac_int", "ac_vendorreg"]),
        "defense": ("The choice takes longer, and the products arrive in the last increment.", ["wp5", "pl_4"]),
    }),
    ("Where worker data sits", "In each model the vendor runs the HR service, outside the organisation's own boundary.", {
        "airline": ("In the vendor's Canadian data centres, with transfer terms for staff in the EU.",
                    ["n_sap_sf", "ct_sap"]),
        "bank": ("Policy says Canada. The HR contract still marks the location as to confirm.",
                 ["n_wd", "rq_where", "ct_wd"]),
        "defense": ("Only in approved national regions, including backups and support access.", ["n_hr", "rq_home"]),
    }),
    ("What makes it possible to leave", "Every option needs a way out before the contract is signed.", {
        "airline": ("The products stay unmodified, and the contract includes a data export and an exit period.",
                    ["rq_cleancore", "ct_sap"]),
        "bank": ("The bank owns the integrations and rehearses each key exit every year.", ["ac_int", "rq_exit"]),
        "defense": ("Special rules sit in the force's own layer, and a full export is tested every year.",
                    ["ac_ext", "rq_exit"]),
    }),
    ("When it fits", "Our reading, not a rule from the models.", {
        "airline": ("Fewer contracts and less integration matter more than choosing each product.", []),
        "bank": ("The team is strong enough to run the integrations itself.", []),
        "defense": ("Purchasing must be open to competition, or the purchase is years away.", []),
    }),
]

# (question, what the comparison shows, {model: [decision keys]}). Each decision belongs to one question. Decisions
# added to a model later appear in their own group on the page until they are placed here.
QUESTIONS = [
    ("How do we replace what we have without stopping?",
     "All three reject a single cutover. They differ in what moves in stages: bookings, new loans, or field capability.",
     {"airline": ["adr_001", "adr_002", "adr_018"], "bank": ["adr_004", "adr_006"], "defense": ["adr_004"]}),
    ("What may cross to another organisation?",
     "The airline separates one company and joins another, the bank opens customer data to partners, and the force "
     "shares with allies that change by operation. Each limits what crosses and how.",
     {"airline": ["adr_016", "adr_017", "adr_019"], "bank": ["adr_010", "adr_012"], "defense": ["adr_002", "adr_003", "adr_007"]}),
    ("Where do we draw interfaces and service boundaries?",
     "The airline and the bank both start from a public industry standard.",
     {"airline": ["adr_003", "adr_004", "adr_006"], "bank": ["adr_001", "adr_011"], "defense": []}),
    ("How do we stay accountable for automated decisions?",
     "The airline limits what an agent may do, the bank separates policy from model, and the force lets a commander "
     "overrule a rating with a reason.",
     {"airline": ["adr_009", "adr_013", "adr_014"], "bank": ["adr_002", "adr_003", "adr_008", "adr_009"],
      "defense": ["adr_006"]}),
    ("What still works when something fails?",
     "The same question gets three answers: another region, another payment rail, or a server on site.",
     {"airline": ["adr_007"], "bank": ["adr_005", "adr_007"], "defense": ["adr_001", "adr_013"]}),
    ("How do we contain an attack and satisfy the regulators?",
     "All three plan for attacks that get in. The airline and the force fence off machinery, and the bank checks "
     "identity on every call and joins its security and fraud signals.",
     {"airline": ["adr_011", "adr_012", "adr_020", "adr_021"], "bank": ["adr_013", "adr_014", "adr_015"],
      "defense": ["adr_005", "adr_008", "adr_009"]}),
    ("How do we buy what every business needs?",
     "The airline takes one suite, the bank takes two vendors, and the force lets vendors compete. All three keep the "
     "products standard and put their own rules outside them.",
     {"airline": ["adr_022", "adr_024"], "bank": ["adr_016", "adr_018", "adr_019"], "defense": ["adr_010", "adr_012"]}),
    ("Who owns the worker record?",
     "All three give the same answer, whatever the vendor: HR changes the record once, and access follows.",
     {"airline": ["adr_023"], "bank": ["adr_017"], "defense": ["adr_011"]}),
    ("What is specific to the business?",
     "Some decisions do not transfer, and the method does not pretend they do.",
     {"airline": ["adr_005", "adr_008", "adr_010", "adr_015"], "bank": [], "defense": []}),
]

CONCLUSIONS = [
    ("What carried over", [
        "The order of work: driver, finding, goal, outcome, requirement, component, host, work package.",
        "Decisions, gaps and work packages as linked model elements.",
        "The exporter, checks and page builder in the shared framework.",
    ]),
    ("What changed by industry", [
        "The reference model: IATA standards, BIAN service domains, or NATO and DoD viewpoints.",
        "The main tension: revenue against disruption, speed against proof, sharing against secrecy.",
        "The vendor choice for finance and HR: one suite, two vendors, or an open competition.",
        "How far to take the architecture practice, from level 3 in the small force to level 4 in the airline and the bank.",
        "Who signs: a business owner, a risk officer, or a security authority.",
    ]),
    ("What this does not prove", [
        "All three models are fictional and come from the same author and framework, so some likeness is by design.",
        "The bank and defence models cover selected threads, so an empty cell means not modelled, not unnecessary.",
        "Product names are examples, not advice. Check hosting, terms and prices with the vendor.",
        "Costs and benefits come from one method, but every input is invented, and so is every maturity level. A higher return in one model says nothing about "
        "its industry.",
    ]),
]
