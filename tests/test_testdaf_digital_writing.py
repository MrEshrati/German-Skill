import unittest

from scripts import build_testdaf_digital_writing


class DigitalWritingAssetsTests(unittest.TestCase):
    def test_runner_matches_the_current_candidate_sheets_and_phase_table(self):
        self.assertEqual(
            build_testdaf_digital_writing.OUTPUT.read_text(encoding="utf-8"),
            build_testdaf_digital_writing.render(),
            "Rebuild the offline digital writing data after editing its source sheets.",
        )
