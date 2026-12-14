
import os
import sqlite3
import joblib
import numpy as np
import pandas as pd

from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

SILVER_PATH = "data/processed/bitcoin_silver/bitcoin_silver.parquet"
MODEL_PATH = "models/bitcoin_price_model.pkl"
DATABASE_PATH = "data/database/y2tekbot.db"
OUTPUT_FOLDER = "data/analytics"
CSV_PATH = os.path.join(OUTPUT_FOLDER, "bitcoin_prediction_results.csv")

print("Loading Silver Bitcoin data...")

df = pd.read_parquet(SILVER_PATH)

df["open_time"] = pd.to_datetime(df["open_time"])
df = df.sort_values("open_time").drop_duplicates(
    subset=["open_time"]
).reset_index(drop=True)

print(f"Silver records: {len(df)}")

print("Rebuilding model features...")

df["return_1h"] = df["close_price"].pct_change()
df["return_2h"] = df["close_price"].pct_change(2)
df["return_3h"] = df["close_price"].pct_change(3)

df["previous_close"] = df["close_price"].shift(1)
df["previous_volume"] = df["volume"].shift(1)
df["previous_trades"] = df["number_of_trades"].shift(1)

df["rolling_mean_3"] = (
    df["close_price"].shift(1).rolling(3).mean()
)

df["rolling_mean_6"] = (
    df["close_price"].shift(1).rolling(6).mean()
)

df["rolling_std_6"] = (
    df["close_price"].shift(1).rolling(6).std()
)

df["rolling_volume_6"] = (
    df["volume"].shift(1).rolling(6).mean()
)

df["hour"] = df["open_time"].dt.hour
df["day_of_week"] = df["open_time"].dt.day_of_week

df["target_return"] = (
    df["close_price"].shift(-1) / df["close_price"] - 1
)

feature_columns = [
    "return_1h",
    "return_2h",
    "return_3h",
    "previous_close",
    "previous_volume",
    "previous_trades",
    "rolling_mean_3",
    "rolling_mean_6",
    "rolling_std_6",
    "rolling_volume_6",
    "hour",
    "day_of_week"
]

df = df.replace([np.inf, -np.inf], np.nan)

df = df.dropna(
    subset=feature_columns + ["target_return"]
).copy()

# Load saved model
print("Loading trained model...")

artifact = joblib.load(MODEL_PATH)

model = artifact["model"]
feature_columns = artifact["feature_columns"]

X = df[feature_columns]

# Same chronological split as training
split_index = int(len(df) * 0.80)

X_test = X.iloc[split_index:]

test_df = df.iloc[split_index:].copy()

print(f"Testing records: {len(X_test)}")

print("Generating predictions...")

predicted_returns = model.predict(X_test)

test_df["actual_price"] = (
    test_df["close_price"] * (1 + test_df["target_return"])
)

test_df["predicted_price"] = (
    test_df["close_price"] * (1 + predicted_returns)
)

test_df["baseline_price"] = test_df["close_price"]

test_df["absolute_error"] = (
    test_df["actual_price"] - test_df["predicted_price"]
).abs()

test_df["baseline_absolute_error"] = (
    test_df["actual_price"] - test_df["baseline_price"]
).abs()

# Evaluation metrics
mae = mean_absolute_error(
    test_df["actual_price"],
    test_df["predicted_price"]
)

rmse = np.sqrt(mean_squared_error(
    test_df["actual_price"],
    test_df["predicted_price"]
))

r2 = r2_score(
    test_df["actual_price"],
    test_df["predicted_price"]
)

baseline_mae = mean_absolute_error(
    test_df["actual_price"],
    test_df["baseline_price"]
)

print("\n----- MODEL EVALUATION -----")
print(f"Model MAE: {mae:.4f}")
print(f"Model RMSE: {rmse:.4f}")
print(f"Model R2: {r2:.4f}")
print(f"Baseline MAE: {baseline_mae:.4f}")

# Prepare output columns
result_df = test_df[
    [
        "open_time",
        "actual_price",
        "predicted_price",
        "baseline_price",
        "absolute_error",
        "baseline_absolute_error"
    ]
].copy()

result_df = result_df.rename(
    columns={"open_time": "prediction_time"}
)

# Export CSV
os.makedirs(OUTPUT_FOLDER, exist_ok=True)

result_df.to_csv(CSV_PATH, index=False)

print(f"\nCSV exported: {CSV_PATH}")

# Save results in SQLite
connection = sqlite3.connect(DATABASE_PATH)

try:
    result_df.to_sql(
        "bitcoin_prediction_results",
        connection,
        if_exists="replace",
        index=False
    )

    cursor = connection.cursor()

    cursor.execute(
        "SELECT COUNT(*) FROM bitcoin_prediction_results"
    )

    count = cursor.fetchone()[0]

    print(f"SQLite prediction records: {count}")

    print("\nFirst 5 prediction records:")

    cursor.execute("""
        SELECT *
        FROM bitcoin_prediction_results
        LIMIT 5
    """)

    for row in cursor.fetchall():
        print(row)

finally:
    connection.close()

print("\nBitcoin prediction evaluation completed!")
