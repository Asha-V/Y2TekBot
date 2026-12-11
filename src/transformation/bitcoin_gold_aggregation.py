
import os

from pyspark.sql import SparkSession
from pyspark.sql.functions import (
    col,
    avg,
    max,
    min,
    sum,
    count,
    round as spark_round,
    to_date
)

# 1. Create Spark session
spark = (
    SparkSession.builder
    .appName("Y2TekBot_Bitcoin_Gold_Aggregation")
    .master("local[*]")
    .getOrCreate()
)

spark.sparkContext.setLogLevel("ERROR")

# 2. Define source and target paths
silver_path = "data/processed/bitcoin_silver"
gold_path = "data/gold/bitcoin_daily_summary"

# 3. Read Silver Parquet data
silver_df = spark.read.parquet(silver_path)

print("Silver record count:", silver_df.count())

# 4. Create daily trading date
silver_df = silver_df.withColumn(
    "trading_date",
    to_date(col("open_time"))
)

# 5. Calculate daily Gold metrics
gold_df = (
    silver_df
    .groupBy("trading_date")
    .agg(
        count("*").alias("total_records"),
        spark_round(avg("open_price"), 2).alias("average_open_price"),
        spark_round(avg("close_price"), 2).alias("average_close_price"),
        spark_round(max("high_price"), 2).alias("highest_price"),
        spark_round(min("low_price"), 2).alias("lowest_price"),
        spark_round(sum("volume"), 4).alias("total_volume"),
        sum("number_of_trades").alias("total_trades"),
        spark_round(sum("quote_volume"), 2).alias("total_quote_volume")
    )
    .orderBy("trading_date")
)

# 6. Save Gold data as Parquet
os.makedirs("data/gold", exist_ok=True)

gold_df.write.mode("overwrite").parquet(gold_path)

# 7. Display Gold results
print("Gold aggregation completed!")
print("Gold record count:", gold_df.count())

gold_df.show(20, truncate=False)

# 8. Stop Spark
spark.stop()
