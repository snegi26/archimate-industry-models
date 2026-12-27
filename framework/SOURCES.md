# Sources for the business case figures

The published figures that the assumptions were checked against. [BENCHMARKS.md](BENCHMARKS.md) gives the comparison and the
verdicts. The model inputs themselves are sample assumptions and not taken from these sources.

## How to update

1. Open the link, then change the value, the date of the figure and the date it was checked in the row below.
2. If the verdict changes, edit the matching row in `BENCHMARKS.md`.
3. If the input should change, edit it in the file named under "Used by" and run `python3 tools/rebuild.py`.
4. Rebuild the ADR pack PDF if an airline figure changed (`src/adr_pack.py`).

"Not recorded" means that the date of the figure was not noted when it was checked.

## Shared settings

| Benchmark | Value | Source | Date of figure | Checked | Used by |
| --- | --- | --- | --- | --- | --- |
| Exchange rates | USD 1.44, EUR 1.55, AUD 0.94, GBP 1.86 in CAD | [National Bank of Canada, Forex](https://www.nbc.ca/content/dam/bnc/taux-analyses/analyse-eco/mensuel/forex.pdf) | Dec 2026 | 2026-12-27 | All conversions in BENCHMARKS.md |
| Public-sector discount rate | 7% real, tested at 4% and 10%, 2027 to 2036 | [Canada Gazette, Consumer-Driven Banking Regulations impact statement](https://gazette.gc.ca/rp-pr/p1/2026/2026-06-27/html/reg3-eng.html) | 27 Jun 2026 | 2026-12-27 | [shared settings](archikit/business_case.py): `DISCOUNT_RATE`, `HIGHER_RATE`; [bank](../industries/bank/business_case.py): WP7 cost |
| Cost of capital by industry (US) | Airlines 6.72%, banks 4.98%, market 6.96% | [Damodaran, NYU Stern](https://pages.stern.nyu.edu/~adamodar/New_Home_Page/datafile/wacc.html) | Jan 2026 | 2026-12-27 | [shared settings](archikit/business_case.py): `DISCOUNT_RATE` |
| Canadian contractor rates | CAD 100 to 200 an hour | [Systems Skills rate guide](https://www.systemskills.ca/blogs/it-contractor-rates-in-canada/) | 2026 | 2026-12-27 | [shared settings](archikit/business_case.py): `PARTNER_MONTH` |
| Consulting firm ceiling rates (US federal) | USD 211 to 231 an hour for two large firms | [HyperResearch rate guide (secondary)](https://hyperresearch.ai/guides/it-consulting-rates) | Not recorded | 2026-12-27 | [shared settings](archikit/business_case.py): `PARTNER_MONTH` |
| Software developer pay in Canada | CAD 48.08 an hour median, 76.92 high | [Government of Canada Job Bank](https://www.jobbank.gc.ca/marketreport/wages-occupation/22548/ca) | Not recorded | 2026-12-27 | [shared settings](archikit/business_case.py): `STAFF_MONTH` |
| Large IT project results | 45% over budget, 56% less value than predicted | [McKinsey and University of Oxford](https://www.mckinsey.com/capabilities/tech-and-ai/our-insights/delivering-large-scale-it-projects-on-time-on-budget-and-on-value) | 2012 | 2026-12-27 | [shared settings](archikit/business_case.py): `STRESS_COST`, `STRESS_BENEFIT`, `COST_RANGE` |

## Airline

| Benchmark | Value | Source | Date of figure | Checked | Used by |
| --- | --- | --- | --- | --- | --- |
| Air Canada scale | CAD 22.37bn revenue, 45.3m passengers, 37,000 employees, 353 aircraft | [Air Canada 2025 results](https://content.presspage.com/uploads/3167/1f3a4e4a-a733-486f-aef4-e0a72f832b6e/q42025aircanadanewsrelease-english.pdf) | 2025 full year | 2026-12-27 | [airline](../src/business_case.py): employees and revenue in `FACTS` |
| Alaska Air Group scale | USD 14.2bn revenue, about 58m passengers, 35,951 employees | [Alaska Air Group annual report](https://news.alaskaair.com/wp-content/uploads/2026/03/2025-Annual-Report.pdf) | 2025 full year | 2026-12-27 | [airline](../src/business_case.py): employees and revenue in `FACTS` |
| Airline IT spend | 3.6% of revenue | [SITA Air Transport IT Insights](https://www.sita.aero/resources/surveys-reports/air-transport-it-insights-2025/airlines/) | 2025 | 2026-12-27 | [airline](../src/business_case.py): size and pace of the programme |
| Extras per passenger | USD 61.38 at Air Canada, including loyalty income | [BNN Bloomberg](https://www.bnnbloomberg.ca/business/2026/12/18/fee-revenues-hit-record-levels-at-air-canada-report-finds/) | 18 Dec 2026 | 2026-12-27 | [airline](../src/business_case.py): WP1 extras |
| Continuous pricing gain | 1% to 2% of revenue | [IATA, Creating Value in Airline Retailing](https://www.iata.org/contentassets/0688c780d9ad4a4fadb461b479d64e0d/creating-value-in-airline-retailing_final.pdf) | Not recorded | 2026-12-27 | [airline](../src/business_case.py): WP8 pricing |
| Cost of a delay minute | USD 98.41 | [Airlines for America](https://airlines.org/dataset/u-s-passenger-carrier-delay-costs/) | 2025 | 2026-12-27 | [airline](../src/business_case.py): WP8 delay minutes |
| Older-channel ticket surcharge | EUR 19 to 23 | [Tripgic, on Lufthansa Group (secondary)](https://www.tripgic.com/ndc/lufthansa-group.html) | 2026 | 2026-12-27 | [airline](../src/business_case.py): WP1 distribution |
| Airline suite fee per passenger | EUR 2,345.9m over 2,248.6m passengers, about EUR 1.04 (our division) | [Amadeus 2025 management review](https://amadeus.com/content/dam/amadeus/corporate/documents/en/investors/2025/financial-results/quarterly-results/q4-2025/2025-amadeus-management-review.pdf) | 2025 full year | 2026-12-27 | [airline](../src/business_case.py): WP4 ticketing fee |
| Cost of a service call | USD 7 to 16 | [My AskAI (vendor)](https://myaskai.com/blog/support-cost-per-contact-benchmark) | Not recorded | 2026-12-27 | [airline](../src/business_case.py): `CONTACT_COST`; [bank](../industries/bank/business_case.py): CAD 9 a call |
| Airline chats resolved by AI | Up to 31% on one channel | [Travel Agent Central](https://www.travelagentcentral.com/transportation/ai-now-resolves-nearly-one-three-airline-customer-conversations-facebook) | Not recorded | 2026-12-27 | [airline](../src/business_case.py): WP5 AI agent |
| Flights cancelled (US) | 1.5% | [Business Travel News, from US DOT](https://www.businesstravelnews.com/transportation/air/dot-december-full-year-cancellation-rate-elevated) | 2025 full year | 2026-12-27 | [airline](../src/business_case.py): `DISRUPTED` |
| Hotel and meal cost of a disruption | CAD 152.15 a night, CAD 17 a meal (2022 dollars) | [Canada Gazette, air passenger protection impact statement](https://gazette.gc.ca/rp-pr/p1/2024/2024-12-21/html/reg1-eng.html) | 21 Dec 2024 | 2026-12-27 | [airline](../src/business_case.py): WP3 cost avoided |
| Compensation a passenger | CAD 400, 700 or 1,000 from a large airline | [Air Passenger Protection Regulations, section 19](https://laws-lois.justice.gc.ca/eng/regulations/SOR-2019-150/section-19.html) | In force | 2026-12-27 | [airline](../src/business_case.py): WP8 claims |
| Airline merger synergies | At least USD 235m a year | [Alaska Airlines, on Hawaiian](https://news.alaskaair.com/newsroom/alaska-airlines-and-hawaiian-airlines-to-combine-expanding-benefits-and-choice-for-travelers-throughout-hawaii-and-the-west-coast/) | Dec 2023 | 2026-12-27 | [airline](../src/business_case.py): WP10 benefits |
| Airline merger integration cost | KRW 0.9 to 1.0 trillion, against KRW 300bn a year | [The Korea Herald, on Korean Air and Asiana](https://www.koreaherald.com/article/10782304) | Jun 2026 | 2026-12-27 | [airline](../src/business_case.py): WP10 cost |
| Cost of a major outage | USD 500m over five days | [NPR, on Delta](https://www.npr.org/2024/07/31/nx-s1-5058652/delta-crowdstrike-outage-500-million-dollars) | 31 Jul 2024 | 2026-12-27 | [airline](../src/business_case.py): WP11 major outage |

## Bank

| Benchmark | Value | Source | Date of figure | Checked | Used by |
| --- | --- | --- | --- | --- | --- |
| Cyber incident chance and loss | 6.8% of financial firms a year. Loss at USD 1bn to 10bn revenue: median USD 1.8m, 95th percentile USD 61.8m | [Cyentia Institute, IRIS 2025](https://www.cyentia.com/wp-content/uploads/2026/03/IRIS-2025.pdf) | 2025 | 2026-12-27 | [bank](../industries/bank/business_case.py): WP8 major incident; [airline](../src/business_case.py): WP11 |
| Bank technology spend | 6% to 12% of revenue | [AlixPartners](https://www.alixpartners.com/insights/102kd1r/how-much-should-retail-banks-spend-on-digital-and-ai-how-much-is-enough/) | Not recorded | 2026-12-27 | [bank](../industries/bank/business_case.py): size of the programme |
| Instalment loans in Canada | CAD 18,302 average balance, CAD 20,394 new, 2.62% of accounts 60 days late | [TransUnion Canada](https://www.transunion.ca/content/dam/transunion/ca/business/collateral/report/canada-q4-25-ciir-report.pdf) | Q4 2025 | 2026-12-27 | [bank](../industries/bank/business_case.py): loan size and loss, WP2 and WP3 |
| UK payment fraud | GBP 1.28bn in total | [UK Finance](https://www.ukfinance.org.uk/news-and-insight/press-release/fraud-report-2026-press-release) | 2025 full year | 2026-12-27 | [bank](../industries/bank/business_case.py): WP6 fraud losses |
| Core banking integration cost | Can exceed USD 50m for a medium-size bank | [McKinsey](https://www.mckinsey.com/industries/financial-services/our-insights/banking-matters/core-systems-strategy-for-banks) | Not recorded | 2026-12-27 | [bank](../industries/bank/business_case.py): WP3 cost |

## Finance and HR systems

| Benchmark | Value | Source | Date of figure | Checked | Used by |
| --- | --- | --- | --- | --- | --- |
| Federal HR and pay system | CAD 4.2bn preliminary, about 430,000 people | [Auditor General of Canada](https://www.canada.ca/content/dam/oag-bvg/audit-reports/documents/ag-202603-modernizing-pay-system.pdf) | Mar 2026 | 2026-12-27 | [defense](../industries/defense/business_case.py): WP5 cost; [airline](../src/business_case.py): WP12; [bank](../industries/bank/business_case.py): WP9, WP10 |
| Australian defence ERP | AUD 3.5bn, about 80,000 users | [The Canberra Times](https://www.canberratimes.com.au/story/8762823/defence-erp-overhaul-blows-out-to-35b-in-latest-it-bungle/) | Not recorded | 2026-12-27 | [defense](../industries/defense/business_case.py): WP5 cost |

## Architecture practice

| Benchmark | Value | Source | Date of figure | Checked | Used by |
| --- | --- | --- | --- | --- | --- |
| Price of one architecture repository | USD 26,669 to 114,859 a year, median 58,456, from six purchases | [Vendr, LeanIX](https://www.vendr.com/marketplace/leanix) | Not recorded | 2026-12-27 | [airline](../src/business_case.py): WP13; [bank](../industries/bank/business_case.py): WP11; [defense](../industries/defense/business_case.py): WP6 |
| Architecture tool cost by company size | USD 50,000 to 200,000 a year with 200 to 500 applications | [Ardoq (vendor)](https://www.ardoq.com/blog/enterprise-architecture-cost-in-2025) | 2022 to 2024 | 2026-12-27 | Same three packages |
| Maturity scale | Nine characteristics, levels 0 to 5 | [The Open Group, architecture maturity models](https://pubs.opengroup.org/togaf-standard/architecture-maturity-models) | Current edition | 2026-12-27 | [Maturity method](archikit/maturity.py) |
| Duty to measure security maturity | Part-IS, IS.I.OR.260(a) | [EUR-Lex, Regulation (EU) 2023/203](https://eur-lex.europa.eu/eli/reg_impl/2023/203/oj/eng) | In force | 2026-12-27 | [airline](../src/maturity.py): IT security at level 5 |
| Architecture framework and risk indicators | Guideline B-13, sections 1.2.1, 1.3.1 and 2.1 | [OSFI](https://www.osfi-bsif.gc.ca/en/guidance/guidance-library/technology-cyber-risk-management) | In effect since 1 Jan 2024 | 2026-12-27 | [bank](../industries/bank/maturity.py): IT security at level 5 |

## Without a public source

The inputs that rest on judgement are listed in [BENCHMARKS.md](BENCHMARKS.md#no-good-public-benchmark). Add a row here when a
source is found.
