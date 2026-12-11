
import requests
import json
import os
from datetime import datetime, timezone

# Step 1: Define API URL
API_URL = "https://api.binance.com/api/v3/klines"

# Step 2: Define API parameters
params = {
    "symbol": "BTCUSDT",
    "interval": "1h",
    "limit": 100
}

# Step 3: Call Binance API
response = requests.get(API_URL, params=params, timeout=30)

# Step 4: Check API response
response.raise_for_status()
market_data = response.json()

# Step 5: Create raw data folder
os.makedirs("data/raw", exist_ok=True)

# Step 6: Save raw JSON data
timestamp = datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S")
file_path = f"data/raw/bitcoin_raw_{timestamp}.json"

with open(file_path, "w", encoding="utf-8") as file:
    json.dump(market_data, file, indent=4)

print("Bitcoin data ingestion completed!")
print("Records collected:", len(market_data))
print("File saved at:", file_path)
