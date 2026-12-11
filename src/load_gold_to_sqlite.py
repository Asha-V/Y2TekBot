
import os
import sqlite3
import duckdb

gold_path = "data/gold/bitcoin_daily_summary/*.parquet"
database_path = "data/gold/y2tekbot.db"

# Read Gold Parquet data using DuckDB
duckdb_connection = duckdb.connect()

rows = duckdb_connection.execute("""
    SELECT
        trading_date,
        total_records,
        average_open_price,
        average_close_price,
        highest_price,
        lowest_price,
        total_volume,
        total_trades,
        total_quote_volume
    FROM read_parquet(?)
    ORDER BY trading_date
""", [gold_path]).fetchall()

print("Records read from Gold Parquet:", len(rows))

duckdb_connection.close()

# Create SQLite database
os.makedirs("data/gold", exist_ok=True)

connection = sqlite3.connect(database_path)
cursor = connection.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS bitcoin_daily_summary (
    trading_date TEXT PRIMARY KEY,
    total_records INTEGER,
    average_open_price REAL,
    average_close_price REAL,
    highest_price REAL,
    lowest_price REAL,
    total_volume REAL,
    total_trades INTEGER,
    total_quote_volume REAL
)
""")

# Load records into SQLite
cursor.executemany("""
INSERT OR REPLACE INTO bitcoin_daily_summary
VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
""", [
    (str(row[0]), *row[1:])
    for row in rows
])

connection.commit()

# Verify loaded data
cursor.execute("SELECT COUNT(*) FROM bitcoin_daily_summary")
print("Records loaded into SQLite:", cursor.fetchone()[0])

cursor.execute("""
SELECT trading_date, average_close_price, total_volume
FROM bitcoin_daily_summary
ORDER BY trading_date
""")

print("\nBitcoin Daily Summary:")
for record in cursor.fetchall():
    print(record)

connection.close()

print("\nGold data successfully loaded into SQLite!")

