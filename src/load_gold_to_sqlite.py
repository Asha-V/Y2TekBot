
import os
import sqlite3
import pandas as pd

# Project paths
GOLD_PATH = "data/gold/bitcoin_daily_summary"
DB_FOLDER = "data/database"
DB_PATH = os.path.join(DB_FOLDER, "y2tekbot.db")

def load_gold_to_sqlite():

    print("Starting Gold to SQLite loading...")

    # Create database directory
    os.makedirs(DB_FOLDER, exist_ok=True)

    # Read Gold Parquet data
    gold_df = pd.read_parquet(GOLD_PATH)

    print(f"Gold records read: {len(gold_df)}")

    # Connect to SQLite database
    connection = sqlite3.connect(DB_PATH)

    try:
        # Load Gold data into SQLite
        gold_df.to_sql(
            name="bitcoin_daily_summary",
            con=connection,
            if_exists="replace",
            index=False
        )

        print("Gold data loaded successfully into SQLite!")

        # Validate loaded records
        cursor = connection.cursor()

        cursor.execute(
            "SELECT COUNT(*) FROM bitcoin_daily_summary"
        )

        count = cursor.fetchone()[0]

        print(f"SQLite record count: {count}")

        # Display sample records
        cursor.execute("""
            SELECT *
            FROM bitcoin_daily_summary
            ORDER BY trading_date
            LIMIT 5
        """)

        rows = cursor.fetchall()

        print("\nFirst 5 records:")

        for row in rows:
            print(row)

    finally:
        connection.close()

    print("\nSQLite loading completed!")


if __name__ == "__main__":
    load_gold_to_sqlite()
