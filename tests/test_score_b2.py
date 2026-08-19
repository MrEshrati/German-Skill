import importlib.util
import pathlib
import unittest


ROOT = pathlib.Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("score_b2", ROOT / "scripts" / "score_b2.py")
score_b2 = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(score_b2)


class OsdScoringTests(unittest.TestCase):
    def test_clear_pass(self):
        result = score_b2.score_osd(16, 15, 24, 24)
        self.assertTrue(result["overall"]["pass"])
        self.assertEqual(result["overall"]["grade"], "good")

    def test_clear_fail(self):
        result = score_b2.score_osd(8, 9, 12, 14)
        self.assertFalse(result["written"]["pass"])
        self.assertFalse(result["oral"]["pass"])

    def test_high_total_does_not_rescue_subtest(self):
        result = score_b2.score_osd(9, 20, 30, 30)
        self.assertEqual(result["overall"]["points"], 89)
        self.assertFalse(result["overall"]["pass"])

    def test_exact_boundary_and_oral_zero_mutation(self):
        self.assertTrue(score_b2.score_osd(10, 10, 22, 18)["overall"]["pass"])
        self.assertFalse(score_b2.score_osd(10, 10, 22, 18, oral_global_zero=True)["oral"]["pass"])


class GoetheScoringTests(unittest.TestCase):
    def test_clear_pass(self):
        result = score_b2.score_goethe(24, 21, 72, 76)
        self.assertTrue(result["all_four_pass"])

    def test_clear_fail(self):
        result = score_b2.score_goethe(15, 14, 55, 52)
        self.assertFalse(any(module["pass"] for module in result["modules"].values()))

    def test_no_compensatory_total(self):
        result = score_b2.score_goethe(30, 30, 100, 59)
        self.assertFalse(result["modules"]["speaking"]["pass"])
        self.assertFalse(result["all_four_pass"])
        self.assertIsNone(result["overall_total"])

    def test_exact_receptive_boundary(self):
        result = score_b2.score_goethe(18, 17, 60, 60)
        self.assertTrue(result["modules"]["reading"]["pass"])
        self.assertFalse(result["modules"]["listening"]["pass"])

    def test_single_module(self):
        result = score_b2.score_goethe(reading_raw=18)
        self.assertEqual(list(result["modules"]), ["reading"])
        self.assertTrue(result["modules"]["reading"]["pass"])
        self.assertIsNone(result["all_four_pass"])


class TelcScoringTests(unittest.TestCase):
    def test_clear_pass(self):
        result = score_b2.score_telc(60, 21, 60, 39, 60)
        self.assertTrue(result["overall"]["pass"])
        self.assertEqual(result["overall"]["grade"], "good")

    def test_clear_fail(self):
        result = score_b2.score_telc(40, 18, 40, 21, 30)
        self.assertFalse(result["overall"]["pass"])

    def test_high_total_does_not_rescue_oral(self):
        result = score_b2.score_telc(75, 30, 75, 45, 44)
        self.assertEqual(result["overall"]["points"], 269)
        self.assertFalse(result["overall"]["pass"])

    def test_high_oral_does_not_rescue_written(self):
        result = score_b2.score_telc(75, 30, 17.5, 12, 75)
        self.assertEqual(result["written"]["points"], 134.5)
        self.assertFalse(result["overall"]["pass"])

    def test_exact_boundary(self):
        result = score_b2.score_telc(45, 15, 45, 30, 45)
        self.assertEqual(result["written"]["points"], 135)
        self.assertTrue(result["overall"]["pass"])
        self.assertEqual(result["overall"]["grade"], "sufficient")


class InputValidationTests(unittest.TestCase):
    def test_out_of_range_is_rejected(self):
        with self.assertRaises(ValueError):
            score_b2.score_osd(21, 10, 22, 18)

    def test_telc_unattainable_subscore_is_rejected(self):
        with self.assertRaises(ValueError):
            score_b2.score_telc(45.5, 15, 45, 30, 45)

    def test_telc_unattainable_writing_total_is_rejected(self):
        with self.assertRaises(ValueError):
            score_b2.score_telc(45, 15, 45, 36, 45)

    def test_telc_unattainable_speaking_total_is_rejected(self):
        with self.assertRaises(ValueError):
            score_b2.score_telc(45, 15, 45, 30, 74)

    def test_goethe_fractional_raw_count_is_rejected(self):
        with self.assertRaises(ValueError):
            score_b2.score_goethe(reading_raw=17.5)

    def test_nonfinite_input_is_rejected(self):
        with self.assertRaises(ValueError):
            score_b2.score_osd("NaN", 10, 22, 18)

    def test_goethe_requires_one_module(self):
        with self.assertRaises(ValueError):
            score_b2.score_goethe()


if __name__ == "__main__":
    unittest.main()
