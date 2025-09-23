from pymongo import MongoClient
import serial
import time

# MongoDB connection
client = MongoClient("mongodb+srv://1vi22ai24_db_user:ZjLm9AH1nm1rGp0a@cluster0.xsnmgv9.mongodb.net/agriBotDB")
db = client["agriBotDB"]
collection = db["sensor_data"]

# Serial connection
ser = serial.Serial('COM3', 9600, timeout=1)
time.sleep(2)

while True:
    line = ser.readline().decode('utf-8').strip()
    if line:
        values = line.split(',')
        data = {
            "soilMoisture": int(values[0]),
            "nitrogen": int(values[1]),
            "phosphorus": int(values[2]),
            "potassium": int(values[3]),
            "temperature": float(values[4]),
            "humidity": float(values[5]),
            "timestamp": time.time()
        }
        collection.insert_one(data)
        print("Inserted:", data)
