
from pyspark.sql import SparkSession
from pyspark.sql.functions import (
    avg, round, col, unix_timestamp,
    desc, hour
)

# 1. Start Spark
spark = SparkSession.builder \
    .appName("CITYRIDE Taxi Analytics") \
    .master("local[*]") \
    .getOrCreate()

spark.sparkContext.setLogLevel("ERROR")

# 2. Read datasets
taxi_df = spark.read.parquet(
    "data/yellow_tripdata_2025-01 (1).parquet"
)

zone_df = spark.read.csv(
    "data/taxi_zone_lookup.csv",
    header=True,
    inferSchema=True
)

# 3. Basic analysis
print("\n========== BASIC ANALYSIS ==========")

total_trips = taxi_df.count()
print("TOTAL TAXI TRIPS:", total_trips)

# 4. Calculate trip duration
taxi_df = taxi_df.withColumn(
    "trip_duration",
    (
        unix_timestamp(col("tpep_dropoff_datetime"))
        - unix_timestamp(col("tpep_pickup_datetime"))
    ) / 60
)

# 5. Trip summary
print("\n========== TRIP ANALYSIS ==========")

summary = taxi_df.agg(
    round(avg("fare_amount"), 2).alias("Average_Fare"),
    round(avg("trip_distance"), 2).alias("Average_Distance"),
    round(avg("trip_duration"), 2).alias("Average_Duration")
)

summary.show()

# 6. Top pickup locations
print("\n========== TOP PICKUP LOCATIONS ==========")

pickup_zone = zone_df.select(
    col("LocationID").alias("PULocationID"),
    col("Borough").alias("pickup_borough"),
    col("Zone").alias("pickup_zone")
)

pickup_analysis = taxi_df.join(
    pickup_zone,
    on="PULocationID",
    how="left"
)

pickup_counts = pickup_analysis.groupBy(
    "pickup_borough", "pickup_zone"
).count().orderBy(
    desc("count")
).limit(10)

pickup_counts.show(truncate=False)

# 7. Popular routes
print("\n========== POPULAR ROUTES ==========")

pickup = zone_df.select(
    col("LocationID").alias("PULocationID"),
    col("Zone").alias("Pickup_Zone")
)

dropoff = zone_df.select(
    col("LocationID").alias("DOLocationID"),
    col("Zone").alias("Dropoff_Zone")
)

routes = taxi_df.join(
    pickup, on="PULocationID", how="left"
).join(
    dropoff, on="DOLocationID", how="left"
)

route_counts = routes.groupBy(
    "Pickup_Zone", "Dropoff_Zone"
).count().orderBy(
    desc("count")
).limit(10)

route_counts.show(truncate=False)

# 8. Busy taxi hours
print("\n========== BUSY TAXI HOURS ==========")

hourly_counts = taxi_df.withColumn(
    "pickup_hour",
    hour(col("tpep_pickup_datetime"))
).groupBy(
    "pickup_hour"
).count().orderBy(
    desc("count")
)

hourly_counts.show(24)

# 9. Save results as CSV
print("\n========== SAVING RESULTS ==========")

summary.coalesce(1).write \
    .mode("overwrite") \
    .option("header", True) \
    .csv("output/trip_summary")

pickup_counts.coalesce(1).write \
    .mode("overwrite") \
    .option("header", True) \
    .csv("output/top_pickup_locations")

route_counts.coalesce(1).write \
    .mode("overwrite") \
    .option("header", True) \
    .csv("output/popular_routes")

hourly_counts.coalesce(1).write \
    .mode("overwrite") \
    .option("header", True) \
    .csv("output/busy_taxi_hours")

print("\nAll analysis results saved successfully!")

spark.stop()

print("\nCITYRIDE PROJECT COMPLETED SUCCESSFULLY!")
