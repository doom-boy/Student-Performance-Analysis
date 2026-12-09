# Rank rows in subject by final grade
import pandas as pd
from analysis.statistics import validated_grades


def calculate_rankings(data: pd.DataFrame) -> pd.DataFrame:
    # Return final grade rank w original CSV row labels
    
    grades = validated_grades(data)
    rankings = grades.copy()
    
    rankings.insert(0, "Student row", grades.index + 1)
    rankings.insert(0, "Rank", grades["G3"].rank(method="min", ascending=False).astype(int))
    
    return rankings.sort_values(["Rank", "Student row"]).reset_index(drop=True)
