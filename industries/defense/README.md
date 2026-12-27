# Valmere Defence Force: a defence first slice

A small, fictional defence organisation modelled in ArchiMate 3.2 with the shared [framework](../../framework/README.md).
It follows one mission need from driver to technology: a relief supply picture that works without a link and can be
shared in part with partner nations.

> Valmere, its force and its partners are fictional. Everything here is unclassified and built from public sources.
> Labels, dates and figures are samples.

[Model file](dist/valmere-defence-archimate.xml) · [Interactive page](https://snegi26.github.io/skyarc-archimate-airline/defense/) · [Diagrams](dist/views)

## Views

Each view names the closest NAF v4.1 viewpoint and DoDAF 2.02 model. The match is by purpose; the views do not claim
conformance to either framework.

| View | TOGAF ADM | NAF v4.1 | DoDAF 2.02 |
| --- | --- | --- | --- |
| Motivation | Preliminary, A | C2 Enterprise Vision | CV-1 |
| Capability map | B | C1 Capability Taxonomy | CV-2 |
| Value stream | B, G | C4 Standard Processes | CV-6 |
| Resupply thread | B, C | L4 Logical Activities | OV-5b |
| Coalition sharing | B, C | L3 Logical Interactions | OV-2 |
| Security & standards | A, C, G | A8 Architecture Standards | StdV-1 |
| Deployment | D | P2 Resource Structure | SV-1 |
| Roadmap | E, F | Cr Capability Roadmap | PV-2 |
| Decisions | G | None | None |

## Standards, as checked on 26 December 2026

| Standard | Status used in the model |
| --- | --- |
| [NAF](https://www.nato.int/content/dam/nato/webready/documents/publications-and-reports/NATO-Architecture-Framework-v4-1-en.pdf) | Version 4.1, March 2026. NATO also publishes a [guide to NAF with ArchiMate 3.2](https://www.nato.int/content/dam/nato/webready/documents/publications-and-reports/NATO-Architecture-Framework-ArchiMate-v4-1-en.pdf). |
| [DoDAF](https://dodcio.defense.gov/Library/DoD-Architecture-Framework/dodaf20_models) | Version 2.02. |
| [ITSP.10.033](https://cyber.gc.ca/en/guidance/cyber-security-privacy-risk-management/itsp10033) | In effect 31 March 2026. Replaces ITSG-33 Annex 3A; adapted from NIST SP 800-53 Rev. 5. |
| [NIST SP 800-53](https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final) | Rev. 5, Release 5.2.0 (August 2025). |
| [CMMC](https://www.acq.osd.mil/dpap/dars/classdev/DFARS_RFO/Part-240/2026-O0025_Rev3_TAB_A_Deviation_Memo.pdf) | Phase 2 (third-party certification) suspended since 13 July 2026. Self-assessments against NIST SP 800-171 Rev. 2 may still be required. |
| [CPCSC](https://www.canada.ca/en/public-services-procurement/news/2026/04/canadian-program-for-cyber-security-certification-level-1.html) | Level 1 self-assessment available since April 2026; Level 2 planned for spring 2027. |

The CMMC and CPCSC rules are changing, so recheck them before reusing this model.

## Build

    python framework/build.py industries/defense --xsd path/to/xsd
    python tools/validate.py industries/defense/dist/valmere-defence-archimate.xml --xsd path/to/xsd --rules path/to/relationships.xml
    node framework/render_views.js industries/defense/dist
