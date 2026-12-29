"""Save cleaned retail sales data into a local SQLite database."""

import sqlite3
from pathlib import Path

import pandas as pd


PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATABASE_FILE = PROJECT_ROOT / "data" / "processed" / "retail_sales.db"


def load_sales_data(sales_data: pd.DataFrame, db_path: Path = DATABASE_FILE) -> None:
    """Replace the SQLite sales table with the provided cleaned data."""
    with sqlite3.connect(db_path) as connection:
        sales_data.to_sql("sales", connection, if_exists="replace", index=False)

    print(f"Loaded {len(sales_data)} rows into {db_path}")
