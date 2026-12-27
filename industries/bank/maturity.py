"""Architecture maturity of Larkwater Bank: the level of each characteristic at the end of each year.

Sample levels for a fictional bank. The method is in framework/MATURITY.md.
"""
from archikit.maturity import Characteristic, Scorecard

SCORECARD = Scorecard((2026, 2027, 2028, 2029), {
    "am_process": Characteristic(
        (2, 3, 4, 4),
        "Decisions are written down, but each project runs its own review.",
        "One review process is part of delivery, and its quality is measured.",
        "Level 4 is enough: a bank needs a process that repeats and can be shown, not one that keeps changing."),
    "am_develop": Characteristic(
        (3, 3, 4, 4),
        "BIAN gives one reference model, but views are not updated after go-live.",
        "Views and standards are updated on a fixed cycle after each plateau.",
        "BIAN is improved by the industry, so the bank gains little from Level 5 here."),
    "am_business": Characteristic(
        (3, 3, 3, 4),
        "Outcomes have targets, but nobody records the actual results.",
        "Actual results against targets change the next funding round.",
        "Level 4 needs a year of results after the 2028 plateau, so it cannot come sooner."),
    "am_senior": Characteristic(
        (3, 3, 4, 4),
        "Executives own most decisions, but do not see how mature the practice is.",
        "Executives take part in reviews and see the scorecard every quarter.",
        "Level 4 is direct involvement. More would take executive time from running the bank."),
    "am_units": Characteristic(
        (2, 3, 3, 4),
        "Lending, payments and security take part. Finance and HR have only just joined.",
        "Every unit has a named domain architect who takes part in reviews.",
        "Level 4 waits until the finance core is live in 2028."),
    "am_comms": Characteristic(
        (2, 3, 4, 4),
        "Views are published, but teams have to look for them.",
        "Teams affected by a decision hear of it, and the repository is current.",
        "Level 5 would need every decision-maker to use the documents for every IT decision."),
    "am_security": Characteristic(
        (3, 3, 4, 5),
        "Security standards are defined, but their effect is not yet measured.",
        "Security metrics lead to recorded changes in the architecture process.",
        "Level 5 pays here: OSFI B-13 already asks for risk indicators and regular improvement of the framework."),
    "am_govern": Characteristic(
        (2, 3, 4, 4),
        "Decisions name an owner, but no board or contract covers all IT investments.",
        "Every IT investment is reviewed, and each exception has an end date.",
        "Level 5 would need trends from years of exceptions, and the bank only starts to record them in 2027."),
    "am_invest": Characteristic(
        (2, 3, 3, 4),
        "Vendor checks are defined, but purchases can still skip the architects.",
        "Architecture guides every planned IT purchase, through the vendor register.",
        "Level 5 means no unplanned IT spending at all, which would block urgent fraud and security fixes."),
})
