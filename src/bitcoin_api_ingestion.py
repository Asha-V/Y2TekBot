
import os
import json
import time
import requests

from datetime import datetime, timezone, timedelta

# Step 1: Binance API URL
API_URL = "https://api.binance.com/api/v3/klines"

# Step 2: Historical data configuration
SYMBOL = "BTCUSDT"
INTERVAL = "1h"
DAYS = 90
LIMIT = 1000

# Step 3: Calculate historical date range
end_time = datetime.now(timezone.utc)
start_time = end_time - timedelta(days=DAYS)

current_start_ms = int(start_time.timestamp() * 1000)
end_time_ms = int(end_time.timestamp() * 1000)

interval_ms = 60 * 60 * 1000

# Step 4: Collect historical Bitcoin data
market_data = []

print(f"Collecting {DAYS} days of Bitcoin data...")

while current_start_ms <= end_time_ms:

    params = {
        "symbol": SYMBOL,
        "interval": INTERVAL,
        "startTime": current_start_ms,
        "endTime": end_time_ms,
        "limit": LIMIT
    }

    response = requests.get(
        API_URL,
        params=params,
        timeout=30
    )

    response.raise_for_status()

    batch = response.json()

    if not batch:
        break

    market_data.extend(batch)

    print("Records collected:", len(market_data))

    last_open_time = batch[-1][0]
    next_start_ms = last_open_time + interval_ms

    if next_start_ms <= current_start_ms:
        break

    current_start_ms = next_start_ms

    if len(batch) < LIMIT:
        break

    time.sleep(0.2)

# Step 5: Remove duplicate records
unique_data = {
    record[0]: record for record in market_data
}

market_data = [
    unique_data[key] for key in sorted(unique_data)
]

# Step 6: Save raw JSON data
os.makedirs("data/raw", exist_ok=True)

timestamp = datetime.now(timezone.utc).strftime(
    "%Y%m%d_%H%M%S"
)

file_path = f"data/raw/bitcoin_raw_{timestamp}.json"

with open(file_path, "w", encoding="utf-8") as file:
    json.dump(market_data, file, indent=4)

# Step 7: Display results
print("\nHistorical Bitcoin ingestion completed!")
print("Symbol:", SYMBOL)
print("Interval:", INTERVAL)
print("Records collected:", len(market_data))
print("File saved at:", file_path)

