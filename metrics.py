"""Calculations behind the dashboard, kept free of plotting so they can be tested."""

from pathlib import Path

import pandas as pd

DATA_PATH = Path(__file__).resolve().parent / "autoimmune_global.csv"


def load_data(path=DATA_PATH):
    return pd.read_csv(path)


def add_outcome_columns(df):
    """Add how many thousand patients survived and how many died, per row."""
    df = df.copy()
    df['Survived_Thousands'] = (df['Estimated_Cases_Thousands'] * df['Survival_Rate_Pct'] / 100).round(1)
    df['Died_Thousands'] = (df['Estimated_Cases_Thousands'] * df['Mortality_Rate_Pct'] / 100).round(1)
    return df


def summarise_by_disease(df):
    """One row per disease: cases, survival, delay, patients who survived and died.

    Avg_Survival is a plain average over regions. Weighted_Survival counts each region
    by its number of cases, so it matches Total_Survived / Total_Cases.
    """
    out = df.groupby('Disease').agg(
        Total_Cases=('Estimated_Cases_Thousands', 'sum'),
        Avg_Survival=('Survival_Rate_Pct', 'mean'),
        Avg_Delay=('Avg_Diagnosis_Delay_Years', 'mean'),
        Total_Survived=('Survived_Thousands', 'sum'),
        Total_Died=('Died_Thousands', 'sum'),
    ).reset_index()
    out['Weighted_Survival'] = out['Total_Survived'] / out['Total_Cases'] * 100
    return out


def summarise_by_region(df):
    """One row per region: cases, average survival and average delay, smallest region first."""
    return df.groupby('Region').agg(
        Total_Cases=('Estimated_Cases_Thousands', 'sum'),
        Avg_Survival=('Survival_Rate_Pct', 'mean'),
        Avg_Delay=('Avg_Diagnosis_Delay_Years', 'mean'),
    ).reset_index().sort_values('Total_Cases', ascending=True)


def global_summary(df):
    """Headline numbers for the whole dataset. Expects the outcome columns to be added."""
    total_cases = df['Estimated_Cases_Thousands'].sum()
    total_survived = df['Survived_Thousands'].sum()
    total_died = df['Died_Thousands'].sum()

    regions = df.groupby('Region').agg(
        survival=('Survival_Rate_Pct', 'mean'),
        delay=('Avg_Diagnosis_Delay_Years', 'mean'),
    )
    # A plain average of percentages would count a small group like a big one,
    # so the female share is weighted by the number of cases.
    female_share = (df['Female_Pct'] * df['Estimated_Cases_Thousands']).sum() / total_cases

    return {
        'total_cases': total_cases,
        'total_survived': total_survived,
        'total_died': total_died,
        'global_survival': total_survived / total_cases * 100,
        'female_share': female_share,
        'best_region': regions['survival'].idxmax(),
        'worst_region': regions['survival'].idxmin(),
        'fastest_region': regions['delay'].idxmin(),
        'slowest_region': regions['delay'].idxmax(),
        'region_survival': regions['survival'],
        'region_delay': regions['delay'],
    }


# Published global case estimates in thousands (sources are in the README,
# "Where the numbers come from").
PUBLISHED_THOUSANDS = {
    'Rheumatoid Arthritis': 17_600,
    'Type 1 Diabetes': 8_400,
    "IBD (Crohn's/Colitis)": 6_800,
    'Multiple Sclerosis': 2_800,
    'Lupus (SLE)': 3_410,
}


def compare_to_published(df):
    """Dataset case totals next to the published estimate, with the percentage difference."""
    totals = df.groupby('Disease')['Estimated_Cases_Thousands'].sum()
    out = pd.DataFrame({'dataset': totals, 'published': pd.Series(PUBLISHED_THOUSANDS)})
    out['difference_pct'] = ((out['dataset'] - out['published']) / out['published'] * 100).round(1)
    return out.reset_index(names='Disease')
