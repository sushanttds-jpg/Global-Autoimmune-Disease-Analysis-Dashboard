"""Save the summary tables as CSV files in tables/, so the numbers can be inspected without plotting.

    python export_tables.py
"""

from pathlib import Path

import metrics

OUT_DIR = Path(__file__).resolve().parent / "tables"


def build_tables(df):
    df = metrics.add_outcome_columns(df)
    return {
        "by_disease": metrics.summarise_by_disease(df),
        "by_region": metrics.summarise_by_region(df),
        "published_check": metrics.compare_to_published(df),
    }


def main():
    OUT_DIR.mkdir(exist_ok=True)
    for name, table in build_tables(metrics.load_data()).items():
        path = OUT_DIR / f"{name}.csv"
        table.round(2).to_csv(path, index=False)
        print(f"saved {path.relative_to(OUT_DIR.parent)}")


if __name__ == "__main__":
    main()
