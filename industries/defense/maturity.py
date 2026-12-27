"""Architecture maturity of the Valmere Defence Force: the level of each characteristic at the end of each year.

Sample levels for a fictional force. The method is in framework/MATURITY.md.
"""
from archikit.maturity import Characteristic, Scorecard

SCORECARD = Scorecard((2027, 2028, 2029, 2030, 2031), {
    "am_process": Characteristic(
        (1, 2, 3, 3, 3),
        "The design authority is new, and all thirteen decisions are still proposals.",
        "One written process is used for every increment.",
        "Level 3 is enough for one small team. Level 4 metrics would cost more than they show."),
    "am_develop": Characteristic(
        (2, 2, 3, 3, 3),
        "Views follow NAF and DoDAF, but standards are not yet approved.",
        "Approved standards and a technical reference model cover every increment.",
        "Allied frameworks supply most of the content, so the force needs to apply them, not extend them."),
    "am_business": Characteristic(
        (2, 2, 2, 3, 3),
        "Outcomes have targets, but no baseline has been checked in the field.",
        "Each increment is compared with its field results.",
        "Results depend on four relief operations a year, too few for the statistics of Level 4."),
    "am_senior": Characteristic(
        (2, 2, 3, 3, 3),
        "The board funds increments, but has not yet approved a decision.",
        "The board approves the binding decisions and sees the scorecard yearly.",
        "Level 4 needs senior officers in the reviews themselves. Here that role belongs to the design authority."),
    "am_units": Characteristic(
        (1, 2, 2, 3, 3),
        "Units are consulted one by one, with no fixed contact.",
        "Most units have a trained contact who takes part in reviews.",
        "Deployed units rotate, so full participation at Level 4 could not be kept up."),
    "am_comms": Characteristic(
        (1, 2, 2, 3, 3),
        "Decisions stay inside the design authority.",
        "Each site can read current decision notes, even without a link.",
        "Level 3 gives units what they need. Sites are offline too often for more."),
    "am_security": Characteristic(
        (2, 3, 3, 4, 4),
        "A control baseline is chosen, but it has not been through an authorization.",
        "Security metrics from every site are collected and reviewed.",
        "Level 4 pays here: each increment needs this evidence to be authorized. Level 5 needs more history than four "
        "increments give."),
    "am_govern": Characteristic(
        (1, 2, 3, 3, 4),
        "No increment has been reviewed against the decisions yet.",
        "Every increment and IT purchase is checked before it is authorized.",
        "Level 4 pays here: the authorization decision already stops anything that skips the checks."),
    "am_invest": Characteristic(
        (1, 2, 2, 2, 3),
        "Supplier contracts carry cyber clauses, but not architecture ones.",
        "The purchasing strategy asks for compliance with the architecture.",
        "Defence buying follows government-wide rules that the force cannot change alone."),
})
