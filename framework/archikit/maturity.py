"""Architecture maturity scorecard, scored with the Architecture Capability Maturity Model (ACMM).

ACMM comes from the US Department of Commerce. The Open Group presents it as an example in its guide to architecture
maturity models, so it is not a TOGAF requirement. An organisation states the level of each characteristic at the end
of each year, and why; this module turns that into elements, properties and the layout of the scorecard view.
The method is explained in framework/MATURITY.md.
"""
from dataclasses import dataclass

from .layout import box

LEVELS = {0: "None", 1: "Initial", 2: "Under development", 3: "Defined", 4: "Managed", 5: "Measured"}
NAMES = {
    "am_process": "Architecture process",
    "am_develop": "Architecture development",
    "am_business": "Business linkage",
    "am_senior": "Senior management involvement",
    "am_units": "Operating unit participation",
    "am_comms": "Architecture communication",
    "am_security": "IT security",
    "am_govern": "Architecture governance",
    "am_invest": "IT investment and acquisition",
}


@dataclass(frozen=True)
class Characteristic:
    """One of the nine ACMM characteristics, as one organisation scores it."""
    levels: tuple   # the level at the end of each year of the scorecard
    today: str      # what holds it at its present level
    evidence: str   # what the assessor must see at the target level
    reason: str     # why the target is this level and not another


class Scorecard:
    """The nine characteristics of one organisation over the years of its roadmap."""

    def __init__(self, years, characteristics):
        if set(characteristics) != set(NAMES):
            raise ValueError(f"score exactly these characteristics: {', '.join(NAMES)}")
        for key, c in characteristics.items():
            if len(c.levels) != len(years):
                raise ValueError(f"{key}: needs one level for each of {len(years)} years")
            if any(level not in LEVELS for level in c.levels) or list(c.levels) != sorted(c.levels):
                raise ValueError(f"{key}: levels run from 0 to 5 and a plan never lowers one")
        self.years, self.characteristics = tuple(years), characteristics

    def at(self, year):
        i = self.years.index(year)
        return [c.levels[i] for c in self.characteristics.values()]

    def mean(self, year):
        """First ACMM scoring method: the weighted mean, here with equal weights."""
        return sum(self.at(year)) / len(NAMES)

    def share(self, year, level):
        """Second ACMM scoring method, cumulative: the share of characteristics at this level or above."""
        return sum(x >= level for x in self.at(year)) / len(NAMES)

    def claimed(self, year):
        """The level the organisation may claim: the one that every characteristic has reached."""
        return min(self.at(year))

    def elements(self):
        """Element key -> (type, name, documentation) for the scorecard, the whole practice and each characteristic."""
        first, last = self.years[0], self.years[-1]
        return {
            "bo_acmm": ("BusinessObject", "Architecture maturity scorecard (ACMM)",
                        "Nine characteristics, scored separately every year. The claimed level is the one that all nine have "
                        "reached. ACMM comes from the US Department of Commerce, and The Open Group presents it as an example. "
                        f"The levels for {first} are estimates until the independent baseline assessment."),
            "as_practice": ("Assessment",
                            f"Architecture practice: level {self.claimed(first)}, aiming for level {self.claimed(last)}",
                            f"The nine characteristics together. Mean {self.mean(first):.1f} at the end of {first} and "
                            f"{self.mean(last):.1f} at the end of {last}."),
            **{key: ("Assessment", f"{NAMES[key]}: level {c.levels[0]} to {c.levels[-1]}", f"{c.today} {c.reason}")
               for key, c in self.characteristics.items()},
        }

    def properties(self):
        """Element key -> properties, to merge into a segment's PROPERTIES."""
        found = {key: {
            **{f"ACMM level, end of {year}": str(level) for year, level in zip(self.years, c.levels)},
            "Holding it back today": c.today,
            "Evidence for the target level": c.evidence,
            "Why this target": c.reason,
        } for key, c in self.characteristics.items()}
        found["bo_acmm"] = {
            f"ACMM result, end of {year}":
                f"Level {self.claimed(year)} claimed; mean {self.mean(year):.1f}; "
                + ", ".join(f"{self.share(year, level):.0%} at level {level} or above" for level in (2, 3, 4))
            for year in self.years}
        return found


def scorecard_nodes(evidence, assessor, process, outcome):
    """Layout of the scorecard view: each characteristic beside the element that supplies its evidence.

    evidence maps a characteristic to an element key. The canvas needs a height of 615.
    """
    def x(column):
        return 30 + column * 232

    upper, lower = list(NAMES)[:5], list(NAMES)[5:]
    return ([box(evidence[key], x(i), 20, 212, 60) for i, key in enumerate(upper)]
            + [box("as_practice", 10, 115, 1180, 265,
                   [box(key, x(i), 155, 212, 90) for i, key in enumerate(upper)]
                   + [box(key, x(i), 270, 212, 90) for i, key in enumerate(lower)])]
            + [box(evidence[key], x(i), 415, 212, 85) for i, key in enumerate(lower)]
            + [box("bo_acmm", x(4), 415, 212, 85), box(process, x(4), 535, 212, 60),
               box(assessor, x(3), 535, 212, 60), box(outcome, x(2), 535, 212, 60)])
