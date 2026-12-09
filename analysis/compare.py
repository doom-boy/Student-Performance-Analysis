# Summarize final grades for groups of students

import pandas as pd
from analysis.statistics import PASS_GRADE, validated_grades


GROUP_FIELDS = {"School": "school", "Weekly study time": "studytime", "Extra school support": "schoolsup"}

STUDY_LABELS = {1: "Under 2 hours", 2: "2 to 5 hours", 3: "5 to 10 hours", 4: "Over 10 hours"}



def compare_groups(data: pd.DataFrame, group_name: str) -> pd.DataFrame:
    
    # Count students n calc final grade results for each group

    grades = validated_grades(data)
    field = GROUP_FIELDS[group_name]
    groups = data[field].copy()

    if field == "studytime":
        groups = pd.to_numeric(groups, errors="coerce").map(STUDY_LABELS).fillna("Unknown")
    elif field == "schoolsup":
        groups = groups.str.title()


    summary_data = pd.DataFrame({
        "Group": groups,
        "Final grade": grades["G3"],
        "Passed": grades["G3"] >= PASS_GRADE,
    })
    
    result = summary_data.groupby("Group", dropna=False, sort=False).agg(
        Students=("Final grade", "size"),
        **{"Average G3": ("Final grade", "mean"), "Pass rate": ("Passed", "mean")},
    ).reset_index()
    result["Pass rate"] *= 100
    
    if field == "studytime":
        order = {label: position for position, label in enumerate(STUDY_LABELS.values())}
        result = result.sort_values(
            "Group", key=lambda labels: labels.map(order).fillna(len(order))
        ).reset_index(drop=True)
    return result
