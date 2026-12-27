# How the business case figures are built

Every investment figure in the three models comes from one method and one currency, Canadian dollars. The organisations are
fictional, so the inputs are invented. The method and the arithmetic are not: change an input in `business_case.py`,
rebuild, and every page, model file and report follows.

Reports: [SkyArc Airways](../model/business-case.md) · [Larkwater Bank](../industries/bank/dist/business-case.md) ·
[Valmere Defence Force](../industries/defense/dist/business-case.md)

## The parts of a figure

| Part | How it is built |
| --- | --- |
| Investment | Own people and partner people × months × monthly cost, plus licences during the build, migration, equipment, training and a contingency |
| Running cost | A support team, licences and hosting, from the quarter after the build ends |
| Benefit | A driver × a unit × a change, such as passengers × extras bought × more sold × margin |
| Net present value | Benefits less all costs from 2027 to 2036, discounted to 1 January 2027 |
| Payback | Years from the start of the work until benefits have covered all costs so far, without discounting |
| Break-even | The share of the expected benefits needed for a net present value of zero |

Benefits carry a label, because they are not all equally solid:

- **Cash**: spending that stops or falls.
- **Margin**: extra profit. Extra revenue is always multiplied by a margin first.
- **Staff time**: hours released. They become cash only if work or posts are removed.
- **Risk**: expected loss avoided, which never shows up as savings.

Each package also says what is **not counted**.

## Settings shared by all three models

| Setting | Value | Why |
| --- | --- | --- |
| Currency and prices | Canadian dollars, constant 2027 prices | No inflation and no exchange rate to argue about |
| Window | Ten years, 2027 to 2036, with no value after it | The same for all, which is hard on packages that finish late |
| Discount rate | 7% real, with 10% shown beside it | Canadian federal impact statements use 7% and test 10% ([2026 example](https://gazette.gc.ca/rp-pr/p1/2026/2026-06-27/html/reg3-eng.html)). A company may ask for more, so 10% is a test here too |
| Own people | CAD 14,000 a person a month | Sample. A CAD 130,000 salary plus about 30% for benefits and overhead |
| Partner people | CAD 32,000 a person a month | Sample. CAD 200 an hour for 160 hours. A published [2026 guide](https://www.systemskills.ca/blogs/it-contractor-rates-in-canada/) gives CAD 100 to 200 for contractors, and a consulting firm adds its margin |
| Contingency | 15% to 25% of the build | Higher where a package has more integration or depends on others |
| Ramp-up | 50% in the first year of use, 80% in the second, then 100% | A contract that ends counts in full at once |

## The range

| Case | Benefits | Costs | Timing |
| --- | --- | --- | --- |
| Cautious | The low value of every uncertain input | 30% higher | Benefits arrive six months late |
| Expected | The middle value | As estimated | On time |
| Favourable | The high value | 10% lower | On time |

Costs are skewed upwards because projects overrun more often than they underrun. The cautious case moves every input the
wrong way at once, so it is a test and not a forecast.

Each report also has a stress test in which every build costs 45% more and every benefit is 56% lower, the average result of
large IT projects in a published study. [BENCHMARKS.md](BENCHMARKS.md) compares this and the main inputs with published
figures, and says which ones hold, which were corrected and which have no benchmark. [SOURCES.md](SOURCES.md) lists every source with its date, ready to update.

## Limits

- Inputs are sample assumptions, checked for plausibility against published figures where any exist. For a real organisation, each one needs an owner and a source.
- Tax, financing, inflation and the price of buying or selling a company are left out.
- All spending is counted from 2027, even where a programme started in 2026.
- Work that the law requires can have a negative net present value. The recommendation then says why to do it anyway.
