"""Check ranking ties and source row labels."""

import unittest

import pandas as pd

from analysis.rankings import calculate_rankings


class RankingsTests(unittest.TestCase):
    def test_equal_final_grades_share_rank(self):
        data = pd.DataFrame({"G1": [8, 9, 10], "G2": [8, 9, 10], "G3": [10, 9, 10]})
        rankings = calculate_rankings(data)

        self.assertEqual(rankings["Rank"].tolist(), [1, 1, 3])
        self.assertEqual(rankings["Student row"].tolist(), [1, 3, 2])
        self.assertEqual(rankings["G3"].tolist(), [10, 10, 9])


if __name__ == "__main__":
    unittest.main()
