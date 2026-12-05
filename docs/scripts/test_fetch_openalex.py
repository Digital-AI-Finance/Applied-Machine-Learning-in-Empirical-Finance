"""
Tests for the record clean-up in fetch_openalex.py (no network access).
"""

import unittest

from fetch_openalex import merge_duplicate_titles, normalize_title


class TestNormalizeTitle(unittest.TestCase):

    def test_case_and_punctuation_ignored(self):
        self.assertEqual(
            normalize_title("Performance Persistence of Dutch Pension Funds."),
            normalize_title("performance persistence of dutch pension funds"),
        )


class TestMergeDuplicateTitles(unittest.TestCase):

    def test_journal_version_kept_over_preprint(self):
        pubs = [
            {"id": "W1", "title": "Same Paper", "type": "preprint", "doi": "10.1/ssrn",
             "cited_by_count": 9, "year": 2010, "team_authors": ["Xiaohong Huang"]},
            {"id": "W2", "title": "Same paper", "type": "article", "doi": "10.1/journal",
             "cited_by_count": 3, "year": 2011, "team_authors": ["Joerg Osterrieder"]},
        ]
        merged = merge_duplicate_titles(pubs)
        self.assertEqual(len(merged), 1)
        self.assertEqual(merged[0]["id"], "W2")
        self.assertEqual(sorted(merged[0]["team_authors"]), ["Joerg Osterrieder", "Xiaohong Huang"])

    def test_relevant_flag_kept_if_any_version_relevant(self):
        pubs = [
            {"id": "W1", "title": "Same Paper", "type": "preprint", "ml_finance_relevant": False},
            {"id": "W2", "title": "Same Paper", "type": "preprint", "cited_by_count": 1},
        ]
        merged = merge_duplicate_titles(pubs)
        self.assertEqual(len(merged), 1)
        self.assertNotIn("ml_finance_relevant", merged[0])

    def test_distinct_titles_untouched(self):
        pubs = [{"id": "W1", "title": "A"}, {"id": "W2", "title": "B"}]
        self.assertEqual([p["id"] for p in merge_duplicate_titles(pubs)], ["W1", "W2"])


if __name__ == "__main__":
    unittest.main()
