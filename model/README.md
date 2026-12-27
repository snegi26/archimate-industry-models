# SkyArc Airways: an airline modelled end to end

A fictional Class 1 North American and transatlantic network carrier in ArchiMate 3.2, moving from tickets and PNRs
to retail-style offers and orders under Canadian, US and EU rules. It is also spinning off its loyalty programme and
acquiring another airline. Of the [three models in this repository](../README.md), this is the one that covers a full
enterprise.

[Showcase page](https://snegi26.github.io/archimate-industry-models/) · [Model file (Open Exchange XML)](skyarc-airways-archimate.xml) · [Business case](business-case.md) · [View images](../docs/views) · [ADR pack (PDF)](../docs/skyarc-adr-pack-v9.1.pdf)

> SkyArc Airways, ArcPoints and Tamarack Air are fictional. All figures are sample values.

630 elements · 1,479 relationships · 29 views · 13 segments · 24 decisions · 12 work packages · 12 architecture contracts · 5 plateaus

The ADR pack covers all 24 decisions, with the full text of ADR-016 to ADR-024.

## The case in two minutes

| | |
| --- | --- |
| **Problem** | Move from tickets to offers and orders, recover from disruption automatically, use data and AI lawfully, spin off loyalty and absorb an acquired carrier, under three regulatory regimes. |
| **Approach** | One model partitioned into thirteen domain segments. Twenty-four architecture decisions (ADRs) link the design to the work packages that fund it. |
| **Outcome** | A traceable path from boardroom drivers to cloud services, a five-plateau roadmap with a derived gap matrix, a [business case](business-case.md) built from stated assumptions, and a cyber risk register traced from threats to controls across IT, OT and aircraft systems. |

## Selected views

| Outcome value stream | Data & analytics platform |
| --- | --- |
| ![Outcome value stream](../docs/views/outcome-vs.png) | ![Data platform](../docs/views/data-platform.png) |
| **Acquisition: Day 1 to one order platform** | **Migration roadmap** |
| ![Acquisition](../docs/views/acquisition.png) | ![Roadmap](../docs/views/roadmap.png) |
| **Capability map with maturity heat map** | **Architecture contracts and change requests** |
| ![Capabilities](../docs/views/capabilities.png) | ![Contracts and change](../docs/views/change-governance.png) |
| **Cyber risk: threats, risks and controls** | **Cyber and OT security architecture** |
| ![Cyber risk](../docs/views/cyber-risk.png) | ![Cyber and OT security](../docs/views/cyber-ot.png) |
| **ERP and HR: needs, building blocks and vendors** | |
| ![ERP and HR](../docs/views/erp-hr.png) | |

All 29 views are in [docs/views](../docs/views).

## Cyber and OT security

Version 8 adds cyber and operational technology (OT) security using the ArchiMate risk and security overlay:
threat agents and threat events (tagged with MITRE ATT&CK techniques), vulnerabilities, six rated risks,
control objectives, and twelve control measures tagged with their NIST CSF 2.0 function. The OT estate covers
hub baggage and hangar systems in IEC 62443 zones behind an IT/OT DMZ, aircraft onboard networks, electronic
flight bags, the aircraft-ground datalink and signed software loads under ED-202A/DO-326A. ADR-021 records the
zones-and-conduits and assume-breach recovery decision, and WP11 funds it. Ratings and figures are sample values.

## ERP and HR vendors

Version 9 adds finance, procurement and core HR in six layers, so a vendor appears only where it should:

| Layer | In this model |
| --- | --- |
| Capability (the need) | Record to report, procure to pay, hire to retire |
| Architecture building block | ERP (finance and procurement); core HR (HCM) |
| Solution building block (specializes the ABB) | SAP S/4HANA Cloud Private Edition; SAP SuccessFactors Employee Central; SAP BTP for extensions |
| Vendor and contract | SAP, one subscription with service level, data location, audit rights and exit terms |
| Hosting | SAP-managed private cloud and SuccessFactors tenant in Canadian data centres, outside the Azure boundary |
| Integration | Joiner, mover and leaver events to Entra ID; crew master data; cost centres; revenue journals; maintenance costs; finance data to the lakehouse |

ADR-022 chooses one SAP suite over best of breed, ADR-023 makes core HR the worker system of record, and
ADR-024 keeps a clean core with side-by-side extensions. WP12 funds the move and retires the legacy packages.

## Views by TOGAF ADM phase

| Phase | Views |
| --- | --- |
| Preliminary and A: Architecture Vision | Motivation, outcome value stream, cyber risk, compliance, loyalty spin-off, acquisition |
| B: Business Architecture | Organisation, capability map, value streams, booking, disruption, touchpoints, ecosystem, cyber and OT security, ERP and HR |
| C: Information Systems Architecture | Applications, data governance, data platform, AI solutions, ERP and HR |
| D: Technology Architecture | Locations, technology and physical, cloud platform, cyber and OT security, ERP and HR |
| E and F: Opportunities, Solutions and Migration Planning | Roadmap, programme trace, solution delivery, ERP and HR |
| G and H: Implementation Governance and Change Management | Architecture governance, decision register, contracts and change requests |

## Domain segments

The model is partitioned the way a Class 1 network carrier organises its business units. Each
segment is a Python module in [`src/domains`](../src/domains) and a folder in the model file.

Enterprise strategy · Passenger commercial · Cargo · Loyalty · Customer experience · Operations ·
Finance · People · IT: data & AI · IT: technology & cloud · Safety, security & compliance · Corporate development ·
Enterprise architecture & transformation.

## Industry references

Modelled as content: IATA NDC, ONE Order and ONE Record; EASA Part-IS; EU AI Act; Canada APPR and CCSPA; FinOps FOCUS.
The cyber and OT views use NIST CSF 2.0, IEC 62443, MITRE ATT&CK and ED-202A/DO-326A.

## Build

    pip install -r requirements.txt
    python tools/rebuild.py

`src/adr_pack.py` builds the ADR pack and is run separately. See the [main README](../README.md#architecture-as-code)
for the source layout and checks.
