import pandas as pd
import numpy as np
from datetime import datetime, timedelta

def generate_sales_data(start_date='2022-01-01', days=730):
    """Generates synthetic daily sales data with seasonality and trend."""
    date_range = pd.date_range(start=start_date, periods=days, freq='D')
    
    # Base sales with valid trend
    trend = np.linspace(1000, 1500, days)
    
    # Weekly seasonality (Sales higher on weekends)
    seasonality = np.array([50, 50, 50, 60, 100, 200, 200] * (days // 7 + 1))[:days]
    
    # Random noise
    noise = np.random.normal(0, 100, days)
    
    # Holidays (Boost in sales)
    holidays = np.random.choice([0, 1], size=days, p=[0.95, 0.05])
    holiday_effect = holidays * 500
    
    sales = trend + seasonality + noise + holiday_effect
    sales = np.maximum(sales, 0) # Ensure no negative sales
    
    customers = (sales / 25) + np.random.normal(0, 5, days) # Approx $25 per customer
    
    df = pd.DataFrame({
        'Date': date_range,
        'Sales': sales.round(2),
        'Customers': customers.astype(int),
        'Holiday': holidays
    })
    
    return df

if __name__ == "__main__":
    print("Generating synthetic sales data...")
    df = generate_sales_data()
    output_path = 'data/store_sales.csv'
    df.to_csv(output_path, index=False)
    print(f"Data saved to {output_path}")
    print(df.head())
