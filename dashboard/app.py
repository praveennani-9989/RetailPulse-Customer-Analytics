from pathlib import Path
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt


st.set_page_config(
    page_title="RetailPulse Dashboard",
    page_icon="🛍️",
    layout="wide"
)


BASE_DIR = Path(__file__).resolve().parent.parent


rfm = pd.read_csv(BASE_DIR / "data" / "processed" / "customer_segments.csv")
forecast = pd.read_csv(BASE_DIR / "data" / "processed" / "sales_forecast.csv")


st.title("🛍️ RetailPulse Dashboard")
st.subheader("Customer Analytics & Demand Forecasting")


st.header("📊 Customer Segments")

segment_counts = rfm["Customer_Segment"].value_counts()

col1, col2 = st.columns([1, 2])

with col1:
    st.write("### Customer Segment Count")
    st.dataframe(segment_counts)

with col2:
    fig, ax = plt.subplots(figsize=(8, 5))
    segment_counts.plot(kind="bar", ax=ax)
    ax.set_title("Customer Segment Distribution")
    ax.set_xlabel("Customer Segment")
    ax.set_ylabel("Number of Customers")
    plt.xticks(rotation=45)
    st.pyplot(fig)


st.header("📈 Sales Forecast")

st.write("### Forecast Data")
st.dataframe(forecast)

fig2, ax2 = plt.subplots(figsize=(10, 5))

ax2.plot(
    forecast["Day"],
    forecast["Forecast_Sales"],
    marker="o"
)

ax2.set_title("30-Day Sales Forecast")
ax2.set_xlabel("Day")
ax2.set_ylabel("Forecast Sales")

st.pyplot(fig2)


st.markdown("---")
st.markdown("Developed by **Praveen Kumar** | RetailPulse Project")
