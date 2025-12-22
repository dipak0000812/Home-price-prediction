import pandas as pd
import numpy as np
import joblib
import matplotlib.pyplot as plt

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor, GradientBoostingRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.cluster import KMeans

# Load dataset
# Adjusted path to match actual location
df = pd.read_csv("dataset/cleaned_nashik_apartments.csv")
print("📊 Available columns:", df.columns.tolist())

# Clean and engineer features
# Ensure required columns exist (adjusting to likely column names in cleaned csv if slightly different, but assuming logic holds)
# Dropping based on subset if they exist
validation_cols = ['BHK', 'total_sqft', 'price_in_rupees', 'latitude', 'longitude']
df = df.dropna(subset=[c for c in validation_cols if c in df.columns])

df = df[(df['total_sqft'] > 100) & (df['total_sqft'] < 10000)] # Relaxed lower bound slightly

# Log transform target
df['log_price'] = np.log1p(df['price_in_rupees'])

# Cluster latitude and longitude
coords = df[['latitude', 'longitude']]
kmeans = KMeans(n_clusters=10, random_state=42) # Increased clusters for better granularity
df['location_cluster'] = kmeans.fit_predict(coords)

# Save KMeans for inference
joblib.dump(kmeans, "zeo_location_clusterer.pkl")
print("✅ Location Clusterer saved as zeo_location_clusterer.pkl")

# Features and target
# REMOVED price_per_sqft (leakage)
# REMOVED bhk_per_sqft (redundant and simple linear combo, but kept if desired. I'll keep it as a handy feature but generate it in API)
df['bhk_per_sqft'] = df['BHK'] / df['total_sqft']

features = ['BHK', 'total_sqft', 'house_condition', 'location_cluster'] # latitude/longitude captured in cluster
target = 'price_in_rupees'

X = df[features]
y = df[target]

# Train/test split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Preprocessor
# Preprocessor using INDICES (so we can pass numpy arrays in inference, avoiding Pandas dependency)
categorical_idx = [2] # house_condition
numerical_idx = [0, 1, 3] # BHK, total_sqft, location_cluster

preprocessor = ColumnTransformer([
    ('cat', OneHotEncoder(handle_unknown='ignore'), categorical_idx),
    ('num', StandardScaler(), numerical_idx)
])

# Pipelines
models = {
    'RandomForest': Pipeline([('pre', preprocessor), ('regressor', RandomForestRegressor(n_estimators=100, random_state=42))]),
    'GradientBoosting': Pipeline([('pre', preprocessor), ('regressor', GradientBoostingRegressor(random_state=42))])
}

best_score = -np.inf
best_model = None

# Train and evaluate
for name, model in models.items():
    # Pass Numpy Arrays (.values) to ensure pipeline learns to handle arrays
    model.fit(X_train.values, y_train)
    y_pred = model.predict(X_test.values)
    r2 = r2_score(y_test, y_pred)
    mae = mean_absolute_error(y_test, y_pred)
    rmse = mean_squared_error(y_test, y_pred) ** 0.5
    print(f"\n📈 {name} Evaluation:")
    print("R² Score:", round(r2, 3))
    print("MAE:", round(mae, 2))
    print("RMSE:", round(rmse, 2))

    if r2 > best_score:
        best_score = r2
        best_model = model

# Save best model
joblib.dump(best_model, "zeo_price_predictor.pkl")
print("\n✅ Best model saved as zeo_price_predictor.pkl")
