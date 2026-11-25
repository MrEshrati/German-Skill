import unittest

from scripts import build_testdaf_digital_review


class DigitalReviewAssetsTests(unittest.TestCase):
    def test_review_keys_match_the_guides_and_current_task_inventories(self):
        self.assertEqual(
            build_testdaf_digital_review.OUTPUT.read_text(encoding="utf-8"),
            build_testdaf_digital_review.render(),
            "Rebuild the digital review keys after editing the coach guides.",
        )
