
import pandas as pd
import time

# Load the parking dataset
df = pd.read_csv("dataset.csv")

print("Starting Smart Parking Sensor Simulation...\n")

# Simulate 20 sensor readings
for index, row in df.head(20).iterrows():

    print("Sensor Reading", index + 1)
    print("Parking:", row["SystemCodeNumber"])
    print("Capacity:", row["Capacity"])
    print("Occupancy:", row["Occupancy"])
    print("Time:", row["LastUpdated"])
    print("-------------------------")

    time.sleep(0.2)

print("\nSensor simulation completed!")
