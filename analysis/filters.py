# put filters on selecions
import pandas as pd
from analysis.statistics import PASS_GRADE, validated_grades


STUDY_TIME_OPTIONS = {
    "All": None,
    "Under 2 hours": 1,
    "2 to 5 hours": 2,
    "5 to 10 hours": 3,
    "Over 10 hours": 4,
}


class FilterError(ValueError):
    """A CSV field needed by a filter is invalid."""


def apply_filters(
    data: pd.DataFrame,
    *,
    school: str = "All",
    final_result: str = "All",
    study_time: int | None = None,
    absences: tuple[int, int] | None = None,
    past_failures: str = "All",
    school_support: str = "All",
    grade_change: str = "All",
) -> pd.DataFrame:
    #Return matching rows but keep original CSV row positions
    grades = validated_grades(data)
    numeric_fields = {}

    
    for field in ("studytime", "absences", "failures"):
        values = pd.to_numeric(data[field], errors="coerce")
        if values.isna().any() or (values < 0).any():
            raise FilterError(f"The {field} column needs valid nonnegative numbers in every row.")
        numeric_fields[field] = values

    matches = pd.Series(True, index=data.index)
    if school != "All":
        matches &= data["school"] == school
    
    if final_result == "Passed":
        matches &= grades["G3"] >= PASS_GRADE
    elif final_result == "Failed":
        matches &= grades["G3"] < PASS_GRADE
    
    if study_time is not None:
        matches &= numeric_fields["studytime"] == study_time
    
    if absences is not None:
        low, high = absences
        matches &= numeric_fields["absences"].between(low, high)
    
    if past_failures == "No past failures":
        matches &= numeric_fields["failures"] == 0
    elif past_failures == "One or more":
        matches &= numeric_fields["failures"] > 0
    
    if school_support != "All":
        matches &= data["schoolsup"].str.lower() == school_support.lower()

    change = grades["G3"] - grades["G1"]
    if grade_change == "Improved":
        matches &= change > 0
    elif grade_change == "No change":
        matches &= change == 0
    elif grade_change == "Declined":
        matches &= change < 0




    return data.loc[matches]
