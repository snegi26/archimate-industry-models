# Valmere Defence Force: a defence model

A small, fictional defence organisation modelled in ArchiMate 3.2 with the shared [framework](../../framework/README.md).
It starts with one mission need, a relief supply picture that works without a link and can be shared in part with
partner nations. It then adds unit readiness, cyber defence, and security for the operational technology (OT) that runs
field water, power and medical cold storage.

> Valmere, its force and its partners are fictional. Everything here is unclassified and built from public sources.
> Labels, dates and figures are samples.

[Model file](dist/valmere-defence-archimate.xml) · [Interactive page](https://snegi26.github.io/archimate-industry-models/defense/) · [Diagrams](dist/views)

271 elements · 521 relationships · 15 views · 10 segments · 9 decisions · 4 work packages · 4 plateaus, from the 2027
baseline to the third increment in 2030

## Views

Each view names the closest NAF v4.1 viewpoint and DoDAF 2.02 model. The match is by purpose; the views do not claim
conformance to either framework.

| View | TOGAF ADM | NAF v4.1 | DoDAF 2.02 |
| --- | --- | --- | --- |
| Motivation | Preliminary, A | C2 Enterprise Vision | CV-1 |
| Capability map | B | C1 Capability Taxonomy | CV-2 |
| Value stream | B, G | C4 Standard Processes | CV-6 |
| Resupply thread | B, C | L4 Logical Activities | OV-5b |
| Readiness | B, C | L4 Logical Activities | OV-5b |
| Readiness: trust & protection | A, C, D, G | L8 Logical Constraints | None |
| Coalition sharing | B, C | L3 Logical Interactions | OV-2 |
| Security & standards | A, C, G | A8 Architecture Standards | StdV-1 |
| Cyber risks | A, C | None | None |
| Incident response | B, C | L4 Logical Activities | OV-5b |
| OT zones | D | P2 Resource Structure | SV-1 |
| OT safety | A, B | L4 Logical Activities | OV-5b |
| Deployment | D | P2 Resource Structure | SV-1 |
| Roadmap | E, F | Cr Capability Roadmap | PV-2 |
| Decisions | G | None | None |

## How risk is modelled

The cyber and OT views use The Open Group's risk and security overlay (white paper W172), so no new element types are
needed. The `Risk overlay (W172)` property names the role each element plays.

| Role | ArchiMate element | Example |
| --- | --- | --- |
| Threat agent | Business actor | Cyber attacker |
| Threat event | Business event | Records are altered |
| Risk | Assessment | Commanders act on false data |
| Control objective | Goal | Keep relief running through an attack |
| Control measure | Requirement | Detect altered or implausible records |
| Implemented control | Core element | Security monitoring |

Each risk also has a sample likelihood, impact and residual risk. The mapping was read through a
[published review of W172](https://link.springer.com/article/10.1007/s10270-024-01149-1), not the white paper itself.

## Standards, as checked on 26 and 27 December 2026

| Standard | Status used in the model |
| --- | --- |
| [NAF](https://www.nato.int/content/dam/nato/webready/documents/publications-and-reports/NATO-Architecture-Framework-v4-1-en.pdf) | Version 4.1, March 2026. NATO also publishes a [guide to NAF with ArchiMate 3.2](https://www.nato.int/content/dam/nato/webready/documents/publications-and-reports/NATO-Architecture-Framework-ArchiMate-v4-1-en.pdf). |
| [DoDAF](https://dodcio.defense.gov/Library/DoD-Architecture-Framework/dodaf20_models) | Version 2.02. |
| [ITSP.10.033](https://cyber.gc.ca/en/guidance/cyber-security-privacy-risk-management/itsp10033) | In effect 31 March 2026. Replaces ITSG-33 Annex 3A; adapted from NIST SP 800-53 Rev. 5. |
| [NIST SP 800-53](https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final) | Rev. 5, Release 5.2.0 (August 2025). |
| [CMMC](https://www.acq.osd.mil/dpap/dars/classdev/DFARS_RFO/Part-240/2026-O0025_Rev3_TAB_A_Deviation_Memo.pdf) | Phase 2 (third-party certification) suspended since 13 July 2026. Self-assessments against NIST SP 800-171 Rev. 2 may still be required. |
| [CPCSC](https://www.canada.ca/en/public-services-procurement/news/2026/04/canadian-program-for-cyber-security-certification-level-1.html) | Level 1 self-assessment available since April 2026; Level 2 planned for spring 2027. |
| [CAF Force Posture and Readiness directive](https://www.canada.ca/en/department-national-defence/corporate/policies-standards/dm-cds-directives/cds-dm-directive-caf-force-posture-readiness.html) | 2024/2025 edition. Source of the four readiness pillars and the rating bands. |
| [NIST SP 800-61](https://csrc.nist.gov/pubs/sp/800/61/r3/final) | Rev. 3, April 2025. Incident response as a CSF 2.0 profile. |
| [NIST SP 800-160 Vol. 2](https://csrc.nist.gov/publications/detail/sp/800-160/vol-2-rev-1/final) | Rev. 1, December 2021. Cyber resilience. |
| [NIST SP 800-82](https://csrc.nist.gov/pubs/sp/800/82/r3/final) | Rev. 3, September 2023. A Rev. 4 draft was open for comment until 30 November 2026. |
| [ISA/IEC 62443](https://www.isa.org/standards-and-publications/isa-standards/isa-iec-62443-series-of-standards) | Part 3-2 covers zones, conduits and risk assessment. Only the public summary was read. |
| [MITRE ATT&CK](https://attack.mitre.org/resources/versions/) | Version 20.2, October 2026. Technique numbers on the threat events. |

The CMMC and CPCSC rules are changing and SP 800-82 is being revised, so recheck them before reusing this model.

## Build

    python framework/build.py industries/defense --xsd path/to/xsd
    python tools/validate.py industries/defense/dist/valmere-defence-archimate.xml --xsd path/to/xsd --rules path/to/relationships.xml
    node framework/render_views.js industries/defense/dist
