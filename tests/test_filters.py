# Check combined filters, empty matches, n CSV row labels

import unittest

import pandas as pd

from analysis.filters import apply_filters
from analysis.rankings import calculate_rankings


class FilterTests(unittest.TestCase):
    def setUp(self):
        self.data = pd.DataFrame({
            "school": ["GP", "GP", "MS", "GP"],
            "G1": [8, 12, 10, 9],
            "G2": [9, 11, 10, 10],
            "G3": [10, 9, 10, 8],
            "studytime": [2, 2, 3, 2],
            "absences": [2, 3, 2, 7],
            "failures": [0, 1, 0, 0],
            "schoolsup": ["yes", "no", "yes", "yes"],
        })

    def test_combined_filters_update_rankings_and_preserve_row(self):
        selected = apply_filters(
            self.data, school="GP", final_result="Passed", study_time=2,
            absences=(0, 3), past_failures="No past failures",
            school_support="Yes", grade_change="Improved",
        )
        self.assertEqual(selected.index.tolist(), [0])
        self.assertEqual(calculate_rankings(selected)["Student row"].tolist(), [1])

    def test_no_matches_returns_empty_table(self):
        selected = apply_filters(self.data, school="MS", final_result="Failed")
        self.assertTrue(selected.empty)

    def test_filtered_row_label_is_original_csv_row(self):
        selected = apply_filters(self.data, final_result="Failed", past_failures="One or more")
        self.assertEqual(calculate_rankings(selected)["Student row"].tolist(), [2])


if __name__ == "__main__":
    unittest.main()
