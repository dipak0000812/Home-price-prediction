import pandas as pd

# Load the dataset
df = pd.read_csv("nashik_apartments.csv")

# --- Step 1: Drop duplicates and missing values ---
df.drop_duplicates(inplace=True)
df.dropna(subset=['price', 'total_sqft', 'BHK'], inplace=True)

# --- Step 2: Convert columns to numeric ---
df['price'] = pd.to_numeric(df['price'], errors='coerce')
df['total_sqft'] = pd.to_numeric(df['total_sqft'], errors='coerce')
df['BHK'] = pd.to_numeric(df['BHK'], errors='coerce')

# Drop rows with invalid data after conversion
df.dropna(subset=['price', 'total_sqft', 'BHK'], inplace=True)

# --- Step 3: Create price per sqft feature ---
df['price_per_sqft'] = df['price'] / df['total_sqft']

# --- Step 4: Normalize house_condition column ---
df['house_condition'] = df['house_condition'].str.lower().str.strip()
df['house_condition'] = df['house_condition'].replace({
    'needs renovation': 'needs repair',
    'average': 'good',
    'bad': 'needs repair'
})

# --- Step 5: Clean locality column if present ---
if 'locality' in df.columns:
    df['locality'] = df['locality'].astype(str).str.lower().str.strip()

# --- Optional: Remove outliers (optional step to improve model accuracy) ---
# You can filter unrealistic values (e.g., too high or too low price_per_sqft)
df = df[(df['price_per_sqft'] > 1000) & (df['price_per_sqft'] < 10000)]

# --- Step 6: Save the cleaned dataset ---
df.to_csv("cleaned_nashik_apartments.csv", index=False)
print("✅ Dataset cleaned and saved as cleaned_nashik_apartments.csv")
