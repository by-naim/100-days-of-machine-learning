from collections import Counter
from datetime import date
import unittest
import xml.etree.ElementTree as ET
from unittest.mock import patch

from scripts import contribution_graph as graph


class ContributionGraphTests(unittest.TestCase):
    def setUp(self):
        self.email = "214638213+by-naim@users.noreply.github.com"

    def test_identity_and_filters(self):
        self.assertTrue(graph.owner_address(self.email))
        self.assertFalse(graph.owner_address("unrelated@example.org"))
        self.assertFalse(graph.owner_address("123+by-naim@users.noreply.github.com"))
        self.assertTrue(graph.eligible("a", self.email, "Naim", "Naim", "Study", {"lesson.ipynb"}))
        self.assertFalse(graph.eligible("a", self.email, "Naim", "github-actions[bot]", "Study", {"lesson.ipynb"}))
        self.assertFalse(graph.eligible("a", self.email, "Naim", "Naim", "chore(graph): update", {"README.md"}))
        self.assertFalse(graph.eligible("a", self.email, "Naim", "Naim", "chore(assistant): organize pipeline drafts", {"lesson.ipynb"}))
        self.assertFalse(graph.eligible("a", self.email, "Naim", "Naim", "update", graph.GENERATED_FILES))
        self.assertFalse(graph.eligible(next(iter(graph.EXCLUDED_SHAS)), self.email, "Naim", "Naim", "update", {"README.md"}))

    def test_local_date_range_and_no_other_repo_or_merge(self):
        def record(sha, when, email=self.email):
            return "\0".join((sha, when, email, "Naim", "Naim", "Study")) + "\0"
        end = date(2026, 12, 25)
        records = (
            record("a", "2026-12-24T18:01:00+00:00") +
            record("b", "2026-12-24T17:59:00+00:00") +
            record("old", "2025-12-25T17:59:00+00:00") +
            record("foreign", "2026-12-25T00:00:00+06:00", "someone@example.org")
        )
        with patch.object(graph, "git", side_effect=[records.encode(), b"notebook.ipynb\0", b"README.md\0"]) as git:
            self.assertEqual(graph.collect("main", end), Counter({end: 1, date(2026, 12, 24): 1}))
            self.assertEqual(git.call_count, 3)
            self.assertIn("--no-merges", git.call_args_list[0].args)
            self.assertIn("main", git.call_args_list[0].args)

    def test_exact_365_cells_both_themes(self):
        day = date(2026, 12, 25)
        for theme in graph.PALETTES:
            xml = ET.fromstring(graph.render(Counter({day: 8}), day, theme))
            cells = [x for x in xml.iter() if x.get("data-date")]
            self.assertEqual(len(cells), 365)
            self.assertEqual(len({c.get("data-date") for c in cells}), 365)
            self.assertEqual(cells[-1].get("data-date"), day.isoformat())
            self.assertEqual(cells[-1].get("fill"), graph.PALETTES[theme][-1][-1])
            self.assertEqual(cells[0].get("fill"), graph.PALETTES[theme][-1][0])
            self.assertLess(float(cells[-1].get("x")) + 10, 770)

    def test_intensity_levels(self):
        self.assertEqual([graph.level(i) for i in [0, 1, 2, 3, 4, 5, 6, 20]], [0, 1, 2, 2, 3, 3, 4, 4])


if __name__ == "__main__":
    unittest.main()
