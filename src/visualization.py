
import pandas as pd
import matplotlib.pyplot as plt
import glob
import os

# Project output folder
OUTPUT = "output"

# Function to read Spark CSV output
def read_spark_csv(folder):
    files = glob.glob(os.path.join(OUTPUT, folder, "part-*.csv"))
    return pd.read_csv(files[0])

# 1. Top 10 Pickup Locations
pickup_df = read_spark_csv("top_pickup_locations")

pickup_df["Location"] = (
    pickup_df["pickup_zone"] + ", " +
    pickup_df["pickup_borough"]
)

plt.figure(figsize=(12, 6))
plt.barh(pickup_df["Location"], pickup_df["count"])
plt.xlabel("Number of Taxi Trips")
plt.ylabel("Pickup Location")
plt.title("CITYRIDE - Top 10 Taxi Pickup Locations")
plt.gca().invert_yaxis()
plt.tight_layout()
plt.savefig("output/top_pickup_locations.png")
plt.show()

# 2. Popular Routes
route_df = read_spark_csv("popular_routes")

route_df["Route"] = (
    route_df["Pickup_Zone"] + " → " +
    route_df["Dropoff_Zone"]
)

plt.figure(figsize=(12, 6))
plt.barh(route_df["Route"], route_df["count"])
plt.xlabel("Number of Trips")
plt.ylabel("Taxi Route")
plt.title("CITYRIDE - Top 10 Popular Routes")
plt.gca().invert_yaxis()
plt.tight_layout()
plt.savefig("output/popular_routes.png")
plt.show()

# 3. Busy Taxi Hours
hour_df = read_spark_csv("busy_taxi_hours")

hour_df = hour_df.sort_values("pickup_hour")

plt.figure(figsize=(12, 6))
plt.bar(hour_df["pickup_hour"], hour_df["count"])
plt.xlabel("Pickup Hour (24-hour format)")
plt.ylabel("Number of Taxi Trips")
plt.title("CITYRIDE - Taxi Demand by Hour")
plt.xticks(range(24))
plt.tight_layout()
plt.savefig("output/busy_taxi_hours.png")
plt.show()

print("All CITYRIDE charts created successfully!")
