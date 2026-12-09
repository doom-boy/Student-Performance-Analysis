#Read CSV files using the UCI Student Performance format

from pathlib import Path
from typing import BinaryIO
import pandas as pd


EXPECTED_COLUMNS = (
    "school", 
    "sex", 
    "age", 
    "address", 
    "famsize", 
    "Pstatus", 
    "Medu", 
    "Fedu",
    "Mjob", 
    "Fjob", 
    "reason", 
    "guardian", 
    "traveltime", 
    "studytime",
    "failures", 
    "schoolsup", 
    "famsup", 
    "paid", 
    "activities", 
    "nursery",
    "higher", 
    "internet", 
    "romantic", 
    "famrel", 
    "freetime", 
    "goout",
    "Dalc", 
    "Walc", 
    "health", 
    "absences", 
    "G1", 
    "G2", 
    "G3",
)




class DataLoadError(ValueError):
    """The chosen file cannot be shown as a UCI Student Performance CSV."""



def load_uci_csv(source: str | Path | BinaryIO) -> pd.DataFrame:

    
    try:
        data = pd.read_csv(source, sep=";")
    except (OSError, UnicodeError, pd.errors.ParserError, ValueError) as error:
        raise DataLoadError(f"Could not read CSV: {error}") from error

    if tuple(data.columns) != EXPECTED_COLUMNS:
        raise DataLoadError(
            "This CSV needs the same columns, in the same order, as the included UCI files."
        )
    
    if data.empty:
        raise DataLoadError("This CSV has no student rows.")
    for field, minimum, maximum in (("G1", 0, 20), ("G2", 0, 20), ("G3", 0, 20),
                                    ("studytime", 1, 4), ("failures", 0, 4), ("absences", 0, 93)):
        values = pd.to_numeric(data[field], errors="coerce")
        if values.isna().any() or (~values.between(minimum, maximum)).any() or (values % 1 != 0).any():
            raise DataLoadError(f"Column {field} needs whole numbers from {minimum} to {maximum} in every row.")
    
    if not data["school"].isin(("GP", "MS")).all():
        raise DataLoadError("Column school must contain GP or MS in every row.")
    
    if not data["schoolsup"].isin(("yes", "no")).all():
        raise DataLoadError("Column schoolsup must contain yes or no in every row.")
    return data
