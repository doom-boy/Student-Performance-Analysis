#Check the pass/fail boundary n basic grade handling

import unittest

import pandas as pd

from analysis.statistics import StatisticsError, calculate_statistics


class StatisticsTests(unittest.TestCase):
    def test_nine_fails_and_ten_passes(self):
        data = pd.DataFrame({"G1": [8, 10], "G2": [9, 11], "G3": [9, 10]})
        result = calculate_statistics(data)

        self.assertEqual(result["failed"], 1)
        self.assertEqual(result["passed"], 1)
        self.assertEqual(result["pass_rate"], 50.0)
        self.assertEqual(result["average_g3"], 9.5)

    def test_invalid_grade_is_reported(self):
        data = pd.DataFrame({"G1": [10], "G2": [10], "G3": [21]})
        with self.assertRaises(StatisticsError):
            calculate_statistics(data)


if __name__ == "__main__":
    unittest.main()
