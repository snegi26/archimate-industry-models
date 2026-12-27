"""What the comparison page says about the models.

Names, descriptions, statuses, counts and figures are never typed here: build.py reads them from the published
exchange files. This module only holds the judgement a model cannot supply, which is what counts as the same
pattern or the same question. It refers to elements by key, and the build stops if a key no longer exists.
"""

SITE = "https://snegi26.github.io/skyarc-archimate-airline/"

# key -> (short name, what it is, exchange file under docs/, page address)
MODELS = {
    "airline": ("SkyArc Airways", "Airline, full enterprise model", "skyarc-airways-archimate.xml", SITE),
    "bank": ("Larkwater Bank", "Bank, first slice", "bank/larkwater-bank-archimate.xml", SITE + "bank/"),
    "defense": ("Valmere Defence Force", "Defence, first slice", "defense/valmere-defence-archimate.xml",
                SITE + "defense/"),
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
         "bank": ("Consent is recorded and expires, ahead of draft open banking rules.",
                  ["rq_consent", "ac_party", "c_cdb"]),
         "defense": ("One guard checks each label and removes what may not leave the national network.",
                     ["ct_share", "ac_guard", "ac_gateway"]),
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
]

# (question, what the comparison shows, {model: [decision keys]}). Each decision belongs to one question. Decisions
# added to a model later appear in their own group on the page until they are placed here.
QUESTIONS = [
    ("How do we replace what we have without stopping?",
     "All three reject a single cutover. They differ in what moves in stages: bookings, new loans, or field capability.",
     {"airline": ["adr_001", "adr_002", "adr_018"], "bank": ["adr_004"], "defense": ["adr_004"]}),
    ("What may cross to another organisation?",
     "The airline splits a company in two and joins another. The force works with partners that change by operation, "
     "so protection travels with the data.",
     {"airline": ["adr_016", "adr_017", "adr_019"], "bank": [], "defense": ["adr_002", "adr_003"]}),
    ("Where do we draw interfaces and service boundaries?",
     "The airline and the bank both start from a public industry standard.",
     {"airline": ["adr_003", "adr_004", "adr_006"], "bank": ["adr_001"], "defense": []}),
    ("How do we stay accountable for automated decisions?",
     "The bank separates policy from model. The airline limits what an agent may do. Both keep the evidence.",
     {"airline": ["adr_009", "adr_013", "adr_014"], "bank": ["adr_002", "adr_003"], "defense": []}),
    ("What still works when something fails?",
     "The same question gets three answers: another region, another payment rail, or a server on site.",
     {"airline": ["adr_007"], "bank": ["adr_005"], "defense": ["adr_001"]}),
    ("How do we satisfy several security regimes once?",
     "One security baseline covers several regulators, and country-specific duties are tracked apart.",
     {"airline": ["adr_011", "adr_012", "adr_020"], "bank": [], "defense": ["adr_005"]}),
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
        "Who signs: a business owner, a risk officer, or a security authority.",
    ]),
    ("What this does not prove", [
        "All three models are fictional and come from the same author and framework, so some likeness is by design.",
        "The bank and defence models are first slices, so an empty cell means not modelled, not unnecessary.",
        "Costs and benefits are sample values. Compare how they are recorded, not the amounts.",
    ]),
]
