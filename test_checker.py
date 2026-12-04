import unittest
from checker import score_length, score_char_types, is_common, rate_password

class TestChecker(unittest.TestCase):

    def test_length_short(self):
        self.assertEqual(score_length("abc"), 0)

    def test_length_medium(self):
        self.assertEqual(score_length("password"), 1)

    def test_length_long(self):
        self.assertEqual(score_length("correct-horse-battery"), 2)

    def test_char_types_all(self):
        self.assertEqual(score_char_types("Abc123!"), 4)

    def test_char_types_lowercase_only(self):
        self.assertEqual(score_char_types("abc"), 1)

    def test_common_password_detected(self):
        self.assertTrue(is_common("Password"))

    def test_strong_password_not_common(self):
        self.assertFalse(is_common("Tr0ub4dor&3"))

    def test_rate_common_is_very_weak(self):
        self.assertEqual(rate_password("password"), "Very weak")

    def test_rate_good(self):
        self.assertEqual(rate_password("Abc123!"), "Good")

if __name__ == "__main__":
    unittest.main()