import pandas as pd
import yfinance as yf
import streamlit as st

def get_stock_data(symbols, start_date, end_date):
    """Fetch stock data for multiple symbols"""
    data = {}
    for symbol in symbols:
        try:
            stock = yf.Ticker(symbol)
            data[symbol] = stock.history(start=start_date, end=end_date)['Close']
        except:
            st.error(f"Failed to fetch data for {symbol}")
    return pd.DataFrame(data)

def calculate_returns(data):
    """Calculate daily returns"""
    return data.pct_change().dropna()