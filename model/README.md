# SkyArc Airways: an airline modelled end to end

A fictional Class 1 North American and transatlantic network carrier in ArchiMate 3.2, moving from tickets and PNRs
to retail-style offers and orders under Canadian, US and EU rules. It is also spinning off its loyalty programme and
acquiring another airline. Of the [three models in this repository](../README.md), this is the one that covers a full
enterprise.

[Showcase page](https://snegi26.github.io/archimate-industry-models/) · [Model file (Open Exchange XML)](skyarc-airways-archimate.xml) · [View images](../docs/views) · [ADR pack (PDF)](../docs/skyarc-adr-pack-v6.pdf)

> SkyArc Airways, ArcPoints and Tamarack Air are fictional. All figures are sample values.

595 elements · 1,385 relationships · 28 views · 12 segments · 21 decisions · 11 work packages · 11 architecture contracts · 5 plateaus

The ADR pack covers ADR-001 to ADR-020. ADR-021, on cyber and OT security, is in the model and on the showcase page.

## The case in two minutes

| | |
| --- | --- |
| **Problem** | Move from tickets to offers and orders, recover from disruption automatically, use data and AI lawfully, spin off loyalty and absorb an acquired carrier, under three regulatory regimes. |
| **Approach** | One model partitioned into twelve domain segments. Twenty-one architecture decisions (ADRs) link the design to the work packages that fund it. |
| **Outcome** | A traceable path from boardroom drivers to cloud services, a five-plateau roadmap with a derived gap matrix, a EUR 101m investment case for EUR 97m a year in sample benefits, and a cyber risk register traced from threats to controls across IT, OT and aircraft systems. |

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

All 28 views are in [docs/views](../docs/views).

## Cyber and OT security

Version 8 adds cyber and operational technology (OT) security using the ArchiMate risk and security overlay:
threat agents and threat events (tagged with MITRE ATT&CK techniques), vulnerabilities, six rated risks,
control objectives, and twelve control measures tagged with their NIST CSF 2.0 function. The OT estate covers
hub baggage and hangar systems in IEC 62443 zones behind an IT/OT DMZ, aircraft onboard networks, electronic
flight bags, the aircraft-ground datalink and signed software loads under ED-202A/DO-326A. ADR-021 records the
zones-and-conduits and assume-breach recovery decision, and WP11 funds it. Ratings and figures are sample values.

## Views by TOGAF ADM phase

| Phase | Views |
| --- | --- |
| Preliminary and A: Architecture Vision | Motivation, outcome value stream, cyber risk, compliance, loyalty spin-off, acquisition |
| B: Business Architecture | Organisation, capability map, value streams, booking, disruption, touchpoints, ecosystem, cyber and OT security |
| C: Information Systems Architecture | Applications, data governance, data platform, AI solutions |
| D: Technology Architecture | Locations, technology and physical, cloud platform, cyber and OT security |
| E and F: Opportunities, Solutions and Migration Planning | Roadmap, programme trace, solution delivery |
| G and H: Implementation Governance and Change Management | Architecture governance, decision register, contracts and change requests |

## Domain segments

The model is partitioned the way a Class 1 network carrier organises its business units. Each
segment is a Python module in [`src/domains`](../src/domains) and a folder in the model file.

Enterprise strategy · Passenger commercial · Cargo · Loyalty · Customer experience · Operations ·
Finance · IT: data & AI · IT: technology & cloud · Safety, security & compliance · Corporate development ·
Enterprise architecture & transformation.

## Industry references

Modelled as content: IATA NDC, ONE Order and ONE Record; EASA Part-IS; EU AI Act; Canada APPR and CCSPA; FinOps FOCUS.
The cyber and OT views use NIST CSF 2.0, IEC 62443, MITRE ATT&CK and ED-202A/DO-326A.

## Build

    pip install -r requirements.txt
    python tools/rebuild.py

`src/adr_pack.py` builds the ADR pack and is run separately. See the [main README](../README.md#architecture-as-code)
for the source layout and checks.
