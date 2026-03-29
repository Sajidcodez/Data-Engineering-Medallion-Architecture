import pandas as pd

def transform_data(data_frame):
    """
    Cleans and standardizes the raw sales data.
    """

    # Make a copy so we do not accidentally modify the original DataFrame
    cleaned_data = data_frame.copy()

    # Standardize column names
    cleaned_data.columns = cleaned_data.columns.str.strip().str.lower()

    # Remove duplicate rows
    cleaned_data = cleaned_data.drop_duplicates()

    # Convert quantity to numeric
    cleaned_data["quantity"] = pd.to_numeric(cleaned_data["quantity"], errors="coerce")

    # Convert price to numeric
    cleaned_data["price"] = pd.to_numeric(cleaned_data["price"], errors="coerce")

    # Convert order_date to datetime
    cleaned_data["order_date"] = pd.to_datetime(cleaned_data["order_date"], errors="coerce")

    # Remove rows where quantity is missing
    cleaned_data = cleaned_data.dropna(subset=["quantity"])

    # Remove rows where zip_code is missing
    cleaned_data = cleaned_data.dropna(subset=["zip_code"])

    # Remove rows where order_date is invalid
    cleaned_data = cleaned_data.dropna(subset=["order_date"])

    # Remove rows where price is negative or zero
    cleaned_data = cleaned_data[cleaned_data["price"] > 0]

    # Convert quantity to integer after cleaning
    cleaned_data["quantity"] = cleaned_data["quantity"].astype(int)

    # Create a total_amount column
    cleaned_data["total_amount"] = cleaned_data["quantity"] * cleaned_data["price"]

    return cleaned_data


def create_gold_summary(cleaned_data):
    """
    Creates a business-ready summary table from the cleaned silver data.
    """
    gold_summary = cleaned_data.groupby("product_category", as_index=False).agg(
        total_orders=("order_id", "count"),
        total_quantity_sold=("quantity", "sum"),
        total_revenue=("total_amount", "sum")
    )

    return gold_summary
