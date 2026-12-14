
from pathlib import Path
import pandas as pd

SILVER_FILE = Path("data/processed/bitcoin_silver/bitcoin_silver.parquet")
GOLD_FOLDER = Path("data/gold/bitcoin_daily_summary")
GOLD_FILE = GOLD_FOLDER / "bitcoin_daily_summary.parquet"

print("Starting Pandas Gold aggregation...")

# 1. Read Silver data
silver_df = pd.read_parquet(SILVER_FILE)

print("Silver record count:", len(silver_df))

# 2. Create daily trading date
silver_df["trading_date"] = (
    pd.to_datetime(silver_df["open_time"], utc=True)
    .dt.date
)

# 3. Calculate daily Gold metrics
gold_df = (
    silver_df
    .groupby("trading_date", as_index=False)
    .agg(
        total_records=("close_price", "count"),
        average_open_price=("open_price", "mean"),
        average_close_price=("close_price", "mean"),
        highest_price=("high_price", "max"),
        lowest_price=("low_price", "min"),
        total_volume=("volume", "sum"),
        total_trades=("number_of_trades", "sum"),
        total_quote_volume=("quote_volume", "sum")
    )
)

# 4. Apply rounding
gold_df["average_open_price"] = gold_df["average_open_price"].round(2)
gold_df["average_close_price"] = gold_df["average_close_price"].round(2)
gold_df["highest_price"] = gold_df["highest_price"].round(2)
gold_df["lowest_price"] = gold_df["lowest_price"].round(2)
gold_df["total_volume"] = gold_df["total_volume"].round(4)
gold_df["total_quote_volume"] = gold_df["total_quote_volume"].round(2)

# 5. Sort by trading date
gold_df = gold_df.sort_values("trading_date").reset_index(drop=True)

# 6. Save Gold Parquet
GOLD_FOLDER.mkdir(parents=True, exist_ok=True)
gold_df.to_parquet(GOLD_FILE, index=False)

# 7. Display results
print("\nGold aggregation completed!")
print("Gold record count:", len(gold_df))
print("\nGold columns:")
print(gold_df.columns.tolist())
print("\nFirst 20 records:")
print(gold_df.head(20).to_string(index=False))
