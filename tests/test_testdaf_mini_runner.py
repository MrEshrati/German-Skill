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

    def test_checked_in_keys_match_the_private_guide(self):
        self.assertEqual(
            build_testdaf_mini_runner.KEY_OUTPUT.read_text(encoding="utf-8"),
            build_testdaf_mini_runner.render_keys(),
            "Run scripts/build_testdaf_mini_runner.py after editing the receptive key.",
        )

    def test_listening_key_rejects_more_than_two_false_statements(self):
        with tempfile.TemporaryDirectory() as directory:
            guide = Path(directory) / "key.md"
            original = build_testdaf_mini_runner.KEY_SOURCE.read_text(encoding="utf-8")
            guide.write_text(original.replace("| 1 | nein |", "| 1 | ja |", 1), encoding="utf-8")
            with mock.patch.object(build_testdaf_mini_runner, "KEY_SOURCE", guide):
                with self.assertRaisesRegex(ValueError, "two false listening statements in Form A"):
                    build_testdaf_mini_runner.render_keys()

    def test_material_id_changes_only_for_the_form_with_a_changed_recording(self):
        with tempfile.TemporaryDirectory() as directory:
            assets = Path(directory)
            for source in build_testdaf_mini_runner.ASSETS.glob("testdaf-mini-*"):
                if source.is_file():
                    shutil.copyfile(source, assets / source.name)
            with mock.patch.object(build_testdaf_mini_runner, "ASSETS", assets):
                labels = ("A", "B", "C")
                original = {label: build_testdaf_mini_runner.read_form(label) for label in labels}
                self.assertEqual(len({form["materialId"] for form in original.values()}), len(labels))
                for edited_label in labels:
                    with self.subTest(form=edited_label):
                        track = assets / original[edited_label]["listening"]["track"]
                        saved = track.read_bytes()
                        track.write_bytes(b"replacement recording")
                        try:
                            for label in labels:
                                new_id = build_testdaf_mini_runner.read_form(label)["materialId"]
                                self.assertEqual(new_id == original[label]["materialId"], label != edited_label)
                        finally:
                            track.write_bytes(saved)
