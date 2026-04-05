import serial
import csv
from datetime import datetime

# 🔧 CHANGE THIS to your Arduino port
PORT = "/dev/cu.usbmodem2101"   # Mac
# PORT = "COM3"                # Windows

BAUD = 115200

ser = serial.Serial(PORT, BAUD, timeout=1)

filename = "sensor_data.csv"

with open(filename, "w", newline="") as file:
    writer = csv.writer(file)

    print("Logging started... Press Ctrl+C to stop.")

    header_written = False

    try:
        while True:
            line = ser.readline().decode("utf-8").strip()

            if not line:
                continue

            # 👇 Only process CSV lines
            if "," in line:

                # Write header once
                if not header_written and "timestamp" in line:
                    writer.writerow(line.split(","))
                    header_written = True
                    print("Header written:", line)

                elif header_written:
                    writer.writerow(line.split(","))
                    print("Logged:", line)

    except KeyboardInterrupt:
        print("\nLogging stopped.")

ser.close()