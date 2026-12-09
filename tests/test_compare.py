# Check group sizes n passing threshold

import unittest

import pandas as pd

from analysis.compare import compare_groups


class CompareTests(unittest.TestCase):
    def test_study_time_groups_follow_hour_order(self):
        data = pd.DataFrame({
            "studytime": [4, 2, 1, 3],
            "G1": [10] * 4, "G2": [10] * 4, "G3": [10] * 4,
        })
        result = compare_groups(data, "Weekly study time")
        self.assertEqual(result["Group"].tolist(), [
            "Under 2 hours", "2 to 5 hours", "5 to 10 hours", "Over 10 hours"
        ])

    def test_group_results_use_final_grade_and_show_size(self):
        data = pd.DataFrame({
            "school": ["GP", "GP", "MS"],
            "G1": [10, 10, 10], "G2": [10, 10, 10], "G3": [9, 10, 20],
        })
        result = compare_groups(data, "School").set_index("Group")
        self.assertEqual(result.loc["GP", "Students"], 2)
        self.assertEqual(result.loc["GP", "Average G3"], 9.5)
        self.assertEqual(result.loc["GP", "Pass rate"], 50.0)
        self.assertEqual(result.loc["MS", "Pass rate"], 100.0)


if __name__ == "__main__":
    unittest.main()
