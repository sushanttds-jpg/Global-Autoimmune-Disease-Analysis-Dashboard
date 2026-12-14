import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import export_tables
import metrics


class TestBuildTables(unittest.TestCase):
    def test_three_tables_with_expected_sizes(self):
        tables = export_tables.build_tables(metrics.load_data())
        self.assertEqual(set(tables), {"by_disease", "by_region", "published_check"})
        self.assertEqual(len(tables["by_disease"]), 5)
        self.assertEqual(len(tables["by_region"]), 7)
        self.assertEqual(len(tables["published_check"]), 5)

    def test_no_missing_values(self):
        for name, table in export_tables.build_tables(metrics.load_data()).items():
            with self.subTest(table=name):
                self.assertFalse(table.isna().any().any())


if __name__ == "__main__":
    unittest.main()
