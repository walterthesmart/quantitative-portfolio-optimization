import os
import yfinance as yf

longs = ['IAU', 'GDX', 'COPX', 'XLE', 'XLB', 'XLU', 'XLI', 'XLP', 'EWZ', 'ECH', 'EZA', 'EDZ', 'BITI', 'EWW', 'INDA', 'VNM', 'EWS', 'EWL', 'DXJ', 'EWY', 'EWT', 'SQQQ']
shorts = ['YELP', 'ASAN', 'DOCU', 'CRM', 'PEGA', 'XHB', 'ARKW', 'MNDY', 'WDAY', 'TEAM', 'DDOG']
tickers = longs + shorts

# Download data
print("Downloading data...")
data = yf.download(tickers, start="1980-01-01", end="2026-04-01")
data = data['Close']

# Fill missing data
data = data.ffill().bfill()
data = data.dropna(axis=1)

# Ensure data directory exists
os.makedirs('data/stock_data', exist_ok=True)
data.to_csv('data/stock_data/custom_portfolio.csv')
print("Data saved to data/stock_data/custom_portfolio.csv")
