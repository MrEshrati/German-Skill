import unittest

from scripts import build_testdaf_paper_productive


class PaperProductiveAssetsTests(unittest.TestCase):
    def test_runner_matches_the_candidate_sheets_and_phase_table(self):
        self.assertEqual(
            build_testdaf_paper_productive.OUTPUT.read_text(encoding="utf-8"),
            build_testdaf_paper_productive.render(),
            "Rebuild the offline paper writing and speaking data after source edits.",
        )
