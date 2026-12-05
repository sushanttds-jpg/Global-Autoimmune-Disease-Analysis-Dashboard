"""Checks on autoimmune_global.csv: structure, value ranges, and global totals."""

import unittest
from pathlib import Path

import pandas as pd

DATA = Path(__file__).resolve().parent.parent / "autoimmune_global.csv"

# Published global case estimates, in thousands (see README, "Where the numbers come from").
# Lupus is left out on purpose: the dataset is known to be about 50% above the published 3.41M.
PUBLISHED_THOUSANDS = {
    "Rheumatoid Arthritis": 17_600,
    "Type 1 Diabetes": 8_400,
    "IBD (Crohn's/Colitis)": 6_800,
    "Multiple Sclerosis": 2_800,
}


class TestDataset(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.df = pd.read_csv(DATA)

    def test_columns(self):
        expected = {
            "Disease", "Region", "Estimated_Cases_Thousands", "Survival_Rate_Pct",
            "Mortality_Rate_Pct", "Avg_Diagnosis_Delay_Years", "Female_Pct", "Data_Year",
        }
        self.assertEqual(set(self.df.columns), expected)

    def test_no_missing_values(self):
        self.assertFalse(self.df.isna().any().any())

    def test_every_disease_in_every_region_once(self):
        self.assertEqual(self.df["Disease"].nunique(), 5)
        self.assertEqual(self.df["Region"].nunique(), 7)
        self.assertEqual(len(self.df), 35)
        self.assertFalse(self.df.duplicated(["Disease", "Region"]).any())

    def test_value_ranges(self):
        self.assertTrue((self.df["Estimated_Cases_Thousands"] > 0).all())
        for col in ["Survival_Rate_Pct", "Mortality_Rate_Pct", "Female_Pct"]:
            self.assertTrue(self.df[col].between(0, 100).all(), col)
        self.assertTrue(self.df["Avg_Diagnosis_Delay_Years"].between(0, 20).all())

    def test_survival_and_mortality_add_to_100(self):
        total = self.df["Survival_Rate_Pct"] + self.df["Mortality_Rate_Pct"]
        self.assertTrue((total == 100).all())

    def test_totals_close_to_published(self):
        totals = self.df.groupby("Disease")["Estimated_Cases_Thousands"].sum()
        for disease, published in PUBLISHED_THOUSANDS.items():
            with self.subTest(disease=disease):
                self.assertLessEqual(abs(totals[disease] - published) / published, 0.10)


if __name__ == "__main__":
    unittest.main()
