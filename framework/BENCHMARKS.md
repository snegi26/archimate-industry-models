# How the business case figures compare with published benchmarks

Checked on 27 December 2026. The organisations are fictional, so a benchmark can only show that an input is plausible, not
that it is right. Foreign amounts use the rates of 10 December 2026: USD 1 = CAD 1.44, EUR 1 = CAD 1.55, AUD 1 = CAD 0.94,
GBP 1 = CAD 1.86 ([National Bank](https://www.nbc.ca/content/dam/bnc/taux-analyses/analyse-eco/mensuel/forex.pdf)).

Every source, with its date and the inputs it supports, is listed in [SOURCES.md](SOURCES.md). Update that list first when a
figure changes.

Verdicts: **holds** (inside the published range), **careful** (less favourable to the case than the benchmark), **optimistic**
(more favourable than the benchmark, left as it is and flagged), **corrected** (was out of range, now changed).

## Corrected

| Input | Was | Now | Benchmark |
| --- | --- | --- | --- |
| Airline WP11, a major outage | 10% a year × CAD 80m | 10% a year × CAD 35m | Delta lost [USD 500m over five days](https://www.npr.org/2024/07/31/nx-s1-5058652/delta-crowdstrike-outage-500-million-dollars) in 2024, about 60% of five days' revenue. The same share at SkyArc is about CAD 35m |
| Bank WP8, a major incident | 6% a year × CAD 90m | 7% a year × CAD 25m | [Cyentia IRIS 2025](https://www.cyentia.com/wp-content/uploads/2026/03/IRIS-2025.pdf): 6.8% of financial firms a year have a significant incident. For revenue of USD 1bn to 10bn the median loss is USD 1.8m and one in twenty exceeds USD 61.8m. Our estimate of the average from those two points is about CAD 26m |
| Airline employees | 14,000 | 8,000 | [Air Canada](https://content.presspage.com/uploads/3167/1f3a4e4a-a733-486f-aef4-e0a72f832b6e/q42025aircanadanewsrelease-english.pdf) carries about 1,220 passengers per employee and [Alaska Air Group](https://news.alaskaair.com/wp-content/uploads/2026/03/2025-Annual-Report.pdf) about 1,600. SkyArc had 860 and now has 1,500 |

The two loss inputs paired the chance of any serious incident with the size of a very rare one, which counted the risk about
two to three times too high.

## Shared settings

| Input | Ours | Benchmark | Verdict |
| --- | --- | --- | --- |
| Discount rate and window | 7% real, 10% as a test, 2027 to 2036 | A 2026 federal [impact statement](https://gazette.gc.ca/rp-pr/p1/2026/2026-06-27/html/reg3-eng.html) uses 7%, tests 4% and 10%, and covers the same years. US [cost of capital](https://pages.stern.nyu.edu/~adamodar/New_Home_Page/datafile/wacc.html): 6.7% for airlines, 5.0% for banks | Holds |
| Partner rate | CAD 200 an hour | Canadian [contractors](https://www.systemskills.ca/blogs/it-contractor-rates-in-canada/) CAD 100 to 200. US federal [ceiling rates](https://hyperresearch.ai/guides/it-consulting-rates) of large firms are about CAD 300 to 330 | Holds for a mixed team, optimistic for a team from a large firm only |
| Own staff | CAD 130,000 salary plus 30% | Software developers earn CAD 48 an hour at the median and CAD 77 at the high end, about CAD 100,000 to 160,000 a year ([Job Bank](https://www.jobbank.gc.ca/marketreport/wages-occupation/22548/ca)) | Holds |
| Cost overrun | 15% to 25% contingency, and 30% more in the cautious case | Large IT projects run [45% over budget](https://www.mckinsey.com/capabilities/tech-and-ai/our-insights/delivering-large-scale-it-projects-on-time-on-budget-and-on-value) on average | Holds: together they add 50% to 63% |
| Benefit shortfall | Cautious benefits are 27% to 36% lower | The same study found 56% less value than predicted | Optimistic. Each report now has a stress test with 45% more cost and 56% less benefit |

## Airline

| Input | Ours | Benchmark | Verdict |
| --- | --- | --- | --- |
| Revenue per passenger | CAD 350 | Air Canada about CAD 494, Alaska about CAD 350 (same reports as above) | Holds |
| Size of the programme | CAD 94m in 2028, or 2.2% of revenue | Airlines spend [3.6% of revenue](https://www.sita.aero/resources/surveys-reports/air-transport-it-insights-2025/airlines/) on all their IT | Holds, on the high side. It was CAD 127m, or 3.0%, before WP7, WP8 and WP12 were spread to 2030. Most of what is left in 2028 follows deal and contract dates |
| Extras sold | CAD 40 a passenger | Air Canada about [CAD 88](https://www.bnnbloomberg.ca/business/2026/12/18/fee-revenues-hit-record-levels-at-air-canada-report-finds/), including loyalty income | Careful |
| Continuous pricing | 0.6% more revenue | [1% to 2%](https://www.iata.org/contentassets/0688c780d9ad4a4fadb461b479d64e0d/creating-value-in-airline-retailing_final.pdf) in studies quoted by IATA | Careful |
| Delay minute | CAD 90 | [USD 98](https://airlines.org/dataset/u-s-passenger-carrier-delay-costs/), about CAD 142, of which part cannot be avoided | Careful |
| Distribution saving | CAD 12 a booking | Lufthansa charges [EUR 19 to 23](https://www.tripgic.com/ndc/lufthansa-group.html) for a ticket through the older channel (secondary source) | Careful |
| Booking-system fee | CAD 0.45 a passenger for ticketing | Amadeus earns about EUR 1.04 a passenger for its whole airline suite, worked out from its [2025 results](https://amadeus.com/content/dam/amadeus/corporate/documents/en/investors/2025/financial-results/quarterly-results/q4-2025/2025-amadeus-management-review.pdf) | Holds, at under a third of the suite |
| Service contact | CAD 11 | [USD 7 to 16](https://myaskai.com/blog/support-cost-per-contact-benchmark) for a call (vendor source) | Holds |
| Enquiries resolved by AI | 25%, range 15% to 40% | [Up to 31%](https://www.travelagentcentral.com/transportation/ai-now-resolves-nearly-one-three-airline-customer-conversations-facebook) of airline chats on one channel | Holds. The favourable 40% is above it |
| Disrupted passengers | 3% | US airlines cancelled [1.5% of flights](https://www.businesstravelnews.com/transportation/air/dot-december-full-year-cancellation-rate-elevated) in 2025. Missed connections and long delays come on top | Plausible, no direct benchmark |
| Cost of a disrupted passenger | CAD 160 | Federal [estimates](https://gazette.gc.ca/rp-pr/p1/2024/2024-12-21/html/reg1-eng.html) are CAD 152 for a hotel night and CAD 17 for a meal, before compensation | Holds |
| Claim rejected with evidence | CAD 450 | The [rules](https://laws-lois.justice.gc.ca/eng/regulations/SOR-2019-150/section-19.html) set CAD 400, 700 or 1,000 for a large airline | Holds |
| Tamarack synergies | CAD 28m a year | Alaska and Hawaiian announced at least [USD 235m](https://news.alaskaair.com/newsroom/alaska-airlines-and-hawaiian-airlines-to-combine-expanding-benefits-and-choice-for-travelers-throughout-hawaii-and-the-west-coast/), roughly 9% of Hawaiian's revenue. Ours is about 3% to 4% of what Tamarack would earn at SkyArc's fares | Careful |
| Tamarack integration cost | CAD 59m, or 2.1 times the yearly synergies | Korean Air expects [KRW 0.9 to 1.0 trillion](https://www.koreaherald.com/article/10782304) against KRW 300bn a year, or 3.0 to 3.3 times | Optimistic, though ours leaves out fleet and pay |

## Bank

| Input | Ours | Benchmark | Verdict |
| --- | --- | --- | --- |
| Size of the programme | CAD 62m in 2027 | Banks spend [6% to 12% of revenue](https://www.alixpartners.com/insights/102kd1r/how-much-should-retail-banks-spend-on-digital-and-ai-how-much-is-enough/) on technology. Revenue per employee at a small Canadian bank would put Larkwater near CAD 1.9bn, so CAD 115m to 230m | Holds, at a quarter to a half of a year's technology budget |
| Average loan | CAD 18,000 | [CAD 18,302](https://www.transunion.ca/content/dam/transunion/ca/business/collateral/report/canada-q4-25-ciir-report.pdf) average instalment balance, CAD 20,394 for new loans | Holds |
| Loans lost | 2.4% | 2.62% of instalment accounts are 60 days late (same report). That is arrears, not loss | Plausible, no direct benchmark |
| Fraud losses | CAD 16m, or CAD 7 a customer | UK payment fraud was [GBP 1.28bn](https://www.ukfinance.org.uk/news-and-insight/press-release/fraud-report-2026-press-release) in 2025, about CAD 34 for each resident. No Canadian figure per bank is public | Careful |
| New ledger (WP3) | CAD 20m | Integration alone can pass [USD 50m](https://www.mckinsey.com/industries/financial-services/our-insights/banking-matters/core-systems-strategy-for-banks) when a medium-size bank replaces its core | Holds only because WP3 covers new loans. A full core replacement would cost several times more |
| Open banking (WP7) | CAD 8m | The federal impact statement above counts only small compliance costs for each bank | Careful: ours is a full platform |

## Finance and HR systems, all three models

| Model | Ours, per employee | Verdict |
| --- | --- | --- |
| Airline WP12 | about CAD 6,800 | No good private-sector benchmark |
| Bank WP9 and WP10 | about CAD 4,700 | No good private-sector benchmark |
| Defense WP5 | about CAD 5,800 | Optimistic |

Two public programmes cost more. Canada's new federal HR and pay system has a preliminary estimate of
[CAD 4.2bn](https://www.canada.ca/content/dam/oag-bvg/audit-reports/documents/ag-202603-modernizing-pay-system.pdf) for about
430,000 people, or CAD 9,800 each, without finance. Australia's defence programme is at
[AUD 3.5bn](https://www.canberratimes.com.au/story/8762823/defence-erp-overhaul-blows-out-to-35b-in-latest-it-bungle/) for
about 80,000 users, or CAD 41,000 each, and it also covers supply and maintenance. At the Canadian figure, WP5 would cost
about CAD 59m and not CAD 35m.

## Architecture practice, all three models

| Input | Ours | Benchmark | Verdict |
| --- | --- | --- | --- |
| Repository licence | CAD 150,000 a year for the airline, 120,000 for the bank, 60,000 for the force | Buyers paid [USD 27,000 to 115,000](https://www.vendr.com/marketplace/leanix) for one product, with a median of USD 58,000, about CAD 38,000 to 165,000. A vendor puts firms with 200 to 500 applications at [USD 50,000 to 200,000](https://www.ardoq.com/blog/enterprise-architecture-cost-in-2025) | Holds. The first source rests on six purchases, and the second sells a competing product |

The bank and airline packages roughly break even, and the defence one does not pay for itself. No public benchmark was found for
their benefits or team sizes, so treat those as judgement.

## No good public benchmark

These rest on judgement. A real organisation would replace them first with its own data.

- **Airline**: staff time released, cost of penalties, revenue leakage, cloud waste, points sales.
- **Bank**: fraud losses and savings from a new fraud engine, margin on a loan, customers who stay, staff time released.
- **Defense**: charter flights and their price, wasted relief stock, upkeep savings, reporting hours, the cost of guards and
  gateways. Published defence figures are for far larger forces or do not separate these items.
- **Architecture practice**: team size, assessment price, number of design reviews, share automated, rework and duplicate
  software avoided, authorization effort reused.
- **All**: what the average IT project delivers comes from one study, first published in 2012.

Inputs marked careful were not raised. Several of those sources are industry bodies or vendors, which have a reason to
publish high numbers.
