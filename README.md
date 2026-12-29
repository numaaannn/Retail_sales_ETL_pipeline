# Retail Sales ETL Pipeline

A beginner-friendly Python project that reads supermarket sales from CSV, cleans and validates the rows with Pandas, stores them in SQLite, and provides SQL business summaries.

## Project flow

```text
data/raw/retail_sales.csv -> extract -> transform -> SQLite -> SQL analysis
```

## Setup

Run these commands from the project folder in PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

## Run the pipeline

```powershell
.\.venv\Scripts\python.exe src\main.py
```

The cleaned data is written to `data/processed/retail_sales.db`, in the `sales` table. Run details are written to `logs/etl.log`.

## Run SQL analysis

Open `data/processed/retail_sales.db` with a SQLite tool or extension, then run the queries in `sql/analysis.sql`. They summarize overall sales, branch sales, product-line sales and units, and payment methods.

## Source data

The sample CSV is the Kaggle Supermarket Sales dataset: <https://www.kaggle.com/datasets/faresashraf1001/supermarket-sales>.
