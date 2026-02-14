import unittest
from analyze_growth_trends import analyze_growth_trends

class TestAnalyzeGrowthTrends(unittest.TestCase):
    """Unit tests for the analyze_growth_trends function."""

    def test_basic_positive_numbers(self):
        """It should correctly square and sort positive integers."""
        self.assertEqual(
            analyze_growth_trends([1, 2, 3, 4]),
            [1, 4, 9, 16]
        )

    def test_including_zero(self):
        """It should correctly square and sort values including zero."""
        self.assertEqual(
            analyze_growth_trends([0, 2, 4]),
            [0, 4, 16]
        )

    def test_negative_numbers(self):
        """It should correctly square and sort negative integers."""
        self.assertEqual(
            analyze_growth_trends([-1, -2, -3]),
            [1, 4, 9]
        )

    def test_empty_list(self):
        """It should return an empty list when given an empty list."""
        self.assertEqual(
            analyze_growth_trends([]),
            []
        )

    def test_single_value(self):
        """It should correctly square and sort a single-element list."""
        self.assertEqual(
            analyze_growth_trends([5]),
            [25]
        )

    def test_mixed_values(self):
        """It should correctly square and sort mixed negative, zero, and positive values."""
        self.assertEqual(
            analyze_growth_trends([-3, 0, 2]),
            [0, 4, 9]
        )

if __name__ == "__main__":
    unittest.main()
