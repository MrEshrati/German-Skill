import unittest

from scripts import build_testdaf_digital_speaking


class DigitalSpeakingAssetsTests(unittest.TestCase):
    def test_runner_matches_the_current_candidate_sheets_and_phase_table(self):
        self.assertEqual(
            build_testdaf_digital_speaking.OUTPUT.read_text(encoding="utf-8"),
            build_testdaf_digital_speaking.render(),
            "Rebuild the offline speaking data after editing its source sheets.",
        )
