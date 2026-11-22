import unittest

from scripts import build_testdaf_digital_listening


class DigitalListeningAssetsTests(unittest.TestCase):
    def test_runner_matches_the_current_candidate_sheets_and_phase_table(self):
        self.assertEqual(
            build_testdaf_digital_listening.OUTPUT.read_text(encoding="utf-8"),
            build_testdaf_digital_listening.render(),
            "Rebuild the offline digital listening data after editing its source sheets.",
        )
