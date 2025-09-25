from flask import Flask, request, jsonify
from flask_cors import CORS
import joblib
import pandas as pd
import numpy as np

app = Flask(__name__)
CORS(app)  # ✅ Enable CORS for frontend connection

# Load model
model = joblib.load('../model/zeo_price_predictor.pkl')

@app.route('/predict', methods=['POST'])
def predict():
    try:
        data = request.get_json()

        # Input values
        BHK = int(data['BHK'])
        sqft = float(data['total_sqft'])
        condition = data['house_condition'].lower()

        # Feature Engineering
        bhk_per_sqft = BHK / sqft
        price_per_sqft = 0  # Placeholder
        location_cluster = 0  # Default cluster

        # Construct DataFrame with required columns
        input_df = pd.DataFrame([{
            'BHK': BHK,
            'total_sqft': sqft,
            'house_condition': condition,
            'bhk_per_sqft': bhk_per_sqft,
            'price_per_sqft': price_per_sqft,
            'location_cluster': location_cluster
        }])

        # Prediction
        predicted_price = model.predict(input_df)[0]
        return jsonify({'estimated_price': int(predicted_price)})

    except Exception as e:
        return jsonify({'error': str(e)}), 400

if __name__ == '__main__':
    app.run(port=5001, debug=True)

