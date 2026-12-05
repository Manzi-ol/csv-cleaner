import tempfile
import unittest
from pathlib import Path

from csv_cleaner import clean_rows, drop_columns, normalize_header, read_csv, write_csv


class CsvCleanerTests(unittest.TestCase):
    def test_normalize_header(self):
        self.assertEqual(
            normalize_header([" First Name ", "E-mail/Address", "Total  Score"]),
            ["first_name", "e_mail_address", "total_score"],
        )

    def test_trims_and_drops_blank_rows(self):
        rows = clean_rows([[" a ", " b "], ["", "  "], ["c", "d"]])
        self.assertEqual(rows, [["a", "b"], ["c", "d"]])

    def test_dedupes_after_trimming(self):
        rows = clean_rows([["a", "b"], [" a", "b "], ["c", "d"]])
        self.assertEqual(rows, [["a", "b"], ["c", "d"]])

    def test_keeps_duplicates_when_asked(self):
        rows = clean_rows([["a"], ["a"]], dedupe=False)
        self.assertEqual(rows, [["a"], ["a"]])

    def test_drop_columns(self):
        rows = drop_columns([["a", "b", "c"], ["1", "2", "3"]], [2])
        self.assertEqual(rows, [["a", "c"], ["1", "3"]])

    def test_round_trip_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            source = Path(tmp) / "in.csv"
            target = Path(tmp) / "out.csv"
            write_csv(source, [["x ", " y"], ["x", "y"], ["", ""]])
            rows = clean_rows(read_csv(source))
            write_csv(target, rows)
            self.assertEqual(read_csv(target), [["x", "y"]])


if __name__ == "__main__":
    unittest.main()