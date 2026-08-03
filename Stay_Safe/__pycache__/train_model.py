# =====================================================
# 🚨 Delhi Unsafe Area Prediction Model (Final Version)
# Author: Lenika
# =====================================================

# STEP 1: Import Libraries
import pandas as pd
import numpy as np
import folium
from folium.plugins import HeatMap
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import classification_report
import joblib
import matplotlib.pyplot as plt

# STEP 2: Load Your Dataset
df = pd.read_csv("crime.csv")
print("✅ Data Loaded Successfully!")
print(df.head())

# STEP 3: Basic Cleaning
df = df.rename(columns={"lat": "Latitude", "long": "Longitude"})
df = df.dropna(subset=["Latitude", "Longitude"])

# STEP 4: Feature Engineering (temporary — adds random time info)
np.random.seed(42)
df["hour"] = np.random.randint(0, 24, size=len(df))
df["weekday"] = np.random.randint(0, 7, size=len(df))
df["is_night"] = df["hour"].apply(lambda h: 1 if (h >= 21 or h <= 5) else 0)
df["is_weekend"] = df["weekday"].isin([5, 6]).astype(int)

# Aggregate crime data by location
agg = df.groupby(["Latitude", "Longitude"]).size().reset_index(name="crime_count")
threshold = agg["crime_count"].median()
agg["unsafe"] = (agg["crime_count"] > threshold).astype(int)

print("✅ Data prepared for model:")
print(agg.head())

# STEP 5: Prepare Features & Target
X = agg[["Latitude", "Longitude"]]
y = agg["unsafe"]

# Standardize coordinates
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# Split data
X_train, X_test, y_train, y_test = train_test_split(X_scaled, y, test_size=0.2, random_state=42)

# STEP 6: Train Model
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)
print("\n✅ Model trained successfully!")

# STEP 7: Evaluate Model
y_pred = model.predict(X_test)
print("\n📊 Model Performance:\n")
print(classification_report(y_test, y_pred))

# STEP 8: Visualize Unsafe Areas
m = folium.Map(location=[28.6139, 77.2090], zoom_start=11)
heat_data = [[row["Latitude"], row["Longitude"], row["crime_count"]] for _, row in agg.iterrows()]
HeatMap(heat_data, radius=8).add_to(m)
m.save("delhi_unsafe_heatmap.html")
print("\n🗺️ Heatmap created! Open 'delhi_unsafe_heatmap.html' to view unsafe areas.")

# STEP 9: Save Model and Scaler
joblib.dump(model, "unsafe_area_model.pkl")
joblib.dump(scaler, "scaler.joblib")
print("\n💾 Model and scaler saved successfully!")
