# Check group sizes n passing threshold

import unittest

import pandas as pd

from analysis.compare import compare_groups


class CompareTests(unittest.TestCase):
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
