import unittest
from io import StringIO

from app.core.constants import CANONICAL_CATEGORIES
from scripts.profile_gaps import EXPORT, SCOPES, SNAPSHOT, TARGETS, report


def matrix():
    return [f"{name}-cancer,{category},,,0,0"
            for name in TARGETS for category in CANONICAL_CATEGORIES]


def check(rows, header=SNAPSHOT):
    return report(StringIO("\n".join([header] + rows)))["scopes"]


class ProfileGapsTest(unittest.TestCase):
    def test_scopes_and_grouping(self):
        rows = matrix()
        rows.remove("breast-cancer,screening,,,0,0")
        rows.extend(["breast-cancer,screening,US,nci-us,1,1",
                     "breast-cancer,screening,GLOBAL,who-global,0,1"])
        scopes = check(rows)
        self.assertEqual(scopes["commercial_observed"]["target_records"], 1)
        nc = scopes["noncommercial_projected"]
        self.assertEqual(nc["target_records"], 2)
        self.assertEqual(nc["conditional_absent_count"], 23)
        self.assertEqual(nc["core_absent_count"], 48)

    def test_export_and_alternatives(self):
        rows = [scope + "," + row[:-2] for scope in SCOPES for row in matrix()]
        for category in ("signs", "symptoms", "survival"):
            key = "COMMERCIAL,lung-cancer," + category
            rows[rows.index(key + ",,,0")] = key + ",US,a|b,1"
        scopes = check(rows, EXPORT)
        self.assertEqual(scopes["commercial_export"]["core_absent_count"], 47)
        self.assertEqual(scopes["commercial_export"]["conditional_absent_count"], 23)
        self.assertEqual(scopes["noncommercial_export"]["target_records"], 0)

    def test_incomplete_or_duplicate(self):
        rows = matrix()
        for broken in [rows[:-1], rows + rows[:1], rows[37:], []]:
            with self.assertRaises(ValueError):
                check(broken)

    def test_invalid_input(self):
        for suffix in ("US,a,-1,0", "US,a,1.0,0", "US,,1,1", "US,a,1", "US,a|a,1,1"):
            with self.assertRaises(ValueError):
                check(matrix() + ["lung-cancer,overview," + suffix])
        with self.assertRaises(ValueError):
            check(matrix(), "unknown")

    def test_reordered_citation_group(self):
        with self.assertRaises(ValueError):
            check(matrix() + ["lung-cancer,overview,US,a|b,1,1",
                              "lung-cancer,overview,US,b|a,1,1"])
