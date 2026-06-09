from datetime import datetime
import csv
import time

filename = "sensor_log.csv"

with open(filename, "w", newline="") as file:

    writer = csv.writer(file)

    writer.writerow(
        ["timestamp", "device_id", "temperature", "humidity"]
    )

    for i in range(5):

        timestamp = datetime.now()

        writer.writerow(
            [timestamp, "sensor_1", 25, 60]
        )

        print(
            f"Logged: {timestamp}"
        )

        time.sleep(1)

print("Log file created.")