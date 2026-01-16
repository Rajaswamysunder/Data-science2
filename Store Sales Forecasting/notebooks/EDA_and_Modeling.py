# %% [markdown]
# # Store Sales Forecasting - EDA & Modeling
# 
# This notebook explores the store sales dataset, performs Exploratory Data Analysis (EDA), and builds Time Series models.

# %%
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from statsmodels.tsa.seasonal import seasonal_decompose
from statsmodels.tsa.holtwinters import ExponentialSmoothing
from sklearn.metrics import mean_squared_error, mean_absolute_error

# Set plot style
plt.style.use('ggplot')
sns.set_context("talk")

# %% [markdown]
# ## 1. Load Data

# %%
df = pd.read_csv('../data/store_sales.csv')
df['Date'] = pd.to_datetime(df['Date'])
df.set_index('Date', inplace=True)
print(df.head())
print(df.info())

# %% [markdown]
# ## 2. Exploratory Data Analysis (EDA)

# %%
# Plot Sales Over Time
plt.figure(figsize=(15, 6))
plt.plot(df['Sales'], label='Daily Sales')
plt.title('Daily Store Sales Over Time')
plt.xlabel('Date')
plt.ylabel('Sales')
plt.legend()
plt.show()

# %% [markdown]
# ### Observations
# - There is a clear upward trend.
# - There is visible weekly seasonality.
# - Some spikes indicate holidays.

# %%
# Decompose the Time Series
result = seasonal_decompose(df['Sales'], model='additive', period=7)
result.plot()
plt.show()

# %% [markdown]
# ## 3. Modeling with Holt-Winters Exponential Smoothing
# We use Holt-Winters because it handles both Trend and Seasonality.

# %%
# Train/Test Split
train_size = int(len(df) * 0.85)
train, test = df.iloc[:train_size], df.iloc[train_size:]

print(f"Train samples: {len(train)}, Test samples: {len(test)}")

# %%
# Train Model
model = ExponentialSmoothing(
    train['Sales'], 
    seasonal_periods=7, 
    trend='add', 
    seasonal='add', 
    damped_trend=True
).fit()

# Forecast
predictions = model.forecast(len(test))

# %% [markdown]
# ## 4. Evaluation

# %%
# Compare visually
plt.figure(figsize=(15, 6))
plt.plot(train['Sales'], label='Train')
plt.plot(test['Sales'], label='Test')
plt.plot(test.index, predictions, label='Forecast', linestyle='--')
plt.title('Sales Forecast vs Actuals')
plt.legend()
plt.show()

# %%
# Metrics
mae = mean_absolute_error(test['Sales'], predictions)
rmse = np.sqrt(mean_squared_error(test['Sales'], predictions))

print(f"Mean Absolute Error (MAE): {mae:.2f}")
print(f"Root Mean Squared Error (RMSE): {rmse:.2f}")

# %% [markdown]
# ## 5. Conclusion
# The Holt-Winters model captures the weekly seasonality and upward trend reasonably well. 
# Further improvements could involve:
# - Using Prophet to better handle holidays.
# - Adding external regressors (like 'Customers' count).
