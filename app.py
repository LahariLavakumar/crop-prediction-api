from flask import Flask, request, jsonify
import google.generativeai as genai
import os

# Configure Gemini API
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))
model = genai.GenerativeModel("gemini-pro")

app = Flask(__name__)

@app.route("/predict", methods=["POST"])
def predict():
    data = request.json
    moisture = data.get("moisture")
    nitrogen = data.get("nitrogen")
    phosphorus = data.get("phosphorus")
    potassium = data.get("potassium")
    temperature = data.get("temperature")
    humidity = data.get("humidity")

    prompt = f"""
    Based on the following soil and environment conditions:
    - Moisture: {moisture}%
    - Nitrogen: {nitrogen}
    - Phosphorus: {phosphorus}
    - Potassium: {potassium}
    - Temperature: {temperature}°C
    - Humidity: {humidity}%

    Suggest the top 5 suitable crops with confidence percentage.
    """

    response = model.generate_content(prompt)
    return jsonify({ "prediction": response.text })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
