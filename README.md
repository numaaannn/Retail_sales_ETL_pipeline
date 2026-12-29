# Retail Sales ETL Pipeline & Power BI Dashboard

A Python data pipeline that turns raw supermarket transaction data into a cleaned dataset, a SQLite database, SQL summaries, and an interactive Power BI report.

## Project overview

This project follows the ETL process:

```text
Kaggle CSV → Extract → Transform and validate → Load to CSV + SQLite → Analyze with SQL and Power BI
```

The pipeline uses Pandas to clean the source data, saves the cleaned rows to `data/processed/retail_sales_clean.csv`, and replaces the `sales` table in `data/processed/retail_sales.db` each time it runs.

## Dashboard

Open [`Retail_sales_ETL_Dashboard.pbix`](Retail_sales_ETL_Dashboard.pbix) with Power BI Desktop. The report includes sales by branch, city, and product line, units sold by product line, transactions by payment method, a monthly sales trend, KPI cards, and a branch slicer.

The report uses the cleaned CSV export. To refresh it after rerunning the pipeline, open the PBIX in Power BI Desktop and refresh the data. If Power BI asks for a file location, select `data/processed/retail_sales_clean.csv` inside this project folder.

## Project structure

```text
retail-sales-etl/
├── data/
│   ├── raw/
│   │   └── retail_sales.csv              # Source Kaggle data
│   └── processed/
│       ├── retail_sales_clean.csv        # Clean output for Power BI
│       └── retail_sales.db               # SQLite database, table: sales
├── logs/
│   └── etl.log                           # Pipeline run details and errors
├── sql/
│   └── analysis.sql                      # Example business analysis queries
├── src/
│   ├── extract.py                        # Reads the source CSV
│   ├── transform.py                      # Cleans and validates rows
│   ├── load.py                           # Writes CSV and SQLite outputs
│   └── main.py                           # Runs the ETL steps in order
├── Retail_sales_ETL_Dashboard.pbix       # Power BI report
├── requirements.txt
├── .gitignore
└── README.md
```

## Requirements

- Python 3.10 or newer
- Power BI Desktop (only needed to open or refresh the dashboard)
- The source CSV at `data/raw/retail_sales.csv`

## Setup (Windows PowerShell)

From the project folder, create a virtual environment and install the Python dependency:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

## Run the pipeline

```powershell
.\.venv\Scripts\python.exe src\main.py
```

The command prints the raw and clean row counts and a sample of the cleaned data. It writes the CSV and SQLite database under `data/processed/`, and records run information in `logs/etl.log`.

## What the transformation does

`src/transform.py` normalizes column names, removes duplicate rows, converts sales, quantity, unit price, and date to usable types, removes rows missing key fields, and filters out invalid negative sales/price or non-positive quantity values.

## Run the SQL analysis

Open `data/processed/retail_sales.db` in a SQLite viewer or database extension, then run the statements in [`sql/analysis.sql`](sql/analysis.sql). They report overall sales, sales by branch, payment method totals and counts, and sales and units by product line.

## Sample results

The included 1,000-row dataset produced these results:

- Total sales: **322,966.75**
- Average sales per transaction: **322.97**
- Highest branch sales: **Giza — 110,568.71**
- Top product-line sales: **Food and beverages — 56,144.84**
- Most units sold by product line: **Electronic accessories — 971**
- Most transactions by payment method: **Ewallet — 345**
- Highest payment-method sales total: **Cash — 112,206.57**

Results can change if the source data or cleaning rules change.

## Data source

The sample is the [Kaggle Supermarket Sales dataset](https://www.kaggle.com/datasets/faresashraf1001/supermarket-sales). Keep the CSV at `data/raw/retail_sales.csv` so the pipeline can find it.
