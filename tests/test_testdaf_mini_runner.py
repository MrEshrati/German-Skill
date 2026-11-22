from pathlib import Path
import shutil
import tempfile
import unittest
from unittest import mock

from scripts import build_testdaf_mini_runner


class MiniRunnerAssetsTests(unittest.TestCase):
    def test_checked_in_runner_content_matches_the_learner_forms(self):
        self.assertEqual(
            build_testdaf_mini_runner.OUTPUT.read_text(encoding="utf-8"),
            build_testdaf_mini_runner.render(),
            "Run scripts/build_testdaf_mini_runner.py after editing the learner forms.",
        )

    def test_material_id_changes_only_for_the_form_with_a_changed_recording(self):
        with tempfile.TemporaryDirectory() as directory:
            assets = Path(directory)
            for source in build_testdaf_mini_runner.ASSETS.glob("testdaf-mini-*"):
                if source.is_file():
                    shutil.copyfile(source, assets / source.name)
            with mock.patch.object(build_testdaf_mini_runner, "ASSETS", assets):
                first = build_testdaf_mini_runner.read_form("A")
                second = build_testdaf_mini_runner.read_form("B")
                (assets / first["listening"]["track"]).write_bytes(b"replacement recording")
                self.assertNotEqual(first["materialId"], build_testdaf_mini_runner.read_form("A")["materialId"])
                self.assertEqual(second["materialId"], build_testdaf_mini_runner.read_form("B")["materialId"])
