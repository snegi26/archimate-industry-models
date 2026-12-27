import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from archikit.maturity import NAMES, Characteristic, Scorecard  # noqa: E402


def scorecard(**levels):
    """Two years at levels 2 and 3, except for the characteristics given."""
    return Scorecard((2027, 2028), {k: Characteristic(levels.get(k, (2, 3)), "today", "evidence", "reason") for k in NAMES})


class ScorecardTest(unittest.TestCase):
    def test_one_weak_characteristic_sets_the_claimed_level(self):
        card = scorecard(am_units=(1, 2))
        self.assertEqual([card.claimed(y) for y in card.years], [1, 2])
        self.assertAlmostEqual(card.mean(2028), 26 / 9)
        self.assertAlmostEqual(card.share(2028, 3), 8 / 9)

    def test_properties_state_each_year(self):
        found = scorecard(am_security=(3, 4)).properties()
        self.assertEqual(found["am_security"]["ACMM level, end of 2028"], "4")
        self.assertTrue(found["bo_acmm"]["ACMM result, end of 2027"].startswith("Level 2 claimed; mean 2.1; 100% at level 2"))

    def test_bad_scores_are_refused(self):
        for levels in ((3, 2), (2,), (5, 6)):
            with self.subTest(levels=levels), self.assertRaises(ValueError):
                scorecard(am_govern=levels)
        with self.assertRaises(ValueError):
            Scorecard((2027,), {})


if __name__ == "__main__":
    unittest.main()
