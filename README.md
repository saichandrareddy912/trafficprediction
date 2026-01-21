# Traffic Volume Prediction Model

A Streamlit-based web application for predicting traffic volume using the Metro Interstate Traffic Volume dataset.

## Features

- 📊 **Data Overview**: Explore the dataset with statistics and visualizations
- 🤖 **Model Training**: Train a Random Forest model with performance metrics
- 🔮 **Traffic Prediction**: Interactive interface to predict traffic volume based on various conditions
- 📈 **Visualizations**: Multiple charts and heatmaps to understand traffic patterns

## Installation

1. Install the required dependencies:
```bash
pip install -r requirements.txt
```

## Usage

Run the Streamlit app:
```bash
streamlit run app.py
```

The app will open in your default web browser at `http://localhost:8501`

## How to Use

1. **Data Overview**: View dataset statistics and preview
2. **Model Training**: Click "Train Model" to train the Random Forest model (first time only)
3. **Predict Traffic**: 
   - Select date and time
   - Adjust weather conditions (temperature, rain, snow, clouds)
   - Choose weather type and holiday status
   - Click "Predict Traffic Volume" to get predictions
4. **Visualizations**: Explore traffic patterns through various charts

## Model Details

- **Algorithm**: Random Forest Regressor
- **Features Used**: 
  - Temporal: hour, day, month, year
  - Weather: temperature, rain, snow, cloud coverage
  - Categorical: holiday status, weather conditions
- **Performance Metrics**: MAE (Mean Absolute Error) and R² Score

## Files

- `app.py`: Main Streamlit application
- `Metro_Interstate_Traffic_Volume_test.csv`: Dataset
- `requirements.txt`: Python dependencies
- `traffic_model.pkl`: Trained model (generated after training)
- `le_weather_main.pkl`: Weather main label encoder (generated after training)
- `le_weather_desc.pkl`: Weather description label encoder (generated after training)

