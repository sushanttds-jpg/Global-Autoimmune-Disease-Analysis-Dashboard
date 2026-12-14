"""Calculations behind the dashboard, kept free of plotting so they can be tested."""

from pathlib import Path

import pandas as pd

DATA_PATH = Path(__file__).resolve().parent / "autoimmune_global.csv"


def load_data(path=DATA_PATH):
    return pd.read_csv(path)


def add_outcome_columns(df):
    """Add how many thousand patients survived and how many were lost, per row."""
    df = df.copy()
    df['Saved_Thousands'] = (df['Estimated_Cases_Thousands'] * df['Survival_Rate_Pct'] / 100).round(1)
    df['Lost_Thousands'] = (df['Estimated_Cases_Thousands'] * df['Mortality_Rate_Pct'] / 100).round(1)
    return df


def summarise_by_disease(df):
    """One row per disease: cases, average survival, average delay, patients saved and lost."""
    return df.groupby('Disease').agg(
        Total_Cases=('Estimated_Cases_Thousands', 'sum'),
        Avg_Survival=('Survival_Rate_Pct', 'mean'),
        Avg_Delay=('Avg_Diagnosis_Delay_Years', 'mean'),
        Total_Saved=('Saved_Thousands', 'sum'),
        Total_Lost=('Lost_Thousands', 'sum'),
    ).reset_index()


def summarise_by_region(df):
    """One row per region: cases, average survival and average delay, smallest region first."""
    return df.groupby('Region').agg(
        Total_Cases=('Estimated_Cases_Thousands', 'sum'),
        Avg_Survival=('Survival_Rate_Pct', 'mean'),
        Avg_Delay=('Avg_Diagnosis_Delay_Years', 'mean'),
    ).reset_index().sort_values('Total_Cases', ascending=True)
