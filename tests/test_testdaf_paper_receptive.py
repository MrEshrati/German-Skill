import unittest

from scripts import build_testdaf_paper_receptive, build_testdaf_paper_review


class PaperReceptiveAssetsTests(unittest.TestCase):
    def test_review_keys_match_the_guides_and_current_candidate_inventories(self):
        self.assertEqual(
            build_testdaf_paper_review.OUTPUT.read_text(encoding="utf-8"),
            build_testdaf_paper_review.render(),
            "Rebuild the offline paper review keys after editing the coach guides.",
        )

    def test_runner_matches_the_candidate_sheets_and_phase_table(self):
        self.assertEqual(
            build_testdaf_paper_receptive.OUTPUT.read_text(encoding="utf-8"),
            build_testdaf_paper_receptive.render(),
            "Rebuild the offline paper data after editing its candidate sheets or timing.",
        )
