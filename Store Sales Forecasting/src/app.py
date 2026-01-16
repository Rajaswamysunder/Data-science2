import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
from datetime import timedelta
from statsmodels.tsa.holtwinters import ExponentialSmoothing

# Page Config
st.set_page_config(page_title="Store Sales Forecasting", layout="wide")

st.title("📈 Store Sales Forecasting Dashboard")
st.markdown("Predict daily sales using historical data and Time Series Forecasting.")

# Load Data
@st.cache_data
def load_data():
    df = pd.read_csv('data/store_sales.csv')
    df['Date'] = pd.to_datetime(df['Date'])
    return df

try:
    df = load_data()
except FileNotFoundError:
    st.error("Data file not found. Please run `generate_data.py` first.")
    st.stop()

# Sidebar
st.sidebar.header("Settings")
forecast_days = st.sidebar.slider("Forecast Days", min_value=7, max_value=90, value=30)
show_data = st.sidebar.checkbox("Show Raw Data", False)

# Main Section
col1, col2 = st.columns(2)
with col1:
    st.metric("Total Days Recorded", len(df))
with col2:
    st.metric("Average Daily Sales", f"${df['Sales'].mean():.2f}")

# Visualization
st.subheader("Historical Sales Trends")
fig = px.line(df, x='Date', y='Sales', title='Daily Sales Over Time')
st.plotly_chart(fig, use_container_width=True)

if show_data:
    st.write(df)

# Forecasting
st.subheader(f"📊 Sales Forecast for Next {forecast_days} Days")

if st.button("Generate Forecast"):
    with st.spinner("Training model..."):
        # Prepare data
        ts_data = df.set_index('Date')['Sales']
        
        # Model: Exponential Smoothing (Holt-Winters)
        model = ExponentialSmoothing(
            ts_data, 
            seasonal_periods=7, 
            trend='add', 
            seasonal='add'
        ).fit()
        
        # Forecast
        forecast = model.forecast(forecast_days)
        
        # Create Forecast DataFrame
        last_date = df['Date'].iloc[-1]
        forecast_dates = pd.date_range(start=last_date + timedelta(days=1), periods=forecast_days)
        forecast_df = pd.DataFrame({'Date': forecast_dates, 'Predicted Sales': forecast})
        
        # Plot Result
        fig_forecast = px.line(df, x='Date', y='Sales', title='Historical vs Forecast')
        fig_forecast.add_scatter(x=forecast_df['Date'], y=forecast_df['Predicted Sales'], mode='lines', name='Forecast', line=dict(color='red', dash='dash'))
        
        st.plotly_chart(fig_forecast, use_container_width=True)
        st.dataframe(forecast_df)

        st.success("Forecast generated successfully!")

# Footer
st.markdown("---")
st.markdown("Created with ❤️ by your Data Science Assistant")
