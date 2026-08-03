from flask import Flask, request, jsonify, render_template
import joblib
import numpy as np
import json
import os

# 1️⃣ Initialize Flask app
app = Flask(__name__)

# 2️⃣ Load model and scaler
try:
    model = joblib.load("unsafe_area_model.pkl")
    scaler = joblib.load("scaler.pkl")
except Exception as e:
    print("⚠️ Error loading model or scaler:", e)
    model = None
    scaler = None

# 3️⃣ Load contacts (if available)
try:
    with open("contacts.json", "r") as f:
        contacts = json.load(f)
except:
    contacts = []

# 4️⃣ Home route
@app.route("/")
def home():
    return render_template("index.html")

# 5️⃣ Prediction route
@app.route("/predict", methods=["POST"])
def predict():
    try:
        if model is None or scaler is None:
            return jsonify({"error": "Model not loaded"}), 500

        data = request.get_json()
        latitude = data.get("latitude")
        longitude = data.get("longitude")

        if latitude is None or longitude is None:
            return jsonify({"error": "Missing latitude or longitude"}), 400

        # Scale & predict
        X = np.array([[latitude, longitude]])
        X_scaled = scaler.transform(X)
        prediction = model.predict(X_scaled)[0]

        if prediction == 1:
            status = "⚠️ Unsafe area detected."
        else:
            status = "✅ Area is safe."

        return jsonify({"prediction": int(prediction), "message": status})

    except Exception as e:
        return jsonify({"error": str(e)}), 500


# 6️⃣ Run the app
if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
