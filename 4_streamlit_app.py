import streamlit as st
import pandas as pd
import plotly.express as px

#Configure Streamlit page settings with wide layout
st.set_page_config(page_title="Stock Dashboard", layout="wide")
st.title(" Stock Market Dashboard")

# Load data
agg1 = pd.read_parquet('data/agg1.parquet')
agg2 = pd.read_parquet('data/agg2.parquet')
agg3 = pd.read_parquet('data/agg3.parquet')

#Remove rows with missing ticker values to ensure clean data for filtering
agg1 = agg1.dropna(subset=['ticker'])
agg3 = agg3.dropna(subset=['ticker'])

#Convert trade_date columns with missing ticker values to ensure clean data for filtering
agg1['trade_date'] = pd.to_datetime(agg1['trade_date'])
agg3['trade_date'] = pd.to_datetime(agg3['trade_date'])

# Filters
st.sidebar.header("Filters")
date_range = st.sidebar.date_input("Date Range", [agg1['trade_date'].min(), agg1['trade_date'].max()])
ticker = st.sidebar.selectbox("Ticker", ['All'] + list(agg1['ticker'].unique()))

# Apply filters
df1 = agg1[(agg1['trade_date'] >= pd.to_datetime(date_range[0])) & (agg1['trade_date'] <= pd.to_datetime(date_range[1]))]
df3 = agg3[(agg3['trade_date'] >= pd.to_datetime(date_range[0])) & (agg3['trade_date'] <= pd.to_datetime(date_range[1]))]
if ticker != 'All':
    df1 = df1[df1['ticker'] == ticker]
    df3 = df3[df3['ticker'] == ticker]

# Charts
st.plotly_chart(px.line(df1, x='trade_date', y='close_price', color='ticker', title="Daily Avg Close"))
st.plotly_chart(px.bar(agg2, x='sector', y='volume', title="Avg Volume by Sector"))
st.plotly_chart(px.line(df3, x='trade_date', y='daily_return', color='ticker', title="Daily Returns"))