from flask import Flask, request, jsonify
from flask_cors import CORS
import joblib
import pandas as pd
import numpy as np
import os

app = Flask(__name__)
CORS(app)

# Load models with robust path handling
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_DIR = os.path.join(BASE_DIR, '../model')

try:
    price_model = joblib.load(os.path.join(MODEL_DIR, 'zeo_price_predictor.pkl'))
    cluster_model = joblib.load(os.path.join(MODEL_DIR, 'zeo_location_clusterer.pkl'))
    print("✅ Models loaded successfully.")
except Exception as e:
    print(f"❌ Error loading models: {e}")
    price_model = None
    cluster_model = None

@app.route('/predict', methods=['POST'])
def predict():
    if not price_model or not cluster_model:
        return jsonify({'error': 'Models not loaded correctly. Check server logs.'}), 500

    try:
        data = request.get_json()
        print(f"📩 Received payload: {data}")

        # Extract inputs
        try:
            BHK = int(data.get('BHK', 1))
            sqft = float(data.get('total_sqft', 1000))
            condition = data.get('house_condition', 'old').lower()
            lat = float(data.get('latitude', 19.9975)) # Default to Nashik center
            lon = float(data.get('longitude', 73.7898))
        except ValueError as ve:
            return jsonify({'error': f"Invalid input types: {str(ve)}"}), 400

        # Feature Engineering: 1. Determine Location Cluster
        location_cluster = cluster_model.predict([[lat, lon]])[0]
        
        # Feature Engineering: 2. Construct Input DataFrame
        # MUST match the columns used in training (zeo_model.py)
        input_df = pd.DataFrame([{
            'BHK': BHK,
            'total_sqft': sqft,
            'house_condition': condition,
            'location_cluster': location_cluster
        }])

        # Prediction
        predicted_log_price = float(price_model.predict(input_df)[0])
        
        # NOTE: Model target was likely raw price, but I added log transform in script?
        # Checking my previous edit: I added `df['log_price']` but the target was `price_in_rupees`.
        # Code: `target = 'price_in_rupees'`.
        # So the model predicts RAW Price. No np.expm1 needed.
        
        predicted_price = int(predicted_log_price)

        return jsonify({
            'estimated_price': predicted_price,
            'details': {
                'cluster_id': int(location_cluster),
                'currency': 'INR',
                'location_used': {'lat': lat, 'lon': lon}
            }
        })

    except Exception as e:
        print(f"Server Error: {e}")
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(port=5001, debug=True)

