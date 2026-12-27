"""Checks of the business case arithmetic against figures worked out by hand.

Usage: python -m unittest discover framework/tests
"""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from archikit.business_case import (CAUTIOUS, FAVOURABLE, BusinessCase, WorkPackage, benefit, cad, cost, n, pct,  # noqa: E402
                                    present_value)


def package(**changes):
    values = dict(
        start="2027-Q1", months=12, staff=1, partners=1, costs=(cost("Licence", cad(448_000)),), contingency=0.0,
        support=0, running=(cost("Hosting", cad(100_000)),),
        benefits=(benefit("cash", "Contract ends", n(100, "units"), cad((4_000, 6_000, 8_000), "each"), ramp=False),),
        not_counted="", recommendation="")
    return WorkPackage(**{**values, **changes})


def case(*packages):
    return BusinessCase("Test", [], {f"wp{i}": p for i, p in enumerate(packages, 1)}, report="")


class BusinessCaseTest(unittest.TestCase):
    def test_amounts(self):
        p = package()
        self.assertAlmostEqual(p.investment(), 12 * 14_000 + 12 * 32_000 + 448_000)  # CAD 1.0m
        self.assertAlmostEqual(p.annual_benefit(), 600_000)
        self.assertAlmostEqual(p.investment(CAUTIOUS), 1.3e6)
        self.assertAlmostEqual(p.investment(FAVOURABLE), 0.9e6)

    def test_contingency_is_added_to_the_whole_build(self):
        self.assertAlmostEqual(package(contingency=0.2).investment(), 1.2e6)

    def test_net_present_value_by_hand(self):
        by_hand = -1e6 / 1.07 ** 0.5 + sum(500_000 / 1.07 ** (year + 0.5) for year in range(1, 10))
        self.assertAlmostEqual(case(package()).npv(key="wp1"), by_hand, places=2)

    def test_payback_counts_from_the_start_of_the_work(self):
        self.assertEqual(case(package()).payback("wp1"), "3.0 years")  # one year to build, two to earn CAD 1.0m
        self.assertEqual(case(package(start="2029-Q1")).payback("wp1"), "3.0 years")
        self.assertEqual(case(package(benefits=())).payback("wp1"), "Not within the window")

    def test_benefits_ramp_up_and_arrive_late_in_the_cautious_case(self):
        p = package(benefits=(benefit("cash", "Saving", cad(100.0)),))
        self.assertEqual([p.benefit_rate(q) for q in (3, 4, 8, 12)], [0, 50, 80, 100])
        self.assertEqual([p.benefit_rate(q, CAUTIOUS) for q in (5, 6)], [0, 50])

    def test_break_even_share_brings_the_value_to_zero(self):
        c = case(package())
        gains, spend = zip(*c.packages["wp1"].flows())
        share = c.break_even("wp1")
        self.assertAlmostEqual(present_value([g * share - s for g, s in zip(gains, spend)], 0.07), 0, places=4)

    def test_stress_test_raises_the_build_cost_and_cuts_the_benefits(self):
        by_hand = -1.45e6 / 1.07 ** 0.5 + sum((600_000 * 0.44 - 100_000) / 1.07 ** (year + 0.5) for year in range(1, 10))
        self.assertAlmostEqual(case(package()).stress_npv(), by_hand, delta=0.05e6)  # totals add up rounded rows

    def test_total_equals_the_rows_shown(self):
        c = case(package(contingency=0.04), package(contingency=0.04))
        self.assertAlmostEqual(c.investment(), 2 * 1.0e6)

    def test_unknown_benefit_kind_is_refused(self):
        with self.assertRaises(ValueError):
            benefit("magic", "Free money", pct(1, ""))


if __name__ == "__main__":
    unittest.main()
