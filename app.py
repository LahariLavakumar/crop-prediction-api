from flask import Flask, request, jsonify
import google.generativeai as genai
from pymongo import MongoClient
import os

# Configure Gemini API
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

app = Flask(__name__)
client = MongoClient("mongodb+srv://1vi22ai24_db_user:ZjLm9AH1nm1rGp0a@cluster0.xsnmgv9.mongodb.net/agriBotDB")
db = client["agriBotDB"]
collection = db["sensor_data"]

@app.route("/predict", methods=["GET"])
def predict():
    data = collection.find().sort("_id", -1).limit(1)[0]
    prompt = f"""
    Based on the following soil and environment conditions:
    Soil Moisture={data['soilMoisture']}, N={data['nitrogen']}, 
    P={data['phosphorus']}, K={data['potassium']}, 
    Temperature={data['temperature']}, Humidity={data['humidity']},
    Suggest the top 5 suitable crops with confidence percentage.
    """
    model = genai.GenerativeModel("gemini-1.5-flash")
    response = model.generate_content(prompt)
    return jsonify({"prediction": response.text.strip()})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
