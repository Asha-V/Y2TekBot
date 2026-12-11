
import os
import json

from pyspark.sql import SparkSession
from pyspark.sql.functions import (
    col,
    from_unixtime,
    to_timestamp,
    round as spark_round
)
from pyspark.sql.types import (
    StructType,
    StructField,
    LongType,
    StringType
)

# 1. Create Spark session
spark = (
    SparkSession.builder
    .appName("Y2TekBot_Bitcoin_Silver_Transformation")
    .master("local[*]")
    .getOrCreate()
)

spark.sparkContext.setLogLevel("ERROR")

# 2. Define source and target paths
raw_file = "data/raw/bitcoin_raw_20261211_102511.json"
silver_path = "data/processed/bitcoin_silver"

# 3. Define Binance data schema
schema = StructType([
    StructField("open_time", LongType(), True),
    StructField("open", StringType(), True),
    StructField("high", StringType(), True),
    StructField("low", StringType(), True),
    StructField("close", StringType(), True),
    StructField("volume", StringType(), True),
    StructField("close_time", LongType(), True),
    StructField("quote_volume", StringType(), True),
    StructField("number_of_trades", LongType(), True),
    StructField("taker_buy_base_volume", StringType(), True),
    StructField("taker_buy_quote_volume", StringType(), True),
    StructField("ignore", StringType(), True)
])

# 4. Read JSON using Python
with open(raw_file, "r") as file:
    raw_data = json.load(file)

print("Records loaded from JSON:", len(raw_data))

# 5. Create Spark DataFrame from nested arrays
raw_df = spark.createDataFrame(raw_data, schema=schema)

print("Raw record count:", raw_df.count())

# 6. Convert columns to correct data types
silver_df = raw_df.select(
    (col("open_time") / 1000).cast("long").alias("open_timestamp"),
    col("open").cast("double").alias("open_price"),
    col("high").cast("double").alias("high_price"),
    col("low").cast("double").alias("low_price"),
    col("close").cast("double").alias("close_price"),
    col("volume").cast("double").alias("volume"),
    (col("close_time") / 1000).cast("long").alias("close_timestamp"),
    col("quote_volume").cast("double").alias("quote_volume"),
    col("number_of_trades").cast("long").alias("number_of_trades"),
    col("taker_buy_base_volume").cast("double").alias("taker_buy_base_volume"),
    col("taker_buy_quote_volume").cast("double").alias("taker_buy_quote_volume")
)

# 7. Convert timestamps
silver_df = (
    silver_df
    .withColumn(
        "open_time",
        to_timestamp(from_unixtime(col("open_timestamp")))
    )
    .withColumn(
        "close_time",
        to_timestamp(from_unixtime(col("close_timestamp")))
    )
    .drop("open_timestamp", "close_timestamp")
)

# 8. Data quality checks
silver_df = silver_df.dropna(
    subset=[
        "open_time",
        "open_price",
        "high_price",
        "low_price",
        "close_price",
        "volume"
    ]
)

silver_df = silver_df.filter(
    (col("open_price") > 0) &
    (col("high_price") >= col("low_price")) &
    (col("volume") >= 0)
)

# 9. Round prices
silver_df = (
    silver_df
    .withColumn("open_price", spark_round(col("open_price"), 2))
    .withColumn("high_price", spark_round(col("high_price"), 2))
    .withColumn("low_price", spark_round(col("low_price"), 2))
    .withColumn("close_price", spark_round(col("close_price"), 2))
)

# 10. Save Silver data as Parquet
os.makedirs("data/processed", exist_ok=True)

silver_df.write.mode("overwrite").parquet(silver_path)

# 11. Display results
print("Silver transformation completed!")
print("Clean record count:", silver_df.count())

silver_df.show(10, truncate=False)

# 12. Stop Spark
spark.stop()
