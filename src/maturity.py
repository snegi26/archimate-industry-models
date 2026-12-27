"""Architecture maturity of SkyArc Airways: the level of each characteristic at the end of each year.

Sample levels for a fictional airline. The method is in framework/MATURITY.md.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "framework"))

from archikit.maturity import Characteristic, Scorecard  # noqa: E402

SCORECARD = Scorecard((2026, 2027, 2028, 2029, 2030), {
    "am_process": Characteristic(
        (2, 3, 3, 4, 4),
        "The process is documented but followed unevenly.",
        "Every programme follows it, and review time and quality are measured each quarter.",
        "Level 4 gives predictable reviews. Constant tuning would cost more than it returns at this size."),
    "am_develop": Characteristic(
        (2, 3, 3, 4, 4),
        "Baseline and target are modelled, but cutover and recovery evidence is still open.",
        "The repository is updated on a fixed cycle and carries signed cutover and recovery evidence.",
        "Level 4 keeps the model trusted. Live synchronisation of the whole repository is not worth its upkeep."),
    "am_business": Characteristic(
        (2, 2, 3, 3, 4),
        "Work packages trace to outcomes, but no outcome has a recorded baseline.",
        "The outcome ledger compares baseline, target and actual, and funding changes because of it.",
        "Level 4 needs two years of actuals, so it cannot be claimed before 2030."),
    "am_senior": Characteristic(
        (2, 3, 3, 4, 4),
        "The board is aware and approves funding, but does not take part in reviews.",
        "Executives take part in architecture reviews and see the scorecard every quarter.",
        "Level 4 is direct involvement. More would take executive time from the two deals and the ERP move."),
    "am_units": Characteristic(
        (2, 2, 3, 3, 4),
        "Architecture is run from the centre and the divisions take it up unevenly.",
        "Each division, Tamarack included, has a named domain architect who takes part in reviews.",
        "Level 4 waits for Tamarack, whose integration ends in 2029."),
    "am_comms": Characteristic(
        (2, 3, 3, 4, 4),
        "Views are published, but people have to go and look for them.",
        "Documents are updated on a cycle, and each decision reaches the teams it affects.",
        "Level 5 would need every decision-maker to use the documents for every IT decision."),
    "am_security": Characteristic(
        (2, 3, 4, 4, 5),
        "Controls are modelled, but IT and OT networks are still flat and recovery is unproven.",
        "Security metrics lead to recorded changes in the architecture process.",
        "Level 5 pays here: EASA Part-IS already requires the airline to measure the security management system and "
        "correct what falls short."),
    "am_govern": Characteristic(
        (2, 3, 4, 4, 5),
        "The board exists and reviews by hand, against a few standards.",
        "All IT investments are governed, and waiver trends have changed at least two standards in the year.",
        "Level 5 pays here: the automated checks and the 180-day waivers already produce the data it needs."),
    "am_invest": Characteristic(
        (2, 2, 3, 3, 4),
        "Packages have a business case, but purchases outside the programme are barely governed.",
        "The architecture guides every planned IT purchase, including vendor clauses and unit cost.",
        "Level 5 means no unplanned IT spending at all, which an airline that must react to outages cannot promise."),
})
