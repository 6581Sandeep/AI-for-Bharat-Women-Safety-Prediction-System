# model_training.py
import pandas as pd
import joblib
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import RandomForestClassifier

# 1️⃣ Load dataset
df = pd.read_csv("delhi_crime_data.csv")

# 2️⃣ Validate required columns
if not {'latitude', 'longitude', 'crime_present'}.issubset(df.columns):
    raise ValueError("The dataset must have 'latitude', 'longitude', and 'crime_present' columns.")

# 3️⃣ Define features (X) and target (y)
X = df[['latitude', 'longitude']]
y = df['crime_present'].astype(int)  # ensure it's numeric

# 4️⃣ Split data
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# 5️⃣ Scale features
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

# 6️⃣ Train model
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train_scaled, y_train)

# 7️⃣ Save model and scaler
joblib.dump(model, "unsafe_area_model.pkl")
joblib.dump(scaler, "scaler.pkl")

print("✅ Model trained and saved as unsafe_area_model.pkl and scaler.pkl")
