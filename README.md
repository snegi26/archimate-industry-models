# ArchiMate industry models: an airline, a bank and a defence force

Three fictional enterprise architectures in ArchiMate 3.2, built as code with one shared toolchain. Each one traces
business drivers through capabilities, applications and technology to a funded roadmap, and maps its views to the phases
of the TOGAF ADM.

| | [SkyArc Airways](model/README.md) | [Larkwater Bank](industries/bank/README.md) | [Valmere Defence Force](industries/defense/README.md) |
| --- | --- | --- | --- |
| **What it is** | A North American and transatlantic network airline | A Canadian bank | A small, unclassified defence force |
| **The change** | From tickets to offers and orders, with a loyalty spin-off and an acquisition | Same-day loans, instant payments and open banking | A relief supply picture that works offline and is shared in part with partner nations |
| **Scope** | Full enterprise | Lending, payments, fraud, open banking, cyber security, finance and HR | Supply, unit readiness, coalition sharing, cyber defence, OT security, and vendor-neutral ERP and HR |
| **Industry references** | IATA NDC, ONE Order and ONE Record; EASA Part-IS | BIAN, OSFI guidelines, FAPI 2.0, Real-Time Rail | NAF v4.1, DoDAF 2.02, ITSP.10.033, NIST SP 800-82 |
| **Elements** | 661 | 495 | 352 |
| **Relationships** | 1,573 | 871 | 688 |
| **Views** | 31 | 40 | 21 |
| **Decisions (ADRs)** | 24 | 19 | 13 |
| **Work packages** | 13 | 11 | 6 |
| **Architecture maturity** | Level 2 to 4 by 2030 | Level 2 to 4 by 2029 | Level 1 to 3 by 2031 |
| **Explore** | [Interactive page](https://snegi26.github.io/archimate-industry-models/) | [Interactive page](https://snegi26.github.io/archimate-industry-models/bank/) | [Interactive page](https://snegi26.github.io/archimate-industry-models/defense/) |
| **Model file** | [Open Exchange XML](model/skyarc-airways-archimate.xml) | [Open Exchange XML](industries/bank/dist/larkwater-bank-archimate.xml) | [Open Exchange XML](industries/defense/dist/valmere-defence-archimate.xml) |
| **Business case** | [Report](model/business-case.md) | [Report](industries/bank/dist/business-case.md) | [Report](industries/defense/dist/business-case.md) |

[**Three industries compared**](https://snegi26.github.io/archimate-industry-models/compare/) lines up the models by TOGAF phase, architecture
pattern, finance and HR vendor choice, and decision.

All three pass the Open Group exchange-format schema and the ArchiMate 3.2 relationship rules
([validation results](docs/validation.md)).

Every investment figure is in Canadian dollars and built from stated assumptions, with a range, a net present value and a
break-even point ([method](framework/BUSINESS-CASE.md), [comparison with published
benchmarks](framework/BENCHMARKS.md), [sources](framework/SOURCES.md)).

Each model also scores its own architecture practice on nine characteristics, with a funded roadmap and a reason for where it
stops ([method, and why the targets differ](framework/MATURITY.md)).

> All three organisations are fictional, and all figures are sample values.

## Selected views

### SkyArc Airways

| Outcome value stream | Cyber and OT security architecture |
| --- | --- |
| ![Outcome value stream](docs/views/outcome-vs.png) | ![Cyber and OT security](docs/views/cyber-ot.png) |

### Larkwater Bank

| Payment journey, layer by layer | Threat, requirement, control, and what it protects |
| --- | --- |
| ![Payment journey](industries/bank/dist/views/payment-journey.png) | ![Threats and controls](industries/bank/dist/views/threats.png) |

### Valmere Defence Force

| Which units can go, and what to fix first | Water, power and cold storage, kept apart from the site network |
| --- | --- |
| ![Unit readiness](industries/defense/dist/views/readiness.png) | ![OT zones](industries/defense/dist/views/ot-zones.png) |

All images: [airline](docs/views) · [bank](industries/bank/dist/views) · [defence](industries/defense/dist/views)

## Open a model in Archi

1. Install [Archi](https://www.archimatetool.com/) (free, open source).
2. File > Import > Open Exchange XML Model, and choose one of the model files linked above.
3. The model tree is organised by layer, then by segment. Every view carries its viewpoint, ADM phase, stakeholders
   and concerns as properties.

## Architecture as code

Python is the source of truth; the XML and the showcase page are generated.

    pip install -r requirements.txt
    python tools/rebuild.py      # rebuilds every model and page

Commit the rebuilt files with your change. Every pull request rebuilds all the models, validates them against the
schema and the ArchiMate relationship rules, and fails if the committed files don't match the source
([workflow](.github/workflows/models.yml)).

| Path | What it holds |
| --- | --- |
| `src/domains/` | Airline: one module per segment, holding elements, properties and relationships with stable IDs |
| `src/model.py` | Airline: aggregates the segments and checks that no key is defined twice |
| `src/views.py` | Airline: diagram layouts, viewpoints, stakeholders and concerns |
| `src/build_model.py` | Airline: settings and the call to the shared exporter |
| `framework/` | Shared exporter, checks, page builder and a starter for new industries |
| `industries/bank/`, `industries/defense/` | Bank and defence: settings, segments, views and built output (`dist/`) |
| `compare/` | Builds the page that compares the models; `content.py` holds the patterns, vendor trade-off and questions |
| `src/business_case.py`, `industries/*/business_case.py` | The assumptions behind every investment figure |
| `src/maturity.py`, `industries/*/maturity.py` | The architecture maturity levels, with evidence and reasons |
| `src/adr_pack.py` | Airline: builds the ADR pack from the model |
| `tools/validate.py` | Schema, relationship-rule and diagram checks |
| `tools/rebuild.py` | Rebuilds every model and page in one step |
| `tools/build_site.py` | Copies the industry pages into `docs/`, which GitHub Pages publishes, and rebuilds the comparison |

The view images and the airline's ADR pack are not part of the rebuild or the checks. Redraw the bank and defence images with
`framework/render_views.js`.

To model another industry, copy the starter and follow the [framework guide](framework/README.md).

## Standards used

- ArchiMate 3.2 Specification and the Open Group ArchiMate Model Exchange File Format 3.1
- TOGAF Standard, 10th Edition: ADM phases, building blocks, gap analysis and architecture decisions in every model;
  architecture contracts and change management in the airline model

Each model's README lists its industry references. The bank and defence READMEs also say what was checked, when, and what
was not read.

## Licence

- Code in `src/`, `tools/`, `framework/` and `compare/`, and the Python modules in `industries/`: [MIT](LICENSE).
- Models, diagrams, ADRs and documentation: [CC BY 4.0](LICENSE-CONTENT). Reuse and adapt them with credit.

SkyArc Airways, ArcPoints, Tamarack Air, Larkwater Bank and Valmere Defence Force are fictional, and all
figures are sample values.
ArchiMate and TOGAF are registered trademarks of The Open Group; this project is not affiliated
with or endorsed by The Open Group, and the licences above grant no rights to those marks.
