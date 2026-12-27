"""Narrative for the ADRs added since v6 (ADR-016 onwards). Structured like the v5.1 pack:
context, three evaluated options, decision and NFRs, failure modes, fitness functions."""

ADR_TEXT = {
    "adr_016": {
        "context": "The board plans to spin the frequent-flyer programme off into ArcPoints, a separate company with outside investors. Today members, accruals, redemption seats, identity and the customer data platform share databases with the airline (as_loyent). ArcPoints must operate from the effective date, but it has no systems or staff of its own.",
        "cols": ["Time to Day 1", "Separation risk", "Ongoing cost"],
        "options": [
            ("A. Keep loyalty on the airline platform permanently", "Fastest", "Fails the separation; shared data breaks controller rules", "Hidden cross-subsidy", "Rejected"),
            ("B. Clone-and-go copy of the platform at signing", "Slow (copy before close)", "Two diverging copies; member data duplicated", "Double run cost", "Rejected"),
            ("C. API-first logical separation, TSA, then tenant move", "Day 1 ready", "Clear boundary from Day 1", "TSA fee recovered at cost plus margin", "Selected"),
        ],
        "decision": "On the effective date, member data, access rights and environments are split logically and every airline-loyalty exchange goes through the ArcPoints accrual and redemption API (ai_loyapi). SkyArc runs the loyalty platform for ArcPoints under the TSA (ct_tsa), with an exit date per service (rq_tsaexit). The platform moves to ArcPoints' own Azure tenant (n_loyten) within 18 months. NFRs: <300 ms p95 accrual and balance calls; 99.9% partner API availability; zero shared database connections after Day 1.",
        "failure": "If the partner API is unavailable, the order system queues accruals and replays them; redemptions fail closed with a clear message rather than oversell award seats.",
        "fitness": "Automated scan blocking any direct database link between airline and loyalty schemas; monthly TSA exit-readiness score per service.",
    },
    "adr_017": {
        "context": "After the spin-off SkyArc and ArcPoints are separate data controllers (c_cdsa). Joint marketing, tier recognition and service recovery still need passenger and member data, but PIPEDA, Quebec Law 25 and GDPR need a contract, a lawful basis and consent for every use.",
        "cols": ["Privacy posture", "Commercial value", "Effort"],
        "options": [
            ("A. Replicate member data into the airline CDP", "Breaks controller separation", "High", "Low", "Rejected"),
            ("B. No data sharing at all", "Safe", "Loses tier recognition and joint offers", "Low", "Rejected"),
            ("C. Data sharing agreement, consent and a data clean room", "Purpose-bound, auditable", "Keeps the key uses", "Moderate (WP9, WP5)", "Selected"),
        ],
        "decision": "Only the fields and purposes listed in the data sharing agreement (ct_dsa) are exchanged, through the partner API (rq_loyapi). Joint analytics run on hashed identifiers in the data clean room (ac_cleanroom); no raw member records land in the airline CDP. Consent and erasure events flow both ways and extend ADR-012. NFRs: erasure propagated to the other party within 72 hours; 100% of shared fields mapped to a purpose.",
        "failure": "If the clean room or the consent feed is down, joint campaigns pause; tier recognition falls back to the tier carried on the order.",
        "fitness": "Quarterly audit comparing exchanged fields with the agreement; automated test that no member table exists outside the ArcPoints tenant after TSA exit.",
    },
    "adr_018": {
        "context": "Tamarack Air runs a different PSS and DCS (as_acqest). ADR-002 governs PSS-OMS coexistence for one carrier only. After close two carriers, two PSSs and SkyArc's order system must coexist without split bookings or broken check-in, and synergies need one platform within 24 months (o_onepss).",
        "cols": ["Customer risk", "Synergy timing", "Cost"],
        "options": [
            ("A. Big-bang host migration at close", "Very high; no pre-close access allowed", "Fastest", "High rollback cost", "Rejected"),
            ("B. Keep two PSSs permanently", "Low", "No IT synergies", "Two vendor contracts", "Rejected"),
            ("C. Coexist behind the control plane, migrate by cohort", "Low; cohorts can roll back", "Within 24 months", "Moderate (WP10)", "Selected"),
        ],
        "decision": "The system-of-record register (bo_sor) gains a carrier dimension. Tamarack stays on its own PSS (ac_acqpss) on Day 1, connected through the integration control plane. The migration factory (ac_migr) moves bookings into SkyArc orders cohort by cohort (by route and departure month), using the cross-reference (do_xref). Supersedes ADR-002. NFRs: 100% booking reconciliation per cohort; <0.01% migration defects; no cohort migrated inside 72 hours of departure.",
        "failure": "A cohort that fails reconciliation is rolled back to the Tamarack PSS and the next cohort waits; IROPS freezes migration.",
        "fitness": "Reconciliation gate per cohort in CI/CD; weekly count of bookings left on the Tamarack PSS against plan.",
    },
    "adr_019": {
        "context": "Until close the two airlines are competitors (c_merger). Exchanging competitively sensitive data or connecting systems early is gun-jumping. Yet Day 1 needs both brands to sell and reprotect each other's customers (rq_dayone).",
        "cols": ["Legal risk", "Day 1 readiness", "Effort"],
        "options": [
            ("A. Connect systems and share data at signing", "Unacceptable gun-jumping", "High", "Low", "Rejected"),
            ("B. Do nothing until close", "Safe", "Poor; months of planning lost", "Low", "Rejected"),
            ("C. Clean team before close, interline and event bridge on Day 1", "Controlled", "Good", "Moderate (WP10)", "Selected"),
        ],
        "decision": "Before close a ring-fenced clean team (bp_cleanteam) analyses aggregated data in the clean room (ac_cleanroom). On Day 1 the airlines sell each other's flights through the SRSIA interline API (ai_ooil, ct_srsia, extending ADR-003) and share flight and booking events through the control plane (ac_intcp), not through shared inventory. NFRs: Day 1 interline sell and reprotection on 100% of overlapping routes; flight events shared within 60 seconds.",
        "failure": "If the interline link fails, agents reprotect manually under the existing interline agreement; event loss is replayed from the control plane.",
        "fitness": "Pre-close access log review by counsel; Day 1 rehearsal with synthetic bookings on both PSSs.",
    },
    "adr_020": {
        "context": "Both scenarios connect estates SkyArc does not control: ArcPoints' new tenant and Tamarack's hosting (n_acqdc). EASA Part-IS and Canada's CCSPA (c_ccspa) apply to Tamarack once it is part of the group, and a trusted link to an unknown estate is the usual way in for attackers.",
        "cols": ["Security posture", "Integration speed", "Effort"],
        "options": [
            ("A. Flat network trust at close", "Weak; inherits unknown risk", "Fastest", "Low", "Rejected"),
            ("B. No connectivity until full rebuild", "Strong", "Blocks Day 1", "High", "Rejected"),
            ("C. Segmented interconnect, cross-tenant identity, SIEM first", "Least privilege", "Service by service", "Moderate (WP6, WP9, WP10)", "Selected"),
        ],
        "decision": "Tamarack connects through a segmented interim interconnect (cn_acq) opened one service at a time; ArcPoints through cross-tenant private connectivity and B2B identity (ts_xtenant). No link opens until the estate's logs flow into the SIEM (ac_siem) and its identities are federated (ss_iam). The ISMS scope extends to Tamarack at close, extending ADR-011. NFRs: 100% of interconnect flows on an allow-list; Tamarack in SIEM before Day 1.",
        "failure": "On a detected compromise the interconnect is cut at the firewall and Day 1 falls back to interline messaging only.",
        "fitness": "Monthly allow-list drift check; quarterly penetration test of both interconnects.",
    },
    "adr_021": {
        "context": "Hub baggage and hangar systems can be reached from the corporate network (vu_flat), and some of their controllers can no longer be patched (vu_legacy). Suppliers hold standing remote access (vu_3p). Ransomware could therefore stop the operation (rk_outage) or reach safety-relevant OT and aircraft systems (rk_ot), and recovery from a destructive attack has never been rehearsed (gap_cyber).",
        "cols": ["Containment", "Recovery", "Effort"],
        "options": [
            ("A. Keep the flat network; add monitoring and endpoint tools", "Weak; an intruder is seen but not stopped", "Untested", "Low", "Rejected"),
            ("B. Disconnect OT from IT completely", "Strong", "Untested; IT platforms stay exposed", "High; loses remote support and live baggage data", "Rejected"),
            ("C. Zones and conduits, brokered access, immutable recovery", "Stops at zone boundaries", "Rehearsed from clean copies", "High (WP11, WP6)", "Selected"),
        ],
        "decision": "Baggage, gate and hangar systems move into separate IEC 62443 zones (cn_ot, cm_segment). The IT/OT DMZ (n_otdmz) is the only conduit to corporate IT, and vendor sessions are brokered, approved, time-boxed and recorded (ac_pam, cm_pam). Following the assume-breach principle (p_assume), tier-1 platforms are rebuilt in a clean environment from immutable copies (ac_backup, cm_backup). This extends ADR-011 to OT and complements the regional failover in ADR-007, which does not protect against corrupted data. NFRs: zero direct IT-to-OT paths; 100% of vendor OT sessions brokered and recorded; every tier-1 service restored within its approved RTO in a full rehearsal each year.",
        "failure": "If the DMZ is lost or an intrusion is suspected, the conduit is closed and each OT zone keeps running locally, with vendor work done on site. If the primary platforms are encrypted, the incident commander (br_csirt) isolates them and tier-1 services are restored in the agreed order (bp_cyberrec).",
        "fitness": "Continuous passive check for OT traffic that bypasses the DMZ (ac_otmon); monthly review of standing vendor accounts, with a target of zero; regular restore tests and one full cyber recovery rehearsal a year.",
    },
    "adr_022": {
        "context": "Finance and HR run on ageing on-premises packages (ac_legacyerp) close to end of support, with manual feeds to identity, crew and revenue accounting. The business needs record to report, procure to pay and hire to retire (cap_r2r, cap_p2p, cap_h2r); the question is who supplies them.",
        "cols": ["Fit between HR and finance", "Integration to own", "Vendor dependence"],
        "options": [
            ("A. Best of breed: SAP S/4HANA for ERP, another vendor for HR", "Good with work", "High: worker, cost-centre and payroll flows between vendors", "Spread across two vendors", "Rejected"),
            ("B. One SAP suite: S/4HANA and SuccessFactors", "Tight: shared cost centres and organisation", "Lower: SAP-delivered integration between the two", "Concentrated; managed through one contract", "Selected"),
            ("C. Upgrade the legacy packages on premises", "Unchanged", "Unchanged manual feeds", "Low", "Rejected"),
        ],
        "decision": "S/4HANA Cloud Private Edition (ac_s4) realises the ERP building block (ac_erp) and SuccessFactors Employee Central (ac_sf) realises core HR (ac_hcm), both run by SAP (ba_sap) under one subscription (ct_sap) in SAP Canadian data centres (n_sap_pce, n_sap_sf). Capabilities, processes and the generic building blocks name no vendor, so a later change replaces only the products, contract, hosting and flows. Core HR goes live first, by the end of 2029; finance and procurement follow by the end of 2030, with extended maintenance on the legacy packages until then (cr_006).",
        "failure": "If SAP services are unavailable, flights and sales continue: journals and worker events queue in the integration control plane (ac_intcp) and replay; month-end close and payroll dates are the critical windows.",
        "fitness": "Annual vendor review of service levels and exit readiness (bp_tprm); a test export of finance and worker data each year.",
    },
    "adr_023": {
        "context": "Accounts, crew records and cost centres are created by hand from emails and spreadsheets, so leavers keep access and crew bases drift. Zero-trust access (ADR-012) needs one trusted source of who works here.",
        "cols": ["Access risk", "Data quality", "Effort"],
        "options": [
            ("A. Each system keeps its own staff list", "High: leavers keep access", "Drifts", "Low", "Rejected"),
            ("B. Identity platform as the master", "Medium", "HR facts entered twice", "Medium", "Rejected"),
            ("C. Core HR as the system of record; events drive the rest", "Low: leaver disables access the same day", "One worker record", "Moderate (WP12, WP11)", "Selected"),
        ],
        "decision": "SuccessFactors (ac_sf) masters the worker record (do_worker, rq_sorworker). Joiner, mover and leaver events (be_jml) provision, change and disable Entra ID accounts (ss_iam) and update crew master data in the crew system (ac_crew). The system-of-record register (bo_sor) records the rule. NFRs: leaver access removed within 4 hours of the effective time; no account without a worker record, except approved service accounts. Until core HR is live at the end of 2029, the legacy HR system stays the source, and leavers are checked against it every day.",
        "failure": "If provisioning stops, joiners are created by the service desk under a time-boxed exception and reconciled when it resumes; leavers can always be disabled manually in Entra ID.",
        "fitness": "Daily reconciliation of active accounts against active workers; monthly report of orphaned accounts, with a target of zero.",
    },
    "adr_024": {
        "context": "The legacy packages were heavily modified, so every upgrade became a project. Airline needs such as crew allowances and fuel contracts still need logic the standard products do not hold.",
        "cols": ["Upgrade effort", "Fit to airline needs", "Run cost"],
        "options": [
            ("A. Modify the S/4HANA and SuccessFactors core", "High: every upgrade retests the changes", "Exact", "High", "Rejected"),
            ("B. Standard only, no extensions", "Low", "Gaps worked around by hand", "Low", "Rejected"),
            ("C. Clean core with side-by-side extensions", "Low: the core stays standard", "Good", "Moderate", "Selected"),
        ],
        "decision": "The S/4HANA and SuccessFactors cores stay standard (rq_cleancore). Extensions run on SAP BTP (ac_btp) or the Azure platform and use released SAP APIs, through the integration control plane (ac_intcp) where other airline systems are involved. This follows the standard-patterns principle (p_stdpat).",
        "failure": "If an extension fails, the standard process still runs and the extension's work queues for replay.",
        "fitness": "Automated check of custom code against SAP's released-API list before each upgrade; count of core modifications, with a target of zero.",
    },
}
