# Architecture maturity

How the three models score their architecture practice, and why each stops where it does. The code is
[`archikit/maturity.py`](archikit/maturity.py). The levels live in one file per model:

| Model | Levels | Work package |
|---|---|---|
| Airline | [`src/maturity.py`](../src/maturity.py) | WP13 |
| Bank | [`industries/bank/maturity.py`](../industries/bank/maturity.py) | WP11 |
| Defense | [`industries/defense/maturity.py`](../industries/defense/maturity.py) | WP6 |

## Where the scale comes from

The Architecture Capability Maturity Model (ACMM) comes from the US Department of Commerce. The Open Group
[presents it as an example](https://pubs.opengroup.org/togaf-standard/architecture-maturity-models). TOGAF does not require
it, and no level is a pass mark.

It has nine characteristics and six levels: 0 none, 1 initial, 2 under development, 3 defined, 4 managed, 5 measured.

## How we score

1. Score each characteristic on its own, for the end of each year.
2. Write down what holds it back today, the evidence an assessor must see at the target level, and why the target is not higher.
3. **Claim only the level that all nine have reached.** One weak characteristic sets the result.
4. Show the two ACMM results beside it: the mean, with equal weights, and the share of characteristics at each level or above.
5. Never plan a fall. The code refuses a score that goes down, a missing year or a missing characteristic.

The claimed-level rule is ours and is stricter than ACMM. A mean can hide a practice that is strong in security and absent
in buying.

The first column is an estimate. An independent assessment replaces it at the start of stage 1, and the stage targets are reset
if the baseline differs. The assessor does not report to the architects.

## Why the three targets differ

| | Airline | Bank | Defense |
|---|---|---|---|
| Starting level | 2 | 2, with four characteristics at 3 | 1, with four characteristics at 2 |
| Target | 4 by the end of 2030 | 4 by the end of 2029 | 3 by the end of 2031 |
| Higher in | IT security and architecture governance, level 5 | IT security, level 5 | IT security and architecture governance, level 4 |
| Reason for the start | One practice, taken up unevenly by the divisions | BIAN and OSFI rules already give it structure | All thirteen decisions are still proposals |
| Reason for the pace | Tamarack integration runs until 2029 | The last plateau is 2028, then a year of results | Four increments, and units that rotate |
| Reason for the higher areas | EASA Part-IS requires measuring the security system, and the automated checks and 180-day waivers already give governance data | OSFI B-13 asks for risk indicators and regular improvement | Every increment needs this evidence for its authorization |

Level 5 everywhere is not a goal in any model. For investment, for example, it means no unplanned IT spending at all.

## Changing a level

Edit the model's `maturity.py`, then run `python tools/rebuild.py`. Element names, properties, the scorecard view and the page
section all follow. The outcome, work-package text and roadmap view name levels and years too, so check those by hand.
