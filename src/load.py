"""Save cleaned retail sales data into a local SQLite database."""

import sqlite3
from pathlib import Path

import pandas as pd


PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATABASE_FILE = PROJECT_ROOT / "data" / "processed" / "retail_sales.db"
CLEAN_CSV_FILE = PROJECT_ROOT / "data" / "processed" / "retail_sales_clean.csv"


def load_sales_data(sales_data: pd.DataFrame, db_path: Path = DATABASE_FILE) -> None:
    """Replace the SQLite sales table with the provided cleaned data."""
    sales_data.to_csv(CLEAN_CSV_FILE, index=False)

    with sqlite3.connect(db_path) as connection:
        sales_data.to_sql("sales", connection, if_exists="replace", index=False)

    print(f"Saved cleaned CSV to {CLEAN_CSV_FILE}")
    print(f"Loaded {len(sales_data)} rows into {db_path}")
