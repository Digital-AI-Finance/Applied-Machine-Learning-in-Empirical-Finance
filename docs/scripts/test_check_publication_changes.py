"""
Tests for check_publication_changes.py (no network access).
"""

import unittest

from check_publication_changes import compare, is_unusual


def snapshot(titles, generated="2026-01-01 00:00:00", citations=0):
    return {
        "generated": generated,
        "statistics": {"total_citations": citations},
        "publications": [{"title": t} for t in titles],
    }


class TestCompare(unittest.TestCase):

    def test_only_timestamp_changed_is_no_change(self):
        result = compare(snapshot(["A"], "2026-01-01"), snapshot(["A"], "2026-02-01"))
        self.assertFalse(result["changed"])
        self.assertFalse(is_unusual(result))

    def test_new_titles_are_ordinary(self):
        result = compare(snapshot(["A"]), snapshot(["A", "B", "C"]))
        self.assertTrue(result["changed"])
        self.assertEqual(result["added"], ["B", "C"])
        self.assertFalse(is_unusual(result))

    def test_citation_update_is_change(self):
        result = compare(snapshot(["A"], citations=1), snapshot(["A"], citations=2))
        self.assertTrue(result["changed"])
        self.assertFalse(is_unusual(result))

    def test_removed_title_is_unusual(self):
        result = compare(snapshot(["A", "B"]), snapshot(["A"]))
        self.assertEqual(result["removed"], ["B"])
        self.assertTrue(is_unusual(result))

    def test_many_new_titles_are_unusual(self):
        new_titles = ["A"] + [f"New {i}" for i in range(11)]
        result = compare(snapshot(["A"]), snapshot(new_titles))
        self.assertTrue(is_unusual(result, max_new=10))

    def test_title_case_change_is_not_removal(self):
        result = compare(snapshot(["Same Paper"]), snapshot(["same paper."]))
        self.assertEqual(result["removed"], [])
        self.assertEqual(result["added"], [])


if __name__ == "__main__":
    unittest.main()
