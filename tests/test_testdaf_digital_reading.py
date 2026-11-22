import unittest

from scripts import build_testdaf_digital_reading


class DigitalReadingAssetsTests(unittest.TestCase):
    def test_runner_matches_the_current_candidate_sheets_and_phase_table(self):
        self.assertEqual(
            build_testdaf_digital_reading.OUTPUT.read_text(encoding="utf-8"),
            build_testdaf_digital_reading.render(),
            "Rebuild the offline digital reading data after editing its source sheets.",
        )
