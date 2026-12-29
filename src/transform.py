import pandas as pd

def transform_sales_data(raw_data: pd.DataFrame) -> pd.DataFrame:
    data = raw_data.copy()

    data.columns = (
        data.columns.str.strip()
        .str.lower()
        .str.replace(r"[^a-z0-9]+", "_", regex=True)
        .str.strip("_")
    )

    data = data.drop_duplicates()

    data["sales"] = pd.to_numeric(data["sales"], errors="coerce")
    data["quantity"] = pd.to_numeric(data["quantity"], errors="coerce")
    data["unit_price"] = pd.to_numeric(data["unit_price"], errors="coerce")
    data["date"] = pd.to_datetime(data["date"], format="mixed", errors="coerce")
    data = data.dropna(subset=["invoice_id", "date", "sales", "quantity", "unit_price"])
    data = data[(data["quantity"] > 0) & (data["unit_price"] >= 0) & (data["sales"] >= 0)]

    return data
