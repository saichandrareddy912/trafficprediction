import streamlit as st
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime
import joblib
import os

# Page configuration
st.set_page_config(
    page_title="Traffic Prediction Model",
    page_icon="🚗",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
    <style>
    .main-header {
        font-size: 3rem;
        font-weight: bold;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 2rem;
    }
    .prediction-box {
        background-color: #f0f2f6;
        padding: 1.5rem;
        border-radius: 10px;
        border-left: 5px solid #1f77b4;
    }
    .metric-card {
        background-color: white;
        padding: 1rem;
        border-radius: 5px;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
    }
    </style>
""", unsafe_allow_html=True)

@st.cache_data
def load_data():
    """Load and cache the dataset"""
    df = pd.read_csv("Metro_Interstate_Traffic_Volume_test.csv")
    return df

@st.cache_data
def preprocess_data(df):
    """Preprocess the data for modeling"""
    # Create a copy to avoid modifying cached data
    df_processed = df.copy()
    
    # Convert date_time to datetime
    df_processed['date_time'] = pd.to_datetime(df_processed['date_time'])
    
    # Extract hour from hour column (it's in HH:MM format)
    df_processed['hour'] = df_processed['hour'].astype(str).str.split(':').str[0].astype(int)
    
    # Handle holiday column - convert to binary (1 if holiday, 0 if None)
    df_processed['is_holiday'] = df_processed['holiday'].notna().astype(int)
    
    # Encode weather_main and weather_description
    le_weather_main = LabelEncoder()
    le_weather_desc = LabelEncoder()
    
    df_processed['weather_main_encoded'] = le_weather_main.fit_transform(
        df_processed['weather_main'].fillna('Unknown')
    )
    df_processed['weather_desc_encoded'] = le_weather_desc.fit_transform(
        df_processed['weather_description'].fillna('Unknown')
    )
    
    # Select features for modeling
    feature_columns = [
        'hour', 'day', 'month', 'year', 
        'temp', 'rain_1h', 'snow_1h', 'clouds_all',
        'is_holiday', 'weather_main_encoded', 'weather_desc_encoded'
    ]
    
    X = df_processed[feature_columns]
    y = df_processed['traffic_volume']
    
    return X, y, df_processed, le_weather_main, le_weather_desc

@st.cache_resource
def train_model(X, y):
    """Train the Random Forest model"""
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )
    
    model = RandomForestRegressor(
        n_estimators=200,
        max_depth=20,
        min_samples_split=5,
        min_samples_leaf=2,
        random_state=42,
        n_jobs=-1
    )
    
    model.fit(X_train, y_train)
    
    # Calculate metrics
    y_train_pred = model.predict(X_train)
    y_test_pred = model.predict(X_test)
    
    train_mae = mean_absolute_error(y_train, y_train_pred)
    test_mae = mean_absolute_error(y_test, y_test_pred)
    train_r2 = r2_score(y_train, y_train_pred)
    test_r2 = r2_score(y_test, y_test_pred)
    
    return model, X_train, X_test, y_train, y_test, y_test_pred, {
        'train_mae': train_mae,
        'test_mae': test_mae,
        'train_r2': train_r2,
        'test_r2': test_r2
    }

def predict_traffic(model, date, hour, temp, rain_1h, snow_1h, clouds_all, 
                   is_holiday, weather_main_encoded, weather_desc_encoded,
                   le_weather_main, le_weather_desc, weather_main, weather_description):
    """Make a prediction for given inputs"""
    # Encode weather if provided
    if weather_main:
        try:
            weather_main_encoded = le_weather_main.transform([weather_main])[0]
        except:
            weather_main_encoded = 0
    else:
        weather_main_encoded = 0
    
    if weather_description:
        try:
            weather_desc_encoded = le_weather_desc.transform([weather_description])[0]
        except:
            weather_desc_encoded = 0
    else:
        weather_desc_encoded = 0
    
    input_data = pd.DataFrame({
        'hour': [hour],
        'day': [date.day],
        'month': [date.month],
        'year': [date.year],
        'temp': [temp],
        'rain_1h': [rain_1h],
        'snow_1h': [snow_1h],
        'clouds_all': [clouds_all],
        'is_holiday': [1 if is_holiday else 0],
        'weather_main_encoded': [weather_main_encoded],
        'weather_desc_encoded': [weather_desc_encoded]
    })
    
    prediction = model.predict(input_data)[0]
    return int(prediction)

def get_traffic_level(volume):
    """Categorize traffic volume into levels"""
    if volume < 2000:
        return "Low", "🟢"
    elif volume < 4000:
        return "Medium", "🟡"
    else:
        return "High", "🔴"

# Main App
def main():
    st.markdown('<h1 class="main-header">🚗 Traffic Volume Prediction Model</h1>', unsafe_allow_html=True)
    
    # Load data
    with st.spinner("Loading data..."):
        df = load_data()
    
    # Sidebar
    st.sidebar.title("Navigation")
    page = st.sidebar.radio("Choose a page", ["📊 Data Overview", "🤖 Model Training", "🔮 Predict Traffic", "📈 Visualizations"])
    
    if page == "📊 Data Overview":
        st.header("Dataset Overview")
        
        col1, col2, col3, col4 = st.columns(4)
        with col1:
            st.metric("Total Records", f"{len(df):,}")
        with col2:
            st.metric("Features", len(df.columns))
        with col3:
            st.metric("Date Range", f"{df['date_time'].min()[:10]} to {df['date_time'].max()[:10]}")
        with col4:
            st.metric("Avg Traffic Volume", f"{df['traffic_volume'].mean():.0f}")
        
        st.subheader("Dataset Preview")
        st.dataframe(df.head(20), use_container_width=True)
        
        st.subheader("Dataset Statistics")
        st.dataframe(df.describe(), use_container_width=True)
        
        st.subheader("Missing Values")
        missing = df.isnull().sum()
        st.bar_chart(missing[missing > 0])
    
    elif page == "🤖 Model Training":
        st.header("Model Training & Performance")
        
        if st.button("Train Model", type="primary"):
            with st.spinner("Preprocessing data..."):
                X, y, df_processed, le_weather_main, le_weather_desc = preprocess_data(df)
            
            with st.spinner("Training Random Forest model (this may take a minute)..."):
                model, X_train, X_test, y_train, y_test, y_test_pred, metrics = train_model(X, y)
            
            # Save model and encoders
            joblib.dump(model, "traffic_model.pkl")
            joblib.dump(le_weather_main, "le_weather_main.pkl")
            joblib.dump(le_weather_desc, "le_weather_desc.pkl")
            
            st.success("✅ Model trained successfully!")
            
            # Display metrics
            col1, col2, col3, col4 = st.columns(4)
            with col1:
                st.metric("Train MAE", f"{metrics['train_mae']:.2f}")
            with col2:
                st.metric("Test MAE", f"{metrics['test_mae']:.2f}")
            with col3:
                st.metric("Train R²", f"{metrics['train_r2']:.4f}")
            with col4:
                st.metric("Test R²", f"{metrics['test_r2']:.4f}")
            
            # Feature importance
            st.subheader("Feature Importance")
            feature_importance = pd.DataFrame({
                'Feature': X.columns,
                'Importance': model.feature_importances_
            }).sort_values('Importance', ascending=False)
            
            fig = px.bar(
                feature_importance,
                x='Importance',
                y='Feature',
                orientation='h',
                title="Random Forest Feature Importance",
                labels={'Importance': 'Importance Score', 'Feature': 'Feature Name'}
            )
            fig.update_layout(height=400)
            st.plotly_chart(fig, use_container_width=True)
            
            # Prediction vs Actual
            st.subheader("Prediction vs Actual (Test Set)")
            sample_size = min(100, len(y_test))
            sample_indices = np.random.choice(len(y_test), sample_size, replace=False)
            
            fig = go.Figure()
            fig.add_trace(go.Scatter(
                x=y_test.iloc[sample_indices],
                y=y_test_pred[sample_indices],
                mode='markers',
                name='Predictions',
                marker=dict(color='blue', size=5)
            ))
            fig.add_trace(go.Scatter(
                x=[y_test.min(), y_test.max()],
                y=[y_test.min(), y_test.max()],
                mode='lines',
                name='Perfect Prediction',
                line=dict(color='red', dash='dash')
            ))
            fig.update_layout(
                xaxis_title="Actual Traffic Volume",
                yaxis_title="Predicted Traffic Volume",
                title="Prediction Accuracy"
            )
            st.plotly_chart(fig, use_container_width=True)
    
    elif page == "🔮 Predict Traffic":
        st.header("Traffic Volume Prediction")
        
        # Check if model exists
        if not os.path.exists("traffic_model.pkl"):
            st.warning("⚠️ Model not found. Please train the model first from the 'Model Training' page.")
        else:
            # Load model and encoders
            model = joblib.load("traffic_model.pkl")
            le_weather_main = joblib.load("le_weather_main.pkl")
            le_weather_desc = joblib.load("le_weather_desc.pkl")
            
            # Get unique weather values for dropdowns
            _, _, df_processed, _, _ = preprocess_data(df)
            unique_weather_main = sorted(df_processed['weather_main'].dropna().unique().tolist())
            unique_weather_desc = sorted(df_processed['weather_description'].dropna().unique().tolist())
            
            # Input form
            col1, col2 = st.columns(2)
            
            with col1:
                st.subheader("Date & Time")
                date_input = st.date_input("Select Date", value=datetime.now().date())
                hour_input = st.slider("Hour of Day", 0, 23, 12)
            
            with col2:
                st.subheader("Weather Conditions")
                temp_input = st.slider("Temperature (Kelvin)", 240.0, 310.0, 280.0, 0.1)
                rain_input = st.number_input("Rain (mm in last hour)", 0.0, 50.0, 0.0, 0.1)
                snow_input = st.number_input("Snow (mm in last hour)", 0.0, 10.0, 0.0, 0.1)
                clouds_input = st.slider("Cloud Coverage (%)", 0, 100, 20)
            
            col3, col4 = st.columns(2)
            with col3:
                is_holiday = st.checkbox("Is it a holiday?")
                weather_main_input = st.selectbox("Weather Main", ["None"] + unique_weather_main)
            with col4:
                weather_desc_input = st.selectbox("Weather Description", ["None"] + unique_weather_desc)
            
            if st.button("Predict Traffic Volume", type="primary"):
                # Convert date to datetime
                date_dt = datetime.combine(date_input, datetime.min.time())
                
                # Prepare weather inputs
                weather_main_val = None if weather_main_input == "None" else weather_main_input
                weather_desc_val = None if weather_desc_input == "None" else weather_desc_input
                
                # Make prediction
                prediction = predict_traffic(
                    model, date_dt, hour_input, temp_input, rain_input, 
                    snow_input, clouds_input, is_holiday, 0, 0,
                    le_weather_main, le_weather_desc, weather_main_val, weather_desc_val
                )
                
                level, emoji = get_traffic_level(prediction)
                
                # Display result
                st.markdown("---")
                st.markdown('<div class="prediction-box">', unsafe_allow_html=True)
                
                col_result1, col_result2, col_result3 = st.columns([1, 2, 1])
                with col_result2:
                    st.markdown(f"### {emoji} Predicted Traffic Volume")
                    st.markdown(f"# {prediction:,} vehicles")
                    st.markdown(f"### Traffic Level: **{level}**")
                
                st.markdown('</div>', unsafe_allow_html=True)
                
                # Additional info
                st.info(f"💡 This prediction is based on the selected conditions. Traffic volume typically ranges from {df['traffic_volume'].min():,} to {df['traffic_volume'].max():,} vehicles.")
    
    elif page == "📈 Visualizations":
        st.header("Data Visualizations")
        
        # Preprocess for visualizations
        df_processed = df.copy()
        df_processed['date_time'] = pd.to_datetime(df_processed['date_time'])
        df_processed['hour'] = df_processed['hour'].astype(str).str.split(':').str[0].astype(int)
        df_processed['weekday'] = pd.to_datetime(df_processed['date_time']).dt.day_name()
        
        # Traffic over time
        st.subheader("Traffic Volume Over Time")
        fig = px.line(
            df_processed.head(1000),  # Sample for performance
            x='date_time',
            y='traffic_volume',
            title="Traffic Volume Trend",
            labels={'date_time': 'Date', 'traffic_volume': 'Traffic Volume'}
        )
        st.plotly_chart(fig, use_container_width=True)
        
        # Traffic by hour
        st.subheader("Average Traffic Volume by Hour of Day")
        hourly_avg = df_processed.groupby('hour')['traffic_volume'].mean().reset_index()
        fig = px.bar(
            hourly_avg,
            x='hour',
            y='traffic_volume',
            title="Average Traffic Volume by Hour",
            labels={'hour': 'Hour of Day', 'traffic_volume': 'Average Traffic Volume'}
        )
        st.plotly_chart(fig, use_container_width=True)
        
        # Traffic by weekday
        st.subheader("Average Traffic Volume by Day of Week")
        weekday_order = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
        weekday_avg = df_processed.groupby('weekday')['traffic_volume'].mean().reindex(weekday_order).reset_index()
        fig = px.bar(
            weekday_avg,
            x='weekday',
            y='traffic_volume',
            title="Average Traffic Volume by Weekday",
            labels={'weekday': 'Day of Week', 'traffic_volume': 'Average Traffic Volume'}
        )
        st.plotly_chart(fig, use_container_width=True)
        
        # Traffic by weather
        st.subheader("Average Traffic Volume by Weather Condition")
        weather_avg = df_processed.groupby('weather_main')['traffic_volume'].mean().sort_values(ascending=False).reset_index()
        fig = px.bar(
            weather_avg,
            x='weather_main',
            y='traffic_volume',
            title="Average Traffic Volume by Weather",
            labels={'weather_main': 'Weather Condition', 'traffic_volume': 'Average Traffic Volume'}
        )
        fig.update_xaxes(tickangle=45)
        st.plotly_chart(fig, use_container_width=True)
        
        # Heatmap: Hour vs Weekday
        st.subheader("Traffic Heatmap: Hour vs Day of Week")
        pivot_data = df_processed.pivot_table(
            values='traffic_volume',
            index='weekday',
            columns='hour',
            aggfunc='mean'
        )
        pivot_data = pivot_data.reindex(weekday_order)
        
        fig = px.imshow(
            pivot_data,
            labels=dict(x="Hour of Day", y="Day of Week", color="Traffic Volume"),
            title="Traffic Volume Heatmap",
            aspect="auto",
            color_continuous_scale="Reds"
        )
        st.plotly_chart(fig, use_container_width=True)

if __name__ == "__main__":
    main()

