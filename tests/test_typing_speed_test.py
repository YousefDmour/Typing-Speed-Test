import unittest

from typing_speed_test import calculate_metrics


class CalculateMetricsTests(unittest.TestCase):
    def test_counts_words_per_minute_and_character_accuracy(self):
        wpm, accuracy = calculate_metrics("one two three", "one two", 30)

        self.assertEqual(wpm, 4)
        self.assertAlmostEqual(accuracy, 100)

    def test_empty_attempt_has_zero_speed_and_full_accuracy(self):
        self.assertEqual(calculate_metrics("sample text", "", 10), (0, 100.0))

    def test_incorrect_and_extra_characters_reduce_accuracy(self):
        _, accuracy = calculate_metrics("cat", "car!", 60)

        self.assertEqual(accuracy, 50)

    def test_zero_elapsed_time_is_safe(self):
        wpm, _ = calculate_metrics("hello world", "hello", 0)

        self.assertEqual(wpm, 60)


if __name__ == "__main__":
    unittest.main()
