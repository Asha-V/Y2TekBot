# Y2TekBot
AI-Based Crypto Bot Trading Platform
# Y2TekBot – AI-Based Crypto Market Data Engineering Platform

## Project Overview

Y2TekBot is an end-to-end data engineering and analytics project that collects Bitcoin market data, processes it using PySpark, stores it in a Bronze-Silver-Gold architecture, and generates business insights using SQL.

The project also aims to integrate Machine Learning to predict Bitcoin prices based on historical market data.

## Technologies Used

- **Programming:** Python
- **Data Processing:** PySpark, Pandas, NumPy
- **Data Ingestion:** Binance Public API, Requests
- **Storage:** JSON, Parquet, SQLite
- **Query Engines:** DuckDB, SQLite
- **Machine Learning:** Scikit-learn
- **Version Control:** Git, GitHub
- **Analytics:** SQL, Power BI (planned)

## Architecture

```text
Binance Public API
        |
        v
Bronze Layer
(Raw JSON Data)
        |
        v
Silver Layer
(PySpark Data Cleaning)
        |
        v
Gold Layer
(PySpark Daily Aggregations)
        |
        v
DuckDB + SQLite
(SQL Analytics)
        |
        v
Machine Learning
(Bitcoin Price Prediction - Planned)
        |
        v
Power BI Dashboard - Planned
```

## Project Implementation

### 1. Bronze Layer – Data Ingestion

- Connected to the Binance public market-data API.
- Retrieved BTCUSDT hourly market data.
- Stored raw records in JSON format.

### 2. Silver Layer – Data Transformation

- Used PySpark to process raw JSON records.
- Converted market data into structured columns.
- Handled missing and invalid values.
- Converted timestamps and numeric fields.
- Stored cleaned data in Parquet format.

### 3. Gold Layer – Data Aggregation

- Aggregated Bitcoin data by trading date.
- Calculated average opening and closing prices.
- Identified highest and lowest prices.
- Calculated total trading volume and trade counts.
- Stored aggregated data in Parquet format.

### 4. SQL Analytics

- Used DuckDB to read Gold Parquet files.
- Loaded aggregated data into SQLite.
- Executed SQL queries for reporting and analysis.

## SQL Analytics Examples

- Daily Bitcoin market summary.
- Highest average closing price.
- High-volume trading days.
- Overall average closing price.
- Total number of trades.

## Project Results

- Ingested 100 hourly Bitcoin market records.
- Processed 100 records in the Silver layer.
- Generated 5 daily Gold summary records.
- Successfully loaded 5 records into SQLite.
- Executed 5 SQL analytics queries successfully.

## Project Folder Structure

```text
Y2TekBot/
|
|-- data/
|   |-- raw/
|   |-- processed/
|   |-- gold/
|
|-- src/
|   |-- ingestion/
|   |-- transformation/
|   |-- prediction/
|   |-- analytics/
|
|-- sql/
|   |-- bitcoin_analytics.sql
|
|-- tests/
|-- config/
|-- docs/
|-- requirements.txt
|-- README.md
|-- .gitignore
```

## How to Run

### 1. Clone the repository

```bash
git clone https://github.com/Asha-V/Y2TekBot.git
cd Y2TekBot
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the environment (Windows PowerShell)

```powershell
.\venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 5. Run the ingestion pipeline

```bash
python src/bitcoin_api_ingestion.py
```

Run the transformation scripts from the project root:

```bash
python src/transformation/bitcoin_silver_transformation.py
python src/transformation/bitcoin_gold_aggregation.py
python src/load_gold_to_sqlite.py
python src/analytics/run_sql_analytics.py
```

## Future Enhancements

- Build a Bitcoin price prediction model using Scikit-learn.
- Automate workflows using Azure Data Factory.
- Store data in Azure Data Lake Storage Gen2.
- Implement Azure Databricks and Synapse Analytics.
- Develop interactive Power BI dashboards.
- Add automated data quality checks and pipeline monitoring.

## Disclaimer

This is an educational data engineering and machine learning project. It uses public market data and does not execute real cryptocurrency trades.

## Author

**Asha V**

GitHub: https://github.com/Asha-V/Y2TekBot