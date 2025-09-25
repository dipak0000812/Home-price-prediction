import pandas as pd
import numpy as np
import joblib
import matplotlib.pyplot as plt

from sklearn.model_selection import train_test_split, GridSearchCV
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor, GradientBoostingRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.cluster import KMeans

# Load dataset
df = pd.read_csv("nashik_apartments.csv")
print("\U0001F4CA Available columns:", df.columns.tolist())

# Clean and engineer features
df = df.dropna(subset=['BHK', 'total_sqft', 'price_in_rupees'])
df = df[(df['total_sqft'] > 300) & (df['total_sqft'] < 10000)]
df['price_per_sqft'] = df['price_in_rupees'] / df['total_sqft']
df['bhk_per_sqft'] = df['BHK'] / df['total_sqft']
df['log_price'] = np.log1p(df['price_in_rupees'])

# Cluster latitude and longitude into location groups
coords = df[['latitude', 'longitude']]
kmeans = KMeans(n_clusters=5, random_state=42)
df['location_cluster'] = kmeans.fit_predict(coords)

# Remove outliers using IQR for price_per_sqft
Q1 = df['price_per_sqft'].quantile(0.25)
Q3 = df['price_per_sqft'].quantile(0.75)
IQR = Q3 - Q1
df = df[(df['price_per_sqft'] >= Q1 - 1.5 * IQR) & (df['price_per_sqft'] <= Q3 + 1.5 * IQR)]

# Features and target
features = ['BHK', 'total_sqft', 'house_condition', 'price_per_sqft', 'bhk_per_sqft', 'location_cluster']
target = 'price_in_rupees'

X = df[features]
y = df[target]

# Train/test split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Preprocessor
categorical = ['house_condition']
numerical = ['BHK', 'total_sqft', 'price_per_sqft', 'bhk_per_sqft', 'location_cluster']

preprocessor = ColumnTransformer([
    ('cat', OneHotEncoder(handle_unknown='ignore'), categorical),
    ('num', StandardScaler(), numerical)
])

# Pipelines
models = {
    'LinearRegression': Pipeline([('pre', preprocessor), ('regressor', LinearRegression())]),
    'RandomForest': Pipeline([('pre', preprocessor), ('regressor', RandomForestRegressor(random_state=42))]),
    'GradientBoosting': Pipeline([('pre', preprocessor), ('regressor', GradientBoostingRegressor(random_state=42))])
}

best_score = -np.inf
best_model = None

# Train and evaluate
for name, model in models.items():
    model.fit(X_train, y_train)
    y_pred = model.predict(X_test)
    r2 = r2_score(y_test, y_pred)
    mae = mean_absolute_error(y_test, y_pred)
    rmse = mean_squared_error(y_test, y_pred) ** 0.5
    print(f"\n\U0001F4C8 {name} Evaluation:")
    print("R² Score:", round(r2, 3))
    print("MAE:", round(mae, 2))
    print("RMSE:", round(rmse, 2))

    if r2 > best_score:
        best_score = r2
        best_model = model

# Save best model
joblib.dump(best_model, "zeo_price_predictor.pkl")
print("\n✅ Best model saved as zeo_price_predictor.pkl")
