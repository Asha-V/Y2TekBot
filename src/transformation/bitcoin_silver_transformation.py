
import json
from pathlib import Path

import pandas as pd

# Project paths
RAW_FOLDER = Path("data/raw")
SILVER_FOLDER = Path("data/processed/bitcoin_silver")
SILVER_FILE = SILVER_FOLDER / "bitcoin_silver.parquet"

# Binance Kline column names
COLUMNS = [
    "open_time",
    "open_price",
    "high_price",
    "low_price",
    "close_price",
    "volume",
    "close_time",
    "quote_volume",
    "number_of_trades",
    "taker_buy_base_volume",
    "taker_buy_quote_volume",
    "ignore"
]

print("Starting Pandas Silver transformation...")

# Read all raw JSON files
dataframes = []

for file in sorted(RAW_FOLDER.glob("*.json")):
    print(f"Reading: {file.name}")

    with open(file, "r", encoding="utf-8") as f:
        records = json.load(f)

    temp_df = pd.DataFrame(records, columns=COLUMNS)
    dataframes.append(temp_df)

if not dataframes:
    raise FileNotFoundError("No raw JSON files found.")

# Combine all raw records
df = pd.concat(dataframes, ignore_index=True)

print(f"Total raw records: {len(df)}")

# Remove duplicates
df = df.drop_duplicates(subset=["open_time"])

# Convert timestamps
df["open_time"] = pd.to_datetime(
    df["open_time"], unit="ms", utc=True
)

df["close_time"] = pd.to_datetime(
    df["close_time"], unit="ms", utc=True
)

# Convert numeric columns
numeric_columns = [
    "open_price",
    "high_price",
    "low_price",
    "close_price",
    "volume",
    "quote_volume",
    "number_of_trades",
    "taker_buy_base_volume",
    "taker_buy_quote_volume"
]

for column in numeric_columns:
    df[column] = pd.to_numeric(df[column], errors="coerce")

# Remove invalid records
df = df.dropna(
    subset=["open_time", "close_time"] + numeric_columns
)

# Sort chronologically
df = df.sort_values("open_time").reset_index(drop=True)

# Remove unused Binance field
df = df.drop(columns=["ignore"])

# Validate data
if (df["close_price"] <= 0).any():
    raise ValueError("Invalid closing prices found.")

# Save Silver Parquet
SILVER_FOLDER.mkdir(parents=True, exist_ok=True)

df.to_parquet(SILVER_FILE, index=False)

print("\nSilver transformation completed!")
print(f"Silver records: {len(df)}")
print(f"Silver columns: {len(df.columns)}")
print(f"Output file: {SILVER_FILE}")

print("\nSilver schema:")
print(df.dtypes)

print("\nFirst five records:")
print(df.head())
