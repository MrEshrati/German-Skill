import unittest

from scripts import build_testdaf_mini_runner


class MiniRunnerAssetsTests(unittest.TestCase):
    def test_checked_in_runner_content_matches_the_learner_forms(self):
        self.assertEqual(
            build_testdaf_mini_runner.OUTPUT.read_text(encoding="utf-8"),
            build_testdaf_mini_runner.render(),
            "Run scripts/build_testdaf_mini_runner.py after editing the learner forms.",
        )
