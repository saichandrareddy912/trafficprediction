# ------------------------------------------------------------
# TRAFFIC PREDICTION PROJECT (Hyderabad-style Prediction)
# Using Metro Interstate Traffic Volume dataset (your file)
# ------------------------------------------------------------

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
import joblib
import datetime

# ------------------------------------------------------------
# 1. LOAD DATA
# ------------------------------------------------------------
# Replace file name with your actual CSV file if different
df = pd.read_csv("Metro_Interstate_Traffic_Volume_test.csv")

print("Dataset Loaded Successfully!")
print(df.head())

# ------------------------------------------------------------
# 2. CLEAN AND PREPARE DATA
# ------------------------------------------------------------

# Convert date_time column properly
df['date_time'] = pd.to_datetime(df['date_time'])

# We already have year, month, day, hour in your dataset
# So we use them directly

# Select features for model
features = df[['hour', 'day', 'month', 'year', 'temp', 
               'rain_1h', 'snow_1h', 'clouds_all']]

target = df['traffic_volume']

# ------------------------------------------------------------
# 3. TRAIN-TEST SPLIT
# ------------------------------------------------------------
X_train, X_test, y_train, y_test = train_test_split(
    features, target, test_size=0.2, random_state=42
)

# ------------------------------------------------------------
# 4. TRAIN MODEL
# ------------------------------------------------------------
model = RandomForestRegressor(n_estimators=300, random_state=42)
model.fit(X_train, y_train)

print("\nModel training completed!")

# Save model for future use
joblib.dump(model, "traffic_model.pkl")
print("Model saved as traffic_model.pkl")

# ------------------------------------------------------------
# 5. FUNCTION TO PREDICT TRAFFIC FOR USER INPUT
# ------------------------------------------------------------
def predict_traffic(date_input, time_input):
    dt = pd.to_datetime(date_input + " " + time_input)

    # Hyderabad-like estimated weather since model requires temp/rain/snow/clouds
    temp = 28    # Replace with API later if needed
    rain = 0
    snow = 0
    clouds = 20  # fairly clear skies

    input_data = pd.DataFrame({
        "hour": [dt.hour],
        "day": [dt.day],
        "month": [dt.month],
        "year": [dt.year],
        "temp": [temp],
        "rain_1h": [rain],
        "snow_1h": [snow],
        "clouds_all": [clouds]
    })

    predicted_volume = model.predict(input_data)[0]

    # Convert traffic volume to level
    if predicted_volume < 2000:
        level = "Low"
    elif predicted_volume < 4000:
        level = "Medium"
    else:
        level = "High"

    return int(predicted_volume), level

# ------------------------------------------------------------
# 6. USER INPUT
# ------------------------------------------------------------
print("\n--- Traffic Prediction System ---")
date_input = input("Enter travel date (YYYY-MM-DD): ")
time_input = input("Enter travel time (HH:MM): ")

prediction, level = predict_traffic(date_input, time_input)

print("\nPredicted Traffic Volume:", prediction)
print("Traffic Level:", level)

# ------------------------------------------------------------
# 7. VISUALIZATION: TRAFFIC VOLUME OVER TIME
# ------------------------------------------------------------
plt.figure(figsize=(13,5))
plt.plot(df['date_time'], df['traffic_volume'])
plt.title("Traffic Volume Over Time")
plt.xlabel("Date")
plt.ylabel("Traffic Volume")
plt.grid(True)
plt.show()

# ------------------------------------------------------------
# 8. HEATMAP: WEEKDAY vs HOUR (optional)
# ------------------------------------------------------------
df['weekday'] = df['date_time'].dt.weekday
pivot = df.pivot_table(values='traffic_volume', index='weekday', columns='hour')

plt.figure(figsize=(12,6))
sns.heatmap(pivot, cmap="Reds")
plt.title("Traffic Heatmap (Weekday vs Hour)")
plt.show()
