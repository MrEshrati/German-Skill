import unittest

from scripts import build_testdaf_paper_receptive


class PaperReceptiveAssetsTests(unittest.TestCase):
    def test_runner_matches_the_candidate_sheets_and_phase_table(self):
        self.assertEqual(
            build_testdaf_paper_receptive.OUTPUT.read_text(encoding="utf-8"),
            build_testdaf_paper_receptive.render(),
            "Rebuild the offline paper data after editing its candidate sheets or timing.",
        )
