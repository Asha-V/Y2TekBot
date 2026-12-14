# Y2TekBot – AI-Based Crypto Market Data Engineering Platform

## Project Overview

Y2TekBot is an end-to-end data engineering and machine learning project that collects Bitcoin market data from the Binance Public API, processes it through a Bronze-Silver-Gold architecture, stores analytical data in SQLite, and predicts Bitcoin prices using Machine Learning.

The project also includes an interactive Power BI dashboard for visualizing actual prices, predicted prices, prediction errors, and model performance.

## Technologies Used

- **Programming:** Python
- **Data Processing:** Pandas, NumPy
- **Data Ingestion:** Binance Public API, Requests
- **Storage:** JSON, Parquet, SQLite
- **Machine Learning:** Scikit-learn, Random Forest Regressor, Ridge Regression
- **Analytics:** SQL, SQLite
- **Visualization:** Microsoft Power BI
- **Version Control:** Git, GitHub

## Architecture

```text
             Binance Public API
                     |
                     v
             Bronze Layer
                Raw JSON
                     |
                     v
             Silver Layer
          Data Cleaning and Processing
                Pandas
                     |
                     v
              Gold Layer
          Daily Market Aggregations
                Parquet
                     |
                     v
              SQLite Database
               SQL Analytics
                     |
                     v
             Machine Learning
           Random Forest Regressor
                     |
                     v
          Prediction Evaluation
                     |
                     v
             Power BI Dashboard
```

## Project Implementation

### 1. Bronze Layer – Data Ingestion

- Connected to the Binance Public Market Data API.
- Retrieved BTCUSDT hourly historical market data.
- Collected approximately 90 days of hourly data.
- Stored raw market records in timestamped JSON files.

### 2. Silver Layer – Data Transformation

- Read raw JSON files using Pandas.
- Combined historical market data.
- Removed duplicate records.
- Cleaned and validated market data.
- Converted timestamps and numeric columns.
- Stored processed data in Parquet format.

### 3. Gold Layer – Data Aggregation

- Aggregated Bitcoin market data by trading date.
- Calculated average opening and closing prices.
- Identified daily highest and lowest prices.
- Calculated total trading volume and number of trades.
- Stored daily aggregated results in Parquet format.

### 4. SQL Analytics

- Loaded Gold-layer data into SQLite.
- Created and queried analytical tables.
- Generated daily Bitcoin market summaries.
- Analyzed average closing prices and trading volumes.
- Performed SQL-based market analysis.

### 5. Machine Learning – Bitcoin Price Prediction

- Developed a Random Forest Regression model.
- Created 12 machine learning features from historical Bitcoin data.
- Used historical price returns, previous closing prices, rolling statistics, trading volume, and time-based features.
- Predicted next-hour Bitcoin price movements using percentage returns.
- Converted predicted returns into estimated closing prices.
- Saved the trained production model as a Pickle file.

### 6. Prediction Evaluation

- Evaluated model predictions against actual Bitcoin prices.
- Calculated Mean Absolute Error (MAE), Root Mean Squared Error (RMSE), and R².
- Compared model performance against a baseline that assumes the next-hour price remains unchanged.
- Exported prediction results to CSV.
- Stored prediction evaluation records in SQLite.

### 7. AI Model Experimentation

Created an independent experimental model to investigate ways to improve prediction accuracy without changing the production model.

Models evaluated:
- Random Forest Regression.
- Ridge Regression.
- Naive baseline prediction.

Experiment methodology:
- Used chronological 60/20/20 training, validation, and testing splits.
- Compared Random Forest and Ridge Regression on the same validation dataset.
- Selected the Random Forest candidate for final evaluation.
- Retrained Random Forest using the first 80% of chronological data.
- Evaluated the final model on the untouched 20% test dataset.
- Saved the experimental model separately as `bitcoin_price_model_experiment.pkl`.

**Validation results:**

| Model | Validation MAE |
|---|---:|
| Random Forest | 284.05 |
| Ridge Regression | 294.74 |
| Baseline | 280.69 |

**Final unseen test results:**

| Metric | Random Forest | Baseline |
|---|---:|---:|
| MAE | 416.18 | 295.56 |
| RMSE | 581.01 | — |
| R² | 0.9915 | — |

**Experiment conclusion:**

Random Forest performed slightly worse than the baseline on validation data and significantly worse on the final unseen test data. Therefore, the experimental model has not demonstrated a reliable improvement and has not replaced the production model.

This experiment demonstrates model comparison, chronological validation, unseen-data evaluation, and awareness of model limitations.

### 8. Power BI Dashboard

Developed an interactive Power BI dashboard titled:

**Y2TekBot – Bitcoin AI Analytics Dashboard**

Dashboard visuals include:

- Actual vs Predicted Bitcoin Price.
- Prediction Error Over Time.
- Model MAE.
- Baseline MAE.
- Prediction vs Baseline Comparison.
- Date slicer for interactive filtering.

## Latest Project Results

Latest successful master pipeline execution:

| Component | Result |
|---|---:|
| Newly ingested hourly records | 2,160 |
| Silver cleaned records | 2,208 |
| Gold daily summary records | 93 |
| AI testing records | 441 |
| Production Model MAE | 416.18 |
| Production Model RMSE | 581.01 |
| Production Model R² | 0.9915 |
| Baseline MAE | 295.56 |

**Note:** The production model's MAE is currently higher than the baseline MAE. Improving predictive performance remains part of the project roadmap.

## Project Folder Structure

```text
Y2TekBot/
|
|-- data/
|   |-- raw/
|   |-- processed/
|   |-- gold/
|   |-- analytics/
|   |-- database/
|
|-- src/
|   |-- transformation/
|   |-- prediction/
|   |-- analytics/
|   |-- bitcoin_api_ingestion.py
|
|-- models/
|   |-- bitcoin_price_model.pkl
|   |-- bitcoin_price_model_experiment.pkl
|
|-- sql/
|   |-- bitcoin_analytics.sql
|
|-- tests/
|-- config/
|-- docs/
|-- main.py
|-- requirements.txt
|-- README.md
|-- .gitignore
|-- Y2TekBot_Dashboard.pbix
```

## How to Run the Project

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

```powershell
python -m pip install -r requirements.txt
```

### 5. Run the complete master pipeline

```powershell
python main.py
```

The master pipeline automatically executes:

1. Binance API ingestion.
2. Silver transformation.
3. Gold aggregation.
4. Gold to SQLite loading.
5. AI price prediction.
6. Prediction evaluation.

### 6. Run the independent AI experiment

```powershell
python .\src\prediction\bitcoin_price_prediction_experiment.py
```

### 7. Open the Power BI dashboard

Open `Y2TekBot_Dashboard.pbix` using Microsoft Power BI Desktop and refresh the data when required.

## Future Enhancements

- Improve machine learning model performance.
- Explore additional regression and time-series forecasting models.
- Add automated data quality validation.
- Implement pipeline logging and monitoring.
- Integrate Azure Data Factory.
- Store historical data in Azure Data Lake Storage Gen2.
- Explore Azure Databricks and Synapse Analytics.
- Add automated pipeline scheduling.
- Explore paper trading and backtesting.

## Disclaimer

This is an educational data engineering and machine learning project. It uses public cryptocurrency market data and does not execute real cryptocurrency trades.

## Author

**Asha V**

GitHub: https://github.com/Asha-V/Y2TekBot
