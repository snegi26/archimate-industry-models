"""Business case of the SkyArc Airways programmes. Every input is a sample assumption for a fictional airline.

Triples are (cautious, expected, favourable). The method is in framework/BUSINESS-CASE.md.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "framework"))

from archikit.business_case import BusinessCase, WorkPackage, benefit, cad, cost, n, pct  # noqa: E402

REVENUE = cad(4.2e9, "revenue a year")
BOOKINGS = n(5e6, "bookings a year")
CONTACTS = n(0.6, "contacts per booking")
CONTACT_COST = cad(11, "a contact")
DISRUPTED = n(360_000, "disrupted passengers a year")

FACTS = [
    "12 million passengers and 5 million bookings a year, on 90 aircraft and 110,000 flights.",
    "CAD 4.2bn revenue a year, and 8,000 employees.",
    "3% of passengers are disrupted, which is 360,000 a year.",
    "Customers make 0.6 service contacts per booking, at CAD 11 each.",
    "Tamarack Air carries 2.5 million passengers a year.",
    "Continuous pricing (WP8) and better forecasts (WP5) are counted on different routes, so no revenue counts twice.",
    "WP5 counts only the contacts left after WP2 has removed 15%.",
    "Building is spread over 2027 to 2030, so that no year costs much more than 2% of revenue. Dates set by law, by the "
    "two deals or by the booking-system contract do not move.",
    "WP13 counts software outside the cloud only, because WP7 already counts cloud waste.",
    "Each package is costed in full from 2027. Money spent in 2026 is not shown.",
]

PACKAGES = {
    "wp1": WorkPackage(
        start="2027-Q1", months=12, staff=18, partners=10,
        costs=(cost("Offer engine licence during the build", cad(1.2e6)),
               cost("Agency and partner onboarding", n(40, "partners"), cad(25_000, "each"))),
        contingency=0.15, support=5,
        running=(cost("Offer engine licence", cad(1.6e6)), cost("Cloud", cad(400_000))),
        benefits=(
            benefit("margin", "Extras sold in personalised offers", n(12e6, "passengers"), cad(40, "of extras each"),
                    pct((0.02, 0.04, 0.05), "more sold"), pct(0.5, "margin")),
            benefit("cash", "Lower distribution fees", BOOKINGS, pct((0.05, 0.08, 0.10), "moved to direct or NDC"),
                    cad(12, "saved each"))),
        not_counted="The outcome of 15% more ancillary revenue also needs product and pricing work outside this package, "
                    "so only part of it is claimed here.",
        recommendation="Fund now"),
    "wp2": WorkPackage(
        start="2027-Q3", months=18, staff=30, partners=22,
        costs=(cost("Order platform subscription during the build", n(1.5, "years"), cad(2.5e6, "a year")),
               cost("Data migration and parallel running", cad(1.5e6))),
        contingency=0.20, support=8,
        running=(cost("Order platform subscription", cad(2.5e6)),),
        benefits=(
            benefit("cash", "Fewer service contacts", BOOKINGS, CONTACTS, pct((0.08, 0.15, 0.20), "avoided"), CONTACT_COST),
            benefit("staff time", "Less ticket and EMD reconciliation", n(90, "people"),
                    pct((0.25, 0.35, 0.45), "of their time"), cad(105_000, "a year each")),
            benefit("cash", "Less revenue leakage", REVENUE, pct(0.001, "lost in settlement"),
                    pct((0.3, 0.5, 0.6), "recovered"))),
        not_counted="WP4 and WP7 cannot start without it, and that value is shown in those packages.",
        recommendation="Fund now (WP4 and WP7 depend on it)"),
    "wp3": WorkPackage(
        start="2027-Q1", months=12, staff=14, partners=8,
        costs=(cost("Rules engine and messaging licence during the build", cad(500_000)),),
        contingency=0.15, support=4,
        running=(cost("Rules engine and messaging", cad(700_000)),),
        benefits=(
            benefit("cash", "Fewer hotel, meal and compensation costs", DISRUPTED,
                    pct((0.06, 0.10, 0.14), "re-booked in time to avoid them"), cad(160, "each")),
            benefit("staff time", "Less manual re-booking", DISRUPTED, n(0.33, "hours each"),
                    pct((0.5, 0.7, 0.9), "automated"), cad(50, "an hour"))),
        not_counted="Goodwill and repeat bookings from passengers who are treated well.",
        recommendation="Fund now"),
    "wp4": WorkPackage(
        start="2028-Q3", months=6, staff=12, partners=10,
        costs=(cost("Ticket and booking archive", cad(1.2e6)), cost("Early contract exit fee", cad(2e6))),
        contingency=0.15, support=0,
        running=(cost("Archive storage and access", cad(150_000)),),
        benefits=(
            benefit("cash", "Ticketing fees to the booking-system host end", n(12e6, "passengers"),
                    cad(0.45, "a passenger"), pct((0.6, 0.8, 0.9), "of the fee removed"), ramp=False),
            benefit("staff time", "Fewer legacy interfaces to support", n(8, "people"), cad(168_000, "a year each"))),
        not_counted="Lower risk from retiring old code.",
        recommendation="Fund after order rollout"),
    "wp5": WorkPackage(
        start="2027-Q1", months=18, staff=16, partners=12,
        costs=(cost("Data and AI platform during the build", n(1.5, "years"), cad(2e6, "a year")),),
        contingency=0.15, support=8,
        running=(cost("Data and AI platform", cad(3.2e6)), cost("Language model use", cad(400_000))),
        benefits=(
            benefit("margin", "Better demand forecasts", REVENUE, pct(0.4, "on routes without continuous pricing"),
                    pct((0.0015, 0.003, 0.004), "more revenue"), pct(0.75, "kept as margin")),
            benefit("cash", "Enquiries resolved by the AI agent", BOOKINGS, CONTACTS, pct(0.85, "left after WP2"),
                    pct((0.15, 0.25, 0.40), "resolved"), CONTACT_COST),
            benefit("cash", "Old data warehouse switched off", cad(1.8e6), ramp=False)),
        not_counted="The target of 40% of enquiries resolved by the agent is the favourable case, not the expected one.",
        recommendation="Fund in two phases"),
    "wp6": WorkPackage(
        start="2027-Q1", months=12, staff=10, partners=8,
        costs=(cost("Compliance tooling during the build", cad(600_000)), cost("External assessments", cad(400_000))),
        contingency=0.15, support=2,
        running=(cost("Compliance tooling", cad(600_000)),),
        benefits=(
            benefit("risk", "Penalties and forced fixes avoided", pct(0.10, "chance a year"), cad(15e6, "a case"),
                    pct((0.4, 0.6, 0.7), "less likely")),
            benefit("staff time", "Less manual audit evidence", n(6, "people"), pct((0.3, 0.5, 0.6), "of their time"),
                    cad(130_000, "a year each")),
            benefit("cash", "Smaller card-data audit", cad((300_000, 500_000, 600_000)))),
        not_counted="The right to operate. Most of this work is required by law, so the return does not decide it.",
        recommendation="Fund now (required by regulation, not by return)"),
    "wp7": WorkPackage(
        start="2029-Q1", months=12, staff=12, partners=10,
        costs=(cost("Partner and cargo platform licences during the build", cad(1e6)),),
        contingency=0.20, support=4,
        running=(cost("Partner and cargo platform licences", cad(1.1e6)),),
        benefits=(
            benefit("margin", "More interline sales", REVENUE, pct(0.08, "from interline"),
                    pct((0.01, 0.02, 0.03), "more sold"), pct(0.4, "margin")),
            benefit("staff time", "Cargo paperwork removed", n(400_000, "air waybills a year"), cad((1.5, 2.5, 3), "saved each")),
            benefit("cash", "Less cloud waste", cad(28e6, "cloud spend a year"), pct((0.06, 0.10, 0.12), "saved"))),
        not_counted="Freedom to change booking-system vendor once product and stock are held outside it.",
        recommendation="Fund in the 2029 wave"),
    "wp8": WorkPackage(
        start="2027-Q1", months=36, staff=17, partners=12,
        costs=(cost("Optimiser and pricing licences from 2028", n(2, "years"), cad(1.5e6, "a year")),
               cost("Canadian cloud landing zone", cad(2.2e6))),
        contingency=0.20, support=9,
        running=(cost("Optimiser and pricing licences", cad(3e6)), cost("Canadian cloud region", cad(900_000))),
        benefits=(
            benefit("margin", "Continuous pricing", REVENUE, pct(0.5, "on routes in scope"),
                    pct((0.003, 0.006, 0.009), "more revenue"), pct(0.85, "kept as margin")),
            benefit("cash", "Fewer delay minutes", n(110_000, "flights a year"), n((0.3, 0.6, 0.8), "minutes saved each"),
                    cad(90, "a minute")),
            benefit("cash", "Fewer unfounded passenger claims paid", n(30_000, "claims a year"),
                    pct((0.03, 0.06, 0.08), "rejected with evidence"), cad(450, "each"), after=12)),
        not_counted="The Canadian compliance part comes first, in 2027, and is required whatever the pricing gain "
                    "turns out to be. Pricing and the optimisers follow in 2028 and 2029.",
        recommendation="Fund now (part is regulatory)"),
    "wp9": WorkPackage(
        start="2027-Q2", months=18, staff=14, partners=12,
        costs=(cost("ArcPoints tenant and environments", cad(1.8e6)), cost("Legal, privacy and member notices", cad(1e6))),
        contingency=0.20, support=2,
        running=(cost("Partner API and clean room", cad(500_000)),),
        benefits=(
            benefit("cash", "SkyArc stops paying for the loyalty platform", cad(2.2e6), ramp=False),
            benefit("staff time", "Loyalty support team no longer needed", n(10, "people"), cad(168_000, "a year each")),
            benefit("margin", "Share of extra points sold to partners", cad(90e6, "points sales a year"),
                    pct((0.03, 0.06, 0.09), "more sold"), pct(0.35, "margin"), pct(0.6, "kept by SkyArc"))),
        not_counted="Proceeds from the spin-off, and the fees ArcPoints pays during the transition.",
        recommendation="Fund now (deal-critical)"),
    "wp10": WorkPackage(
        start="2027-Q3", months=24, staff=40, partners=30,
        costs=(cost("Day 1 links and secure network", cad(2e6)), cost("Tamarack booking-system exit fee", cad(5e6)),
               cost("Training", n(2_400, "people"), cad(1_500, "each"))),
        contingency=0.25, support=6,
        running=(cost("Extra capacity on SkyArc platforms", cad(1.5e6)),),
        benefits=(
            benefit("margin", "New connecting passengers", n(2.5e6, "Tamarack passengers"), pct((0.02, 0.03, 0.04), "new connections"),
                    cad(220, "each"), pct(0.35, "margin"), after=6),
            benefit("cash", "Joint buying", cad(310e6, "Tamarack spend open to joint contracts"),
                    pct((0.015, 0.03, 0.04), "saved"), after=6),
            benefit("cash", "Tamarack systems retired", cad(9.5e6, "a year"), pct((0.7, 0.85, 0.95), "removed"), ramp=False),
            benefit("staff time", "Duplicate back-office roles", n(60, "roles"), pct((0.6, 0.8, 1.0), "combined"),
                    cad(110_000, "a year each"), after=18)),
        not_counted="The purchase price, fleet changes and pay harmonisation.",
        recommendation="Fund at signing (synergy case)"),
    "wp11": WorkPackage(
        start="2027-Q1", months=24, staff=20, partners=10,
        costs=(cost("Security tools during the build", n(2, "years"), cad(900_000, "a year")),
               cost("Separate networks for baggage, gates and hangars", n(3, "sites"), cad(1e6, "each"))),
        contingency=0.20, support=8,
        running=(cost("Security tools", cad(1.6e6)), cost("Recovery rehearsals", cad(400_000))),
        benefits=(
            benefit("risk", "A major outage avoided", pct(0.10, "chance a year"), cad(35e6, "an outage"),
                    pct((0.3, 0.5, 0.65), "less loss")),
            benefit("risk", "Smaller incidents contained", n(6, "a year"), cad(250_000, "each"),
                    pct((0.3, 0.5, 0.6), "less loss")),
            benefit("cash", "Lower cyber insurance premium", cad(4e6, "a year"), pct((0.05, 0.10, 0.15), "less"))),
        not_counted="Safety, and an outage worse than the one assumed. The chance and size of a major outage are the "
                    "weakest inputs in this model.",
        recommendation="Fund now to reduce risk, not for the return"),
    "wp12": WorkPackage(
        start="2029-Q1", months=24, staff=35, partners=30,
        costs=(cost("SAP subscription during the build", n(2, "years"), cad(3.5e6, "a year")),
               cost("Extended maintenance on the old systems from mid-2029", n(1.5, "years"), cad(1.2e6, "a year")),
               cost("Training", n(8_000, "employees"), cad(250, "each"))),
        contingency=0.20, support=10,
        running=(cost("SAP subscription", cad(5.5e6)),),
        benefits=(
            benefit("cash", "Old finance and HR systems switched off", cad(9e6, "a year"), ramp=False),
            benefit("staff time", "Less manual finance and HR work", n(320, "people"), pct((0.08, 0.12, 0.16), "of their time"),
                    cad(105_000, "a year each")),
            benefit("cash", "Better buying", cad(900e6, "spend a year"), pct((0.003, 0.006, 0.008), "saved"))),
        not_counted="The risk of running finance on software without support.",
        recommendation="Fund for a 2029 start, HR first, because the old systems lose support (not for the return)"),
    "wp13": WorkPackage(
        start="2027-Q1", months=48, staff=5, partners=1,
        costs=(cost("Architecture repository and dashboard licence during the build", n(4, "years"), cad(150_000, "a year")),
               cost("Independent maturity assessments", n(5, "assessments"), cad(80_000, "each")),
               cost("Training for architects and domain architects", n(40, "people"), cad(6_000, "each"))),
        contingency=0.15, support=3,
        running=(cost("Architecture repository and dashboard licence", cad(150_000)),
                 cost("Independent maturity assessment", cad(80_000))),
        benefits=(
            benefit("staff time", "Manual design checks replaced by automated ones", n(300, "reviews a year"),
                    n(50, "hours each"), pct((0.2, 0.35, 0.5), "automated"), cad(100, "an hour"), after=12),
            benefit("cash", "Less rework from late design changes", cad(40e6, "change spend a year after the programme"),
                    pct(0.10, "lost to rework"), pct((0.10, 0.20, 0.30), "avoided")),
            benefit("cash", "Duplicate software not bought or renewed", cad(45e6, "software spend outside the cloud a year"),
                    pct((0.005, 0.015, 0.02), "avoided"), after=24)),
        not_counted="Fewer failed cutovers and earlier warning when an outcome falls short, which protect the benefits of "
                    "the other packages. Rework avoided before 2031 is not claimed.",
        recommendation="Fund stage 1 now and each later stage after an independent assessment, to protect the other "
                       "packages (it only just pays for itself)"),
}

CASE = BusinessCase("SkyArc Airways", FACTS, PACKAGES,
                    report="https://github.com/snegi26/archimate-industry-models/blob/main/model/business-case.md")

# Yearly rate of Tamarack synergies in the last quarter of 2029, for the outcome "synergies by 2029".
SYNERGIES_2029 = PACKAGES["wp10"].benefit_rate(11)
