# SkyArc Airways: an airline modelled end to end in ArchiMate 3.2

A fictional case study in enterprise architecture. SkyArc Airways is a Class 1 North American and
transatlantic network carrier moving from tickets and PNRs to retail-style offers and orders, under
Canadian, US and EU rules. It is also spinning off its loyalty programme and acquiring another airline.

The architecture is one ArchiMate 3.2 model, built as code, with every view mapped to a phase of the
TOGAF ADM.

**Interactive showcase:** [SkyArc Airways](https://snegi26.github.io/archimate-industry-models/) · [Model file (Open Exchange XML)](model/skyarc-airways-archimate.xml) · [ADR pack (PDF)](docs/skyarc-adr-pack-v6.pdf) · [Validation results](docs/validation.md)

> SkyArc Airways, ArcPoints and Tamarack Air are fictional. All figures are sample values.

## The case in two minutes

| | |
| --- | --- |
| **Problem** | Move from tickets to offers and orders, recover from disruption automatically, use data and AI lawfully, spin off loyalty and absorb an acquired carrier, under three regulatory regimes. |
| **Approach** | One model partitioned into twelve domain segments. Twenty binding architecture decisions (ADRs) link the design to the work packages that fund it. |
| **Outcome** | A traceable path from boardroom drivers to cloud services, a five-plateau roadmap with a derived gap matrix, a EUR 101m investment case for EUR 97m a year in sample benefits, and a cyber risk register traced from threats to controls across IT, OT and aircraft systems. |

## In numbers

595 elements · 1,385 relationships · 28 views · 12 domain segments · 21 ADRs · 11 architecture contracts.
The model passes the Open Group exchange-format schema and the ArchiMate 3.2 relationship rules
([details](docs/validation.md)).

## Selected views

| Outcome value stream | Data & analytics platform |
| --- | --- |
| ![Outcome value stream](docs/views/outcome-vs.png) | ![Data platform](docs/views/data-platform.png) |
| **Acquisition: Day 1 to one order platform** | **Migration roadmap** |
| ![Acquisition](docs/views/acquisition.png) | ![Roadmap](docs/views/roadmap.png) |
| **Capability map with maturity heat map** | **Architecture contracts and change requests** |
| ![Capabilities](docs/views/capabilities.png) | ![Contracts and change](docs/views/change-governance.png) |
| **Cyber risk: threats, risks and controls** | **Cyber and OT security architecture** |
| ![Cyber risk](docs/views/cyber-risk.png) | ![Cyber and OT security](docs/views/cyber-ot.png) |

All 28 views are in [docs/views](docs/views).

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

## Other industries

The exporter, checks and page builder live in [`framework`](framework/README.md), so the same method can be
applied to a new industry. Each one covers selected threads, not the full enterprise.

- [Larkwater Bank](industries/bank/README.md): a fictional Canadian bank covering lending, payments,
  fraud, open banking and security, with services mapped to BIAN service domains. [Interactive page](https://snegi26.github.io/archimate-industry-models/bank/)
- [Valmere Defence Force](industries/defense/README.md): a fictional, unclassified defence force, from mission need to
  fielded capability, with views mapped to NAF v4.1 and DoDAF 2.02. [Interactive page](https://snegi26.github.io/archimate-industry-models/defense/)

[**Three industries compared**](https://snegi26.github.io/archimate-industry-models/compare/) lines up the three models by
TOGAF phase, architecture pattern and decision. It is generated from the published model files by [`compare/`](compare).

## Domain segments

The model is partitioned the way a Class 1 network carrier organises its business units. Each
segment is a Python module in [`src/domains`](src/domains) and a folder in the model file.

Enterprise strategy · Passenger commercial · Cargo · Loyalty · Customer experience · Operations ·
Finance · IT: data & AI · IT: technology & cloud · Safety, security & compliance · Corporate development ·
Enterprise architecture & transformation.

## Open it in Archi

1. Install [Archi](https://www.archimatetool.com/) (free, open source).
2. File > Import > Open Exchange XML Model, and choose `model/skyarc-airways-archimate.xml`.
3. The model tree is organised by layer, then by domain segment. Every view carries its viewpoint,
   ADM phase, stakeholders and concerns as properties.

## Architecture as code

Python is the source of truth; the XML and the showcase page are generated.

    pip install -r requirements.txt
    python tools/rebuild.py      # rebuilds every model and page, including the other industries

Commit the rebuilt files with your change. Every pull request rebuilds all the models, validates them against the
schema and the ArchiMate relationship rules, and fails if the committed files don't match the source
([workflow](.github/workflows/models.yml)).

| Path | What it holds |
| --- | --- |
| `src/domains/` | One module per segment: elements, properties and relationships, each with a stable ID |
| `src/model.py` | Aggregates the segments and checks that no key is defined twice |
| `src/views.py` | Diagram layouts, viewpoints, stakeholders and concerns |
| `src/build_model.py` | Airline settings; calls the shared exporter |
| `framework/` | Shared exporter, checks, page builder and a starter for new industries |
| `industries/` | Models for other industries, built with the framework |
| `compare/` | Builds the page that compares the models; `content.py` holds the patterns and questions |
| `src/adr_pack.py` | Builds the ADR pack from the model |
| `tools/validate.py` | Schema, relationship-rule and diagram checks |
| `tools/rebuild.py` | Rebuilds every model and page in one step |
| `tools/build_site.py` | Copies the industry pages into `docs/`, which GitHub Pages publishes, and rebuilds the comparison |

## Standards used

- ArchiMate 3.2 Specification and the Open Group ArchiMate Model Exchange File Format 3.1
- TOGAF Standard, 10th Edition: ADM phases, architecture partitioning, building blocks, gap analysis,
  architecture contracts and change management
- Industry references modelled as content: IATA NDC, ONE Order and ONE Record; EASA Part-IS; EU AI Act;
  Canada APPR and CCSPA; FinOps FOCUS

## Licence

- Code in `src/`, `tools/`, `framework/` and `compare/`, and the Python modules in `industries/`: [MIT](LICENSE).
- Models, diagrams, ADRs and documentation: [CC BY 4.0](LICENSE-CONTENT). Reuse and adapt them with credit.

SkyArc Airways, ArcPoints, Tamarack Air, Larkwater Bank and Valmere Defence Force are fictional, and all
figures are sample values.
ArchiMate and TOGAF are registered trademarks of The Open Group; this project is not affiliated
with or endorsed by The Open Group, and the licences above grant no rights to those marks.
