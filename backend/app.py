# This is the main file to run the backend

from flask import Flask, jsonify, request
import pandas as pd
import joblib
from flask_cors import CORS
import os

app = Flask(__name__)

# Load the trained model
model_path = os.path.join(os.path.dirname(__file__), "mental_health.pkl")

if not os.path.exists(model_path):
    print(f"⚠️  Model file not found at: {model_path}")
    print("Please run: python train_and_save.py")
    model = None
else:
    model = joblib.load(model_path)

# Enable CORS
CORS(app)

@app.route("/predict", methods=["POST"])
def predict():
    """MAKE A PREDICTION USING TRAINED MODEL"""
    
    if model is None:
        return jsonify({
            "error": "Model not loaded. Please train the model first.",
            "prediction": None
        }), 500

    try:
        data = request.json
        
        if not data:
            return jsonify({
                "error": "No data provided",
                "prediction": None
            }), 400

        input_df = pd.DataFrame([data])
        prediction = model.predict(input_df)

        return jsonify({
            "prediction": str(prediction[0])
        })
    
    except Exception as e:

        print(str(e))
        return jsonify({
            "error": str(e),
            "prediction": None
        }), 500

@app.route("/health", methods=["GET"])
def health():
    """Health check endpoint"""
    return jsonify({
        "status": "Backend is running",
        "model_loaded": model is not None
    })

if __name__ == "__main__":

    app.run(
        debug=True,
        host="127.0.0.1",
        port=5000
    )