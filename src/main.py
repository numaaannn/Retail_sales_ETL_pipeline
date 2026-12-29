"""Run the retail sales ETL pipeline."""

import logging
from pathlib import Path

from extract import extract_sales_data
from load import load_sales_data
from transform import transform_sales_data


PROJECT_ROOT = Path(__file__).resolve().parents[1]
LOG_FILE = PROJECT_ROOT / "logs" / "etl.log"

logging.basicConfig(
    filename=LOG_FILE,
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s",
)


def main() -> None:
    logging.info("Pipeline started")
    try:
        raw_sales = extract_sales_data()
        sales = transform_sales_data(raw_sales)
        load_sales_data(sales)

        logging.info("Pipeline complete: extracted %s rows and kept %s clean rows", len(raw_sales), len(sales))
        print(f"Extracted {len(raw_sales)} raw rows.")
        print(f"Kept {len(sales)} clean rows after transformation.")
        print("Columns:", ", ".join(sales.columns))
        print("\nFirst five rows:")
        print(sales.head().to_string(index=False))
    except Exception:
        logging.exception("Pipeline failed")
        raise


if __name__ == "__main__":
    main()
