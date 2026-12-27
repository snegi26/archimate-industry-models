"""Business case: one entry per work package, each figure built from assumptions. See framework/BUSINESS-CASE.md."""
from archikit.business_case import BusinessCase, WorkPackage, benefit, cad, cost, n, pct

FACTS = ["100,000 requests a year (sample)."]

PACKAGES = {
    "wp_1": WorkPackage(
        start="2027-Q1", months=6, staff=4, partners=2,
        costs=(cost("Service platform during the build", cad(100_000)),),
        contingency=0.15, support=1,
        running=(cost("Service platform", cad(120_000)),),
        benefits=(
            benefit("staff time", "Requests handled online", n(100_000, "requests a year"),
                    pct((0.3, 0.5, 0.6), "moved online"), cad(12, "each")),),
        not_counted="Happier customers.",
        recommendation="Approve"),
}

CASE = BusinessCase("Starter", FACTS, PACKAGES, report="https://example.com/business-case.md")
