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
