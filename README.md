# Data Engineering Medallion Architecture Project

A production-ready ETL pipeline implementing the **Medallion Architecture** (Bronze → Silver → Gold) for data transformation and analytics. This project demonstrates best practices in data engineering with clean, modular Python code and SQLite persistence.

## Project Overview

This project processes raw sales data through three layers:
- **Bronze Layer**: Raw, unprocessed data from source systems
- **Silver Layer**: Cleaned, validated, and deduplicated data
- **Gold Layer**: Aggregated, business-ready analytics data

## Project Structure

```
data-engineering-medallion-project/
│
├── data/
│   ├── bronze/
│   │   └── raw_sales.csv          # Raw source data
│   ├── silver/
│   │   └── cleaned_sales.csv      # Transformed, clean data
│   └── gold/
│       └── sales_summary.csv      # Business-ready summaries
│
├── scripts/
│   ├── extract.py                 # Data extraction module
│   ├── transform.py               # Data cleaning & aggregation
│   ├── load.py                    # SQLite persistence layer
│   └── main.py                    # ETL orchestration
│
├── database/
│   └── warehouse.db               # SQLite database
│
├── requirements.txt               # Python dependencies
└── README.md                      # This file
```

## Medallion Architecture Details

### 🥉 Bronze Layer (`data/bronze/`)
**Purpose**: Source of truth for raw data
- Contains unprocessed data exactly as received from source systems
- `raw_sales.csv` includes 60 records with quality issues (missing values, invalid dates, negative prices)
- Acts as an immutable historical record

### 🥈 Silver Layer (`data/silver/`)
**Purpose**: Clean, validated data ready for analysis
- Removes duplicates
- Standardizes column names (lowercase, trimmed)
- Converts data types appropriately
- Handles missing and invalid values
- Filters out data quality issues:
  - Missing quantity, zip_code, or order_date
  - Negative or zero prices
- Creates derived columns (e.g., total_amount)

### 🥇 Gold Layer (`data/gold/`)
**Purpose**: Business-ready aggregated metrics
- Summarizes cleaned data by product category
- Metrics include:
  - `total_orders`: Count of orders per category
  - `total_quantity_sold`: Sum of items sold
  - `total_revenue`: Total sales amount
- Optimized for reporting and analytics

## Setup Instructions

### 1. Prerequisites
- Python 3.7 or higher
- pip (Python package manager)

### 2. Install Dependencies
```bash
cd /path/to/project
pip install -r requirements.txt
```

### 3. Run the ETL Pipeline
```bash
python scripts/main.py
```

The script will:
1. Extract data from `data/bronze/raw_sales.csv`
2. Transform and validate data, saving to `data/silver/cleaned_sales.csv`
3. Aggregate data by category, saving to `data/gold/sales_summary.csv`
4. Load both silver and gold data into SQLite database (`database/warehouse.db`)

## Module Documentation

### `extract.py`
Handles data ingestion from source systems.

**Functions:**
- `extract_data(file_path)`: Reads CSV file into pandas DataFrame

### `transform.py`
Performs data cleaning, validation, and business logic transformations.

**Functions:**
- `transform_data(data_frame)`: Cleans raw data for Silver layer
  - Removes duplicates
  - Standardizes column names
  - Converts data types (quantity, price, order_date)
  - Removes null values and invalid records
  - Creates total_amount column
  
- `create_gold_summary(cleaned_data)`: Creates aggregated Gold layer data
  - Groups by product_category
  - Aggregates total orders, quantity sold, and revenue

### `load.py`
Persists transformed data to SQLite database.

**Functions:**
- `load_to_sqlite(data_frame, database_path, table_name)`: Writes DataFrame to SQLite table

### `main.py`
Orchestrates the complete ETL pipeline with proper error handling and logging.

## Data Sample

**Input (Bronze Layer - raw_sales.csv):**
```
order_id | customer_name | product_category | quantity | price | order_date | zip_code
1001     | Alice         | Electronics      | 2        | 499.99| 2026-03-01| 10001
1002     | Bob           | Clothing         | 1        | 79.99 | 2026-03-02| 10002
```

**Output (Gold Layer - sales_summary.csv):**
```
product_category | total_orders | total_quantity_sold | total_revenue
Electronics      | 9            | 13                  | 8627.90
Clothing         | 8            | 17                  | 1099.99
Home             | 7            | 25                  | 972.93
```

## Key Features

✅ **Modular Design**: Reusable functions for extract, transform, load  
✅ **Data Quality**: Comprehensive validation and error handling  
✅ **Type Safety**: Explicit data type conversions with error coercion  
✅ **Scalability**: Easy to adapt for larger datasets or cloud platforms  
✅ **Persistence**: SQLite database for data warehousing  
✅ **Console Output**: Clear pipeline execution feedback with print statements  
✅ **Production-Ready**: Clean, well-documented, industry-standard architecture  

## Dependencies

- **pandas** ≥ 1.3.0 - Data manipulation and analysis
- **numpy** ≥ 1.21.0 - Numerical computing
- **sqlite3** - Built-in Python module for database operations

## Output Files Generated

After running the pipeline:

1. **`data/silver/cleaned_sales.csv`** - 52 cleaned records from 60 raw records
2. **`data/gold/sales_summary.csv`** - Aggregated metrics by product category (8 categories)
3. **`database/warehouse.db`** - SQLite database with two tables:
   - `silver_sales` - Cleaned transaction data
   - `gold_sales_summary` - Aggregated category metrics

## Data Quality Rules Applied

The transform layer implements these validation rules:
- ✓ Quantity must be non-null and convertible to numeric
- ✓ Price must be positive (>0)
- ✓ Order date must be a valid date
- ✓ Zip code must be non-null
- ✓ No duplicate orders (based on full row)

## Future Enhancements

- [ ] Add unit tests and data validation tests
- [ ] Implement comprehensive logging with logging module
- [ ] Add configuration file support (.env or config.yaml)
- [ ] Data profiling and quality reporting
- [ ] Support for multiple source formats (JSON, Parquet)
- [ ] Incremental loading (CDC - Change Data Capture)
- [ ] Cloud deployment (AWS S3, Azure Data Lake, GCP BigQuery)
- [ ] Real-time streaming with Apache Kafka
- [ ] Data lineage tracking
- [ ] PySpark implementation for large-scale processing

## Quick Start Example

```bash
# Navigate to project root
cd /path/to/data-engineering-medallion-project

# Install dependencies
pip install -r requirements.txt

# Run the pipeline
python scripts/main.py
```

**Expected Output:**
- Console prints showing extracted, transformed, and loaded record counts
- Files created in `data/silver/` and `data/gold/`
- SQLite database with two tables: `silver_sales` and `gold_sales_summary`

## Contributing

When contributing to this project:
- Follow PEP 8 style guidelines
- Add docstrings to all functions
- Include data validation logic
- Test with sample data before committing
- Update README for significant changes

## License

MIT License - Feel free to use this project as a template for your own data engineering workflows.
