import sys
import unittest
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import metrics


def tiny():
    """Two regions, two diseases, round numbers so the answers are easy to check."""
    return pd.DataFrame({
        'Disease': ['A', 'A', 'B', 'B'],
        'Region': ['North', 'South', 'North', 'South'],
        'Estimated_Cases_Thousands': [1000, 3000, 2000, 2000],
        'Survival_Rate_Pct': [90, 70, 80, 60],
        'Mortality_Rate_Pct': [10, 30, 20, 40],
        'Avg_Diagnosis_Delay_Years': [1.0, 5.0, 2.0, 6.0],
        'Female_Pct': [50, 70, 60, 80],
    })


class TestOutcomeColumns(unittest.TestCase):
    def test_saved_and_lost_thousands(self):
        out = metrics.add_outcome_columns(tiny())
        self.assertEqual(out['Survived_Thousands'].tolist(), [900.0, 2100.0, 1600.0, 1200.0])
        self.assertEqual(out['Died_Thousands'].tolist(), [100.0, 900.0, 400.0, 800.0])

    def test_does_not_change_the_input(self):
        df = tiny()
        metrics.add_outcome_columns(df)
        self.assertNotIn('Survived_Thousands', df.columns)

    def test_saved_plus_lost_equals_cases(self):
        out = metrics.add_outcome_columns(metrics.load_data())
        total = out['Survived_Thousands'] + out['Died_Thousands']
        self.assertTrue(((total - out['Estimated_Cases_Thousands']).abs() < 0.2).all())


class TestByDisease(unittest.TestCase):
    def test_totals_and_averages(self):
        out = metrics.summarise_by_disease(metrics.add_outcome_columns(tiny())).set_index('Disease')
        self.assertEqual(out.loc['A', 'Total_Cases'], 4000)
        self.assertEqual(out.loc['A', 'Avg_Survival'], 80)   # simple mean of 90 and 70
        self.assertEqual(out.loc['B', 'Avg_Delay'], 4.0)
        self.assertEqual(out.loc['B', 'Total_Survived'], 2800)
        self.assertEqual(out.loc['B', 'Total_Died'], 1200)

    def test_real_data_has_five_diseases(self):
        out = metrics.summarise_by_disease(metrics.add_outcome_columns(metrics.load_data()))
        self.assertEqual(len(out), 5)


class TestByRegion(unittest.TestCase):
    def test_sorted_smallest_first(self):
        out = metrics.summarise_by_region(metrics.add_outcome_columns(tiny()))
        self.assertEqual(out['Region'].tolist(), ['North', 'South'])   # 3000 < 5000
        self.assertEqual(out['Total_Cases'].tolist(), [3000, 5000])

    def test_averages(self):
        out = metrics.summarise_by_region(tiny()).set_index('Region')
        self.assertEqual(out.loc['South', 'Avg_Survival'], 65)
        self.assertEqual(out.loc['North', 'Avg_Delay'], 1.5)


class TestGlobalSummary(unittest.TestCase):
    def setUp(self):
        self.g = metrics.global_summary(metrics.add_outcome_columns(tiny()))

    def test_totals(self):
        self.assertEqual(self.g['total_cases'], 8000)
        self.assertEqual(self.g['total_survived'], 5800)
        self.assertEqual(self.g['total_died'], 2200)

    def test_global_survival_is_weighted_by_cases(self):
        self.assertAlmostEqual(self.g['global_survival'], 72.5)

    def test_female_share_is_weighted_not_a_plain_mean(self):
        # (50*1000 + 70*3000 + 60*2000 + 80*2000) / 8000 = 67.5; the plain mean is 65
        self.assertAlmostEqual(self.g['female_share'], 67.5)

    def test_best_and_worst_regions(self):
        self.assertEqual(self.g['best_region'], 'North')
        self.assertEqual(self.g['worst_region'], 'South')
        self.assertEqual(self.g['fastest_region'], 'North')
        self.assertEqual(self.g['slowest_region'], 'South')

    def test_matches_the_published_readme_numbers(self):
        g = metrics.global_summary(metrics.add_outcome_columns(metrics.load_data()))
        self.assertEqual(round(g['global_survival'], 1), 83.5)
        self.assertEqual(round(g['female_share'], 1), 66.5)
        self.assertEqual((g['worst_region'], g['best_region']), ('Africa', 'Europe'))


class TestComparePublished(unittest.TestCase):
    def test_difference_is_relative_to_published(self):
        df = pd.DataFrame({'Disease': ['Multiple Sclerosis'] * 2,
                           'Estimated_Cases_Thousands': [1400, 1540]})   # 2,940 vs 2,800
        out = metrics.compare_to_published(df).set_index('Disease')
        self.assertEqual(out.loc['Multiple Sclerosis', 'difference_pct'], 5.0)

    def test_lupus_is_the_one_far_from_published(self):
        out = metrics.compare_to_published(metrics.load_data()).set_index('Disease')
        self.assertGreater(out.loc['Lupus (SLE)', 'difference_pct'], 40)
        others = out.drop('Lupus (SLE)')['difference_pct'].abs()
        self.assertTrue((others <= 10).all())


class TestWeightedSurvival(unittest.TestCase):
    def test_matches_the_stacked_bars(self):
        out = metrics.summarise_by_disease(metrics.add_outcome_columns(metrics.load_data()))
        expected = out['Total_Survived'] / (out['Total_Survived'] + out['Total_Died']) * 100
        self.assertTrue(((out['Weighted_Survival'] - expected).abs() < 0.1).all())


if __name__ == "__main__":
    unittest.main()
