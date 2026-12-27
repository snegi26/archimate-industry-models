"""Business case of the Larkwater Bank programme. Every input is a sample assumption for a fictional bank.

Triples are (cautious, expected, favourable). The method is in framework/BUSINESS-CASE.md.
"""
from archikit.business_case import BusinessCase, WorkPackage, benefit, cad, cost, n, pct

APPLICATIONS = n(180_000, "loan applications a year")
LOANS = n(75_000, "loans funded a year")
LOAN_MARGIN = cad(900, "margin over the life of a loan")
CUSTOMERS = n(2.2e6, "customers")

FACTS = [
    "2.2 million customers and 5,500 employees.",
    "180,000 personal loan applications a year. 75,000 are funded, at CAD 18,000 on average.",
    "A funded loan earns CAD 900 over its life, after funding cost and credit losses.",
    "Fraud losses are CAD 16m a year.",
    "WP1, WP4 and WP7 each count different customers: those who drop out, those who need money today and those who "
    "would leave.",
]

PACKAGES = {
    "wp1": WorkPackage(
        start="2027-Q1", months=12, staff=12, partners=9,
        costs=(cost("Origination platform during the build", cad(900_000)),),
        contingency=0.15, support=4,
        running=(cost("Origination platform", cad(700_000)),),
        benefits=(
            benefit("staff time", "No more re-keying", APPLICATIONS, pct(0.4, "re-keyed"), n(0.75, "hours each"),
                    pct((0.6, 0.8, 0.9), "removed"), cad(52, "an hour")),
            benefit("margin", "Fewer applicants drop out", LOANS, pct((0.015, 0.03, 0.04), "more"), LOAN_MARGIN),
            benefit("cash", "No paper agreements", LOANS, cad(4, "each"))),
        not_counted="Customers who come back for a second product.",
        recommendation="Approve"),
    "wp2": WorkPackage(
        start="2027-Q1", months=12, staff=12, partners=9,
        costs=(cost("Decision engine during the build", cad(700_000)), cost("Independent model validation", cad(400_000))),
        contingency=0.15, support=3,
        running=(cost("Decision engine and evidence store", cad(700_000)),),
        benefits=(
            benefit("cash", "Lower credit losses", LOANS, cad(18_000, "each"), pct(0.024, "lost"),
                    pct((0.02, 0.04, 0.06), "less")),
            benefit("staff time", "Fewer manual reviews", APPLICATIONS, pct(0.45, "reviewed by hand"), n(0.6, "hours each"),
                    pct((0.3, 0.5, 0.6), "removed"), cad(62, "an hour")),
            benefit("staff time", "Quicker model audits", n(4, "people"), pct((0.3, 0.5, 0.6), "of their time"),
                    cad(130_000, "a year each"))),
        not_counted="Being able to show that E-23 is met from May 2027.",
        recommendation="Approve first: needed for E-23"),
    "wp3": WorkPackage(
        start="2027-Q3", months=18, staff=20, partners=14,
        costs=(cost("Ledger and cloud platform during the build", n(1.5, "years"), cad(1.6e6, "a year")),
               cost("Parallel running and reconciliation", cad(1.5e6))),
        contingency=0.20, support=5,
        running=(cost("Ledger and cloud platform", cad(1.1e6)),),
        benefits=(
            benefit("cash", "Less mainframe capacity", cad(11e6, "a year"), pct((0.15, 0.25, 0.30), "released")),
            benefit("staff time", "Cheaper product changes", n(40, "people"), pct((0.15, 0.25, 0.35), "of their time"),
                    cad(150_000, "a year each")),
            benefit("margin", "Interest from one day earlier", LOANS, cad(18_000, "each"),
                    pct(0.085, "a year"), n(1 / 365, "of a year"))),
        not_counted="WP4 and WP5 depend on it, and moving existing loans off the core is a later decision.",
        recommendation="Approve in stages, as a foundation for WP4 and WP5"),
    "wp4": WorkPackage(
        start="2028-Q2", months=9, staff=8, partners=6,
        costs=(cost("Connection and certification", cad(500_000)),),
        contingency=0.15, support=2,
        running=(cost("Payment hub licence", cad(300_000)),),
        benefits=(
            benefit("margin", "Borrowers who need the money today", LOANS, pct((0.01, 0.02, 0.03), "more"), LOAN_MARGIN),
            benefit("cash", "Fewer wires and drafts", LOANS, pct(0.4, "paid that way"), cad(14, "each")),
            benefit("staff time", "Fewer calls about payouts", n(30_000, "calls a year"), pct((0.4, 0.6, 0.7), "avoided"),
                    cad(9, "each"))),
        not_counted="Reuse of the payment hub by later products.",
        recommendation="Approve after WP3 design"),
    "wp5": WorkPackage(
        start="2027-Q4", months=15, staff=14, partners=10,
        costs=(cost("Rail connection, testing and certification", cad(1e6)),),
        contingency=0.20, support=5,
        running=(cost("Rail gateway and balance store", cad(850_000)),),
        benefits=(
            benefit("margin", "Fees on instant business payments", n((1.4e6, 2.4e6, 3.2e6), "payments a year"),
                    cad(0.9, "each after costs")),
            benefit("margin", "Customers who stay", CUSTOMERS, pct((0.0015, 0.003, 0.004), "kept"),
                    cad(110, "margin a year each")),
            benefit("cash", "Fewer transfers on costlier rails", n(12e6, "transfers a year"), pct((0.08, 0.12, 0.15), "moved"),
                    cad(0.35, "each")),
            benefit("staff time", "Less overnight reconciliation", n(12, "people"), pct((0.25, 0.4, 0.5), "of their time"),
                    cad(100_000, "a year each"))),
        not_counted="Deposits that would move to a bank that already offers instant payments.",
        recommendation="Approve after WP6 goes live"),
    "wp6": WorkPackage(
        start="2027-Q1", months=12, staff=16, partners=12,
        costs=(cost("Fraud engine during the build", cad(1e6)), cost("Data feeds and rule tuning", cad(600_000))),
        contingency=0.15, support=5,
        running=(cost("Fraud engine and data services", cad(1.2e6)),),
        benefits=(
            benefit("cash", "Lower fraud losses", cad(16e6, "a year"), pct((0.2, 0.3, 0.4), "less")),
            benefit("staff time", "Fewer false alerts", n(60, "analysts"), pct((0.10, 0.20, 0.25), "of their time"),
                    cad(105_000, "a year each"))),
        not_counted="The target of 40% lower fraud losses is the favourable case, not the expected one.",
        recommendation="Approve first: needed before instant payouts"),
    "wp7": WorkPackage(
        start="2027-Q4", months=15, staff=10, partners=8,
        costs=(cost("API gateway and security testing", cad(700_000)),),
        contingency=0.20, support=4,
        running=(cost("API gateway and partner directory", cad(600_000)),),
        benefits=(
            benefit("risk", "Fewer accounts taken over after password sharing", n(900, "cases a year"),
                    pct((0.4, 0.6, 0.8), "avoided"), cad(1_500, "each")),
            benefit("cash", "Less load from screen scraping", cad((300_000, 500_000, 600_000), "a year")),
            benefit("margin", "App users who stay", CUSTOMERS, pct(0.08, "use such apps"), pct((0.005, 0.01, 0.015), "kept"),
                    cad(320, "margin a year each"))),
        not_counted="Income from later paid services. Data sharing is expected to become a legal duty.",
        recommendation="Approve in stages, after WP8 identity work (regulation, not return)"),
    "wp8": WorkPackage(
        start="2027-Q1", months=12, staff=20, partners=12,
        costs=(cost("Security tools during the build", cad(1.2e6)), cost("Recovery vault", cad(800_000))),
        contingency=0.20, support=6,
        running=(cost("Security tools and vault", cad(1.2e6)),),
        benefits=(
            benefit("risk", "A major incident avoided", pct(0.07, "chance a year"), cad(25e6, "an incident"),
                    pct((0.3, 0.45, 0.6), "less loss")),
            benefit("risk", "Smaller incidents contained", n(10, "a year"), cad(150_000, "each"),
                    pct((0.3, 0.5, 0.6), "less loss")),
            benefit("cash", "Fewer password resets", CUSTOMERS, n(0.12, "calls a year each"),
                    pct((0.25, 0.4, 0.5), "avoided"), cad(9, "a call"))),
        not_counted="Trust, and an incident worse than the one assumed. The chance and size of a major incident are the "
                    "weakest inputs in this model.",
        recommendation="Approve first: open banking depends on it"),
    "wp9": WorkPackage(
        start="2027-Q1", months=12, staff=9, partners=8,
        costs=(cost("HR subscription during the build", cad(900_000)), cost("Training", n(5_500, "employees"), cad(120, "each"))),
        contingency=0.15, support=3,
        running=(cost("HR and identity subscriptions", cad(1.1e6)),),
        benefits=(
            benefit("cash", "Old HR and payroll systems switched off", cad(1.9e6, "a year"), ramp=False),
            benefit("staff time", "Less HR administration", n(45, "people"), pct((0.10, 0.15, 0.20), "of their time"),
                    cad(100_000, "a year each")),
            benefit("staff time", "Access follows staff changes", n(2_200, "staff changes a year"), n(6, "hours each"),
                    pct((0.5, 0.7, 0.85), "removed"), cad(60, "an hour"))),
        not_counted="The security value of closing leaver access within an hour.",
        recommendation="Approve first: staff access depends on it"),
    "wp10": WorkPackage(
        start="2027-Q3", months=18, staff=16, partners=14,
        costs=(cost("ERP subscription during the build", n(1.5, "years"), cad(1.6e6, "a year")),
               cost("Extended maintenance on the old system", cad(700_000)), cost("Training", cad(300_000))),
        contingency=0.20, support=5,
        running=(cost("ERP subscription", cad(1.8e6)),),
        benefits=(
            benefit("cash", "Old finance system switched off", cad(3.2e6, "a year"), ramp=False),
            benefit("staff time", "Quicker close and less reconciliation", n(110, "people"),
                    pct((0.10, 0.18, 0.25), "of their time"), cad(110_000, "a year each")),
            benefit("cash", "Better buying", cad(260e6, "spend a year"), pct((0.003, 0.006, 0.008), "saved"))),
        not_counted="The risk of running finance on software without support.",
        recommendation="Approve in stages, with extended maintenance budgeted"),
    "wp11": WorkPackage(
        start="2027-Q1", months=36, staff=3, partners=1,
        costs=(cost("Architecture repository licence during the build", n(3, "years"), cad(120_000, "a year")),
               cost("Independent maturity assessments", n(4, "assessments"), cad(80_000, "each")),
               cost("Training for architects and domain architects", n(25, "people"), cad(6_000, "each"))),
        contingency=0.15, support=2,
        running=(cost("Architecture repository licence", cad(120_000)),
                 cost("Independent maturity assessment", cad(80_000))),
        benefits=(
            benefit("staff time", "Manual design checks replaced by automated ones", n(160, "reviews a year"),
                    n(50, "hours each"), pct((0.2, 0.35, 0.5), "automated"), cad(100, "an hour"), after=12),
            benefit("cash", "Less rework from late design changes", cad(25e6, "change spend a year after the programme"),
                    pct(0.10, "lost to rework"), pct((0.10, 0.20, 0.30), "avoided")),
            benefit("staff time", "Evidence for OSFI and auditors taken from the repository", n(8, "people"),
                    pct((0.2, 0.3, 0.4), "of their time"), cad(150_000, "a year each"), after=12)),
        not_counted="Better buying, which WP10 counts, and a lower chance of findings by OSFI. Rework avoided before 2030 "
                    "is not claimed.",
        recommendation="Fund stage 1 now and each later stage after an independent assessment. It roughly pays for "
                       "itself, and OSFI expects the framework anyway"),
}

CASE = BusinessCase("Larkwater Bank", FACTS, PACKAGES,
                    report="https://github.com/snegi26/archimate-industry-models/blob/main/industries/bank/dist/business-case.md")
