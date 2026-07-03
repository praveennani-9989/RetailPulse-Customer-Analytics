# 🛍️ RetailPulse: Customer Analytics & Demand Forecasting System

## 📌 Project Overview

RetailPulse is an end-to-end Data Science project designed to analyze customer behavior, segment customers, forecast sales demand, and predict customer churn using Machine Learning and Time Series Forecasting techniques.

This project helps retail businesses:
- Understand customer purchasing behavior
- Segment customers based on RFM analysis
- Forecast future sales demand
- Predict customer churn
- Visualize business insights through an interactive dashboard

---

## 🚀 Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-Learn
- Statsmodels
- Streamlit
- Machine Learning
- Time Series Forecasting

---

## 📂 Project Structure

```
RetailPulse_Project/

├── dashboard/
│   └── app.py

├── data/
│   ├── raw/
│   └── processed/

├── notebooks/
│   ├── 01_EDA.ipynb
│   ├── 02_Customer_Segmentation.ipynb
│   ├── 03_Demand_Forecasting.ipynb
│   └── 04_Churn_Prediction.ipynb

├── models/

├── reports/

├── images/

├── src/

└── README.md
```

---

## 📊 Project Modules

### 1. Exploratory Data Analysis (EDA)
- Data cleaning
- Missing value handling
- Outlier analysis
- Sales analysis
- Customer analysis

### 2. Customer Segmentation
- RFM Analysis
- K-Means Clustering
- Customer grouping

### 3. Demand Forecasting
- Time Series Analysis
- ADF Test
- Differencing
- ARIMA Model
- 30-Day Sales Forecast

### 4. Customer Churn Prediction
- Feature Engineering
- Random Forest Classifier
- Model Evaluation

### 5. Interactive Dashboard
- Streamlit Dashboard
- Customer Insights
- Sales Forecast Visualization

---

## 📈 Results

### Customer Segmentation
- VIP Customers
- Loyal Customers
- Regular Customers
- At-Risk Customers

### Demand Forecasting
- ARIMA(5,1,0) Model
- 30-Day Sales Prediction

### Churn Prediction
- Random Forest Classifier

---

## ▶️ Run Project

Install dependencies:

```bash
pip install -r requirements.txt
```

Run dashboard:

```bash
streamlit run dashboard/app.py
```

---

## 👨‍💻 Author

Praveenkumar