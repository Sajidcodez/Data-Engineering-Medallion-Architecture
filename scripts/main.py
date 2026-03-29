from pathlib import Path

from extract import extract_data
from transform import transform_data, create_gold_summary
from load import load_to_sqlite


def main():
    # Base project folder = parent of the scripts folder
    project_root = Path(__file__).resolve().parent.parent

    # File paths
    raw_file_path = project_root / "data" / "bronze" / "raw_sales.csv"
    silver_file_path = project_root / "data" / "silver" / "cleaned_sales.csv"
    gold_file_path = project_root / "data" / "gold" / "sales_summary.csv"
    database_path = project_root / "database" / "warehouse.db"

    # Make sure output folders exist
    silver_file_path.parent.mkdir(parents=True, exist_ok=True)
    gold_file_path.parent.mkdir(parents=True, exist_ok=True)
    database_path.parent.mkdir(parents=True, exist_ok=True)

    # Step 1: Extract raw data
    raw_data = extract_data(raw_file_path)
    print("Raw data loaded successfully.")
    print(raw_data)
    print()

    # Step 2: Transform raw data into silver layer
    cleaned_data = transform_data(raw_data)
    cleaned_data.to_csv(silver_file_path, index=False)
    print("Silver layer created successfully.")
    print(cleaned_data)
    print()

    # Step 3: Create gold summary layer
    gold_summary = create_gold_summary(cleaned_data)
    gold_summary.to_csv(gold_file_path, index=False)
    print("Gold layer created successfully.")
    print(gold_summary)
    print()

    # Step 4: Load both silver and gold data into SQLite
    load_to_sqlite(cleaned_data, database_path, "silver_sales")
    load_to_sqlite(gold_summary, database_path, "gold_sales_summary")
    print("Data loaded into SQLite successfully.")


if __name__ == "__main__":
    main()
