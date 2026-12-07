#Read CSV files using the UCI Student Performance format

from pathlib import Path
from typing import BinaryIO

import pandas as pd


EXPECTED_COLUMNS = (
    "school", "sex", "age", "address", "famsize", "Pstatus", "Medu", "Fedu",
    "Mjob", "Fjob", "reason", "guardian", "traveltime", "studytime",
    "failures", "schoolsup", "famsup", "paid", "activities", "nursery",
    "higher", "internet", "romantic", "famrel", "freetime", "goout",
    "Dalc", "Walc", "health", "absences", "G1", "G2", "G3",
)


class DataLoadError(ValueError):
    """The chosen file cannot be shown as a UCI Student Performance CSV."""


def load_uci_csv(source: str | Path | BinaryIO) -> pd.DataFrame:
    #Load local or uploaded semicolon-separated UCI CSV file
    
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
    return data
