# 📈 Store Sales Forecasting

## 📌 Overview
This project focuses on **Time Series Forecasting** to predict future daily sales for a retail store. Accurate sales forecasting helps businesses optimized inventory levels, plan budgets, and reduce waste.

We use historical sales data to train models like **ARIMA** and **Prophet** to forecast future trends.

## 🚀 Features
- **Exploratory Data Analysis (EDA):** Trend, seasonality, and residual analysis.
- **Time Series Modeling:** Implementation of ARIMA and Facebook Prophet.
- **Interactive Dashboard:** A Streamlit app to explore data and generate forecasts on demand.

## 📂 Project Structure
```
Store Sales Forecasting/
├── data/               # Raw and processed datasets
├── notebooks/          # Jupyter notebooks for analysis and modeling
├── src/                # Source code for the Streamlit dashboard
├── README.md           # Project documentation
└── requirements.txt    # Project dependencies
```

## 🛠 Technologies Used
- **Python** (Pandas, NumPy, Matplotlib, Seaborn)
- **Statsmodels** (ARIMA, Seasonal Decompose)
- **Prophet** (Meta's forecasting tool)
- **Streamlit** (Web Dashboard)
- **Scikit-learn** (Metrics)

## 📊 Dataset
We use a synthetic retail sales dataset containing:
- `Date`: Daily timestamps
- `Sales`: Total sales amount
- `Customers`: Number of customers
- `Holiday`: Boolean flag for holidays

## 🔧 How to Run
1. **Clone the repository** (if you haven't already).
2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```
3. **Run the Dashboard**:
   ```bash
   streamlit run src/app.py
   ```
