import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# Title
st.title("🛍️ RetailPulse Dashboard")
st.header("Customer Analytics & Demand Forecasting")

# Load data
rfm = pd.read_csv('../data/processed/customer_segments.csv')
forecast = pd.read_csv('../data/processed/sales_forecast.csv')

# Customer Segment Section
st.subheader("📊 Customer Segments")

segment_counts = rfm['Customer_Segment'].value_counts()

st.write(segment_counts)

fig, ax = plt.subplots(figsize=(8,5))
segment_counts.plot(kind='bar', ax=ax)
ax.set_title("Customer Segments")
st.pyplot(fig)

# Forecast Section
st.subheader("📈 Sales Forecast")

st.dataframe(forecast.head())

fig2, ax2 = plt.subplots(figsize=(10,5))

ax2.plot(
    forecast['Day'],
    forecast['Forecast_Sales']
)

ax2.set_title('30 Day Sales Forecast')
ax2.set_xlabel('Day')
ax2.set_ylabel('Forecast Sales')

st.pyplot(fig2)