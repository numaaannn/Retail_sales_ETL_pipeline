"""Read the raw retail sales CSV into a Pandas DataFrame."""

from pathlib import Path

import pandas as pd


# __file__ is this file's path. parents[1] moves from src/ to the project root.
PROJECT_ROOT = Path(__file__).resolve().parents[1]
RAW_DATA_FILE = PROJECT_ROOT / "data" / "raw" / "retail_sales.csv"


def extract_sales_data(file_path: Path = RAW_DATA_FILE) -> pd.DataFrame:
    """Load the CSV at file_path and return its rows as a DataFrame."""
    if not file_path.exists():
        raise FileNotFoundError(f"Sales data file not found: {file_path}")

    return pd.read_csv(file_path)
