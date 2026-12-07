# Small checks for load

from io import BytesIO
from pathlib import Path
import unittest

from analysis.load_data import DataLoadError, EXPECTED_COLUMNS, load_uci_csv


DATA_DIR = Path(__file__).resolve().parents[1] / "data"


class LoadDataTests(unittest.TestCase):
    def test_built_in_files_load(self):
        for filename in ("student-mat.csv", "student-por.csv"):
            with self.subTest(filename=filename):
                data = load_uci_csv(DATA_DIR / filename)
                self.assertGreater(len(data), 0)
                self.assertEqual(tuple(data.columns), EXPECTED_COLUMNS)

    def test_uploaded_uci_csv_loads_without_saving(self):
        sample = (";".join(EXPECTED_COLUMNS) + "\n" + ";".join(["1"] * len(EXPECTED_COLUMNS))).encode()
        data = load_uci_csv(BytesIO(sample))
        self.assertEqual(len(data), 1)

    def test_other_csv_is_rejected(self):
        with self.assertRaises(DataLoadError):
            load_uci_csv(BytesIO(b"name,grade\nSam,90\n"))


if __name__ == "__main__":
    unittest.main()
