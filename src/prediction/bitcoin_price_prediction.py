import os
import joblib
import numpy as np
import pandas as pd

from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

SILVER_PATH = "data/processed/bitcoin_silver/bitcoin_silver.parquet"
MODEL_FOLDER = "models"
MODEL_PATH = os.path.join(MODEL_FOLDER, "bitcoin_price_model.pkl")

print("Loading Silver Bitcoin data...")

df = pd.read_parquet(SILVER_PATH)

print(f"Total records loaded: {len(df)}")

df["open_time"] = pd.to_datetime(df["open_time"])
df = df.sort_values("open_time").drop_duplicates(
    subset=["open_time"]
).reset_index(drop=True)

print("Creating machine learning features...")

# Historical price returns
df["return_1h"] = df["close_price"].pct_change()
df["return_2h"] = df["close_price"].pct_change(2)
df["return_3h"] = df["close_price"].pct_change(3)

# Previous hour features
df["previous_close"] = df["close_price"].shift(1)
df["previous_volume"] = df["volume"].shift(1)
df["previous_trades"] = df["number_of_trades"].shift(1)

# Rolling statistics from previous completed hours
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

# Time features
df["hour"] = df["open_time"].dt.hour
df["day_of_week"] = df["open_time"].dt.day_of_week

# Target: next-hour percentage return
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

X = df[feature_columns]
y = df["target_return"]

print(f"Dataset records: {len(df)}")
print(f"Number of features: {len(feature_columns)}")

# Chronological train/test split
split_index = int(len(df) * 0.80)

X_train = X.iloc[:split_index]
X_test = X.iloc[split_index:]

y_train = y.iloc[:split_index]
y_test = y.iloc[split_index:]

# Actual next-hour prices
actual_prices = df["close_price"] * (1 + df["target_return"])
current_prices = df["close_price"]

test_current_prices = current_prices.iloc[split_index:]
test_actual_prices = actual_prices.iloc[split_index:]

print(f"Training records: {len(X_train)}")
print(f"Testing records: {len(X_test)}")

print("\nTraining Random Forest model...")

model = RandomForestRegressor(
    n_estimators=200,
    max_depth=6,
    min_samples_split=10,
    min_samples_leaf=5,
    max_features=0.8,
    random_state=42,
    n_jobs=-1
)

model.fit(X_train, y_train)

# Predict next-hour returns
predicted_returns = model.predict(X_test)

# Convert returns into predicted prices
predicted_prices = (
    test_current_prices.to_numpy() * (1 + predicted_returns)
)

# Baseline: next price equals current price
baseline_predictions = test_current_prices.to_numpy()

# Evaluation
model_mae = mean_absolute_error(
    test_actual_prices, predicted_prices
)

model_rmse = np.sqrt(
    mean_squared_error(test_actual_prices, predicted_prices)
)

model_r2 = r2_score(
    test_actual_prices, predicted_prices
)

baseline_mae = mean_absolute_error(
    test_actual_prices, baseline_predictions
)

print("\n----- MODEL EVALUATION -----")
print(f"Model MAE: {model_mae:.4f}")
print(f"Model RMSE: {model_rmse:.4f}")
print(f"Model R2 Score: {model_r2:.4f}")
print(f"Baseline MAE: {baseline_mae:.4f}")

# Predict the next hour
latest_features = X.iloc[[-1]]
latest_price = df["close_price"].iloc[-1]

next_return = model.predict(latest_features)[0]
next_price = latest_price * (1 + next_return)

print("\n----- NEXT HOUR PREDICTION -----")
print(f"Latest closing price: {latest_price:.2f}")
print(f"Predicted next-hour return: {next_return:.6f}")
print(f"Predicted next closing price: {next_price:.2f}")

# Save model and metadata
os.makedirs(MODEL_FOLDER, exist_ok=True)

model_artifact = {
    "model": model,
    "feature_columns": feature_columns,
    "model_name": "Random Forest Return Regressor",
    "target": "next_hour_percentage_return",
    "mae": model_mae,
    "rmse": model_rmse,
    "r2": model_r2,
    "baseline_mae": baseline_mae
}

joblib.dump(model_artifact, MODEL_PATH)

print(f"\nModel saved successfully: {MODEL_PATH}")
print("\nBitcoin AI prediction pipeline completed!")
