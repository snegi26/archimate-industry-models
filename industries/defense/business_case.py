"""Business case of the Valmere programme. Every input is a sample assumption for a fictional, unclassified force.

Triples are (cautious, expected, favourable). The method is in framework/BUSINESS-CASE.md.
"""
from archikit.business_case import BusinessCase, WorkPackage, benefit, cad, cost, n, pct

FACTS = [
    "6,000 people in 45 units, and four relief operations a year.",
    "CAD 22m of relief stock bought a year, and 60 charter flights at CAD 85,000 each.",
    "Benefits are public money or staff time released. A faster or safer relief operation is not given a price.",
]

PACKAGES = {
    "wp1": WorkPackage(
        start="2027-Q1", months=18, staff=14, partners=10,
        costs=(cost("Edge nodes", n(40, "nodes"), cad(35_000, "each")), cost("Security assessment", cad(800_000)),
               cost("Training", n(600, "people"), cad(800, "each"))),
        contingency=0.20, support=4,
        running=(cost("Hosting, spares and satellite links", cad(600_000)),),
        benefits=(
            benefit("cash", "Fewer emergency charter flights", n(60, "flights a year"), pct((0.10, 0.20, 0.25), "avoided"),
                    cad(85_000, "each")),
            benefit("cash", "Less stock wasted or bought twice", cad(22e6, "relief stock a year"),
                    pct((0.03, 0.06, 0.08), "saved")),
            benefit("staff time", "Less reporting by hand", n(180, "reporters"), n(200, "hours a year each"),
                    pct((0.5, 0.7, 0.8), "removed"), cad(58, "an hour"))),
        not_counted="Aid that arrives sooner.",
        recommendation="Approve"),
    "wp2": WorkPackage(
        start="2028-Q3", months=12, staff=9, partners=7,
        costs=(cost("Guard", n(2, "units"), cad(600_000, "each")), cost("Security assessment", cad(600_000)),
               cost("Partner onboarding", n(6, "partners"), cad(80_000, "each"))),
        contingency=0.25, support=2,
        running=(cost("Guard maintenance and gateway", cad(350_000)),),
        benefits=(
            benefit("staff time", "No more retyping", n(1_400, "reports a year"), n(3.9, "hours each"),
                    pct((0.8, 0.9, 0.95), "removed"), cad(70, "an hour")),
            benefit("cash", "Fewer duplicate deliveries with partners", cad(18e6, "joint supply a year"),
                    pct((0.03, 0.05, 0.08), "saved"))),
        not_counted="Partners who can act on the same picture. That is the reason for this package.",
        recommendation="Approve after the first field trial, for the coalition effect and not for savings"),
    "wp3": WorkPackage(
        start="2029-Q3", months=12, staff=8, partners=5,
        costs=(cost("Data feeds from source systems", n(4, "feeds"), cad(100_000, "each")),
               cost("Training for commanders", n(200, "people"), cad(1_500, "each"))),
        contingency=0.15, support=2,
        running=(cost("Hosting", cad(150_000)),),
        benefits=(
            benefit("staff time", "Monthly reports no longer compiled", n(45, "units"), n(48, "reports a year each"),
                    n(9, "hours each"), pct((0.6, 0.8, 0.9), "removed"), cad(62, "an hour")),
            benefit("cash", "Repairs aimed at the worst gaps", cad(30e6, "upkeep a year"), pct((0.01, 0.025, 0.04), "saved"))),
        not_counted="Knowing earlier that a unit cannot go.",
        recommendation="Approve once increment 1 is in use"),
    "wp4": WorkPackage(
        start="2027-Q1", months=18, staff=10, partners=7,
        costs=(cost("Sensors and one-way gateways", n(40, "sets"), cad(28_000, "each")),
               cost("Exercises", n(6, "exercises"), cad(60_000, "each"))),
        contingency=0.20, support=5,
        running=(cost("Monitoring tools", cad(300_000)),),
        benefits=(),
        not_counted="Safe water, power and medicine, and relief that goes on through an attack. A price on these would be a "
                    "guess, so none is given.",
        recommendation="Approve with WP1, which cannot be authorized without it"),
    "wp5": WorkPackage(
        start="2029-Q3", months=24, staff=22, partners=20,
        costs=(cost("Subscriptions during the build", n(1, "year"), cad(2.2e6, "a year")), cost("Data cleaning", cad(1.5e6)),
               cost("Training", n(6_000, "people"), cad(200, "each"))),
        contingency=0.25, support=7,
        running=(cost("ERP and HR subscriptions", cad(2.2e6)),),
        benefits=(
            benefit("cash", "Old finance and personnel systems switched off", cad(5.2e6, "a year"), after=36, ramp=False),
            benefit("staff time", "Less manual administration", n(210, "people"), pct((0.08, 0.12, 0.16), "of their time"),
                    cad(100_000, "a year each")),
            benefit("cash", "Better buying", cad(160e6, "spend a year"), pct((0.005, 0.01, 0.015), "saved"))),
        not_counted="Benefits after 2036. The package ends in 2031, so the window holds only about five years of use.",
        recommendation="Approve the competition first, then the contract, because old systems must be replaced"),
    "wp6": WorkPackage(
        start="2027-Q3", months=54, staff=2, partners=0.5,
        costs=(cost("Architecture repository licence during the build", n(4.5, "years"), cad(60_000, "a year")),
               cost("Independent maturity assessments", n(5, "assessments"), cad(50_000, "each")),
               cost("Training for architects and unit contacts", n(15, "people"), cad(4_000, "each"))),
        contingency=0.20, support=1,
        running=(cost("Architecture repository licence", cad(60_000)),
                 cost("Independent maturity assessment", cad(50_000))),
        benefits=(
            benefit("cash", "Authorization evidence reused", n(3, "authorizations or renewals a year"), cad(500_000, "each"),
                    pct((0.10, 0.20, 0.30), "less work"), after=24),
            benefit("cash", "Fewer special interfaces", n(2, "interfaces a year"), cad(250_000, "each"),
                    pct((0.2, 0.4, 0.5), "avoided"), after=24)),
        not_counted="Partners and new units that connect sooner, and a design that survives staff rotation.",
        recommendation="Fund stage 1 with increment 1 and stage 2 only if level 2 is confirmed. The reason is dependable "
                       "authorization evidence, not savings"),
}

CASE = BusinessCase("Valmere Defence Force", FACTS, PACKAGES,
                    report="https://github.com/snegi26/archimate-industry-models/blob/main/industries/defense/dist/business-case.md")
