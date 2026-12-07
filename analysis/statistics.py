# Simple grade stats for one selected subject

import pandas as pd


PASS_GRADE = 10
GRADE_COLUMNS = ("G1", "G2", "G3")


class StatisticsError(ValueError):
    """The grades cannot be used to calculate statistics."""


def validated_grades(data: pd.DataFrame) -> pd.DataFrame:
    """Return numeric grades after checking the three grade columns."""
    if data.empty:
        raise StatisticsError("There are no student rows to analyze.")

    try:
        grades = data.loc[:, GRADE_COLUMNS].apply(pd.to_numeric, errors="coerce")
    except KeyError as error:
        raise StatisticsError("The CSV needs G1, G2, and G3 grade columns.") from error

    if grades.isna().any().any() or ((grades < 0) | (grades > 20)).any().any():
        raise StatisticsError("G1, G2, and G3 must contain grades from 0 to 20 in every row.")

    return grades


def calculate_statistics(data: pd.DataFrame) -> dict:
    # calc avg n final-grade pass results for 1 CSV
    grades = validated_grades(data)

    passed = int((grades["G3"] >= PASS_GRADE).sum())
    total = len(grades)
    return {
        "average_g1": float(grades["G1"].mean()),
        "average_g2": float(grades["G2"].mean()),
        "average_g3": float(grades["G3"].mean()),
        "pass_rate": passed / total * 100,
        "passed": passed,
        "failed": total - passed,
    }
