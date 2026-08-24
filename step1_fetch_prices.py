import yfinance as yf
import pandas as pd

print("Starting script...")

TICKERS = [
    "AAPL", "MSFT", "GOOGL", "AMZN", "META", "NVDA", "TSLA",
    "JPM", "GS", "XOM", "CVX", "JNJ", "PFE", "WMT", "DIS",
]

print("About to download data...")
prices = yf.download(TICKERS, period="4y", interval="1d", auto_adjust=True, group_by="ticker")
print("Download complete!")

print("Downloaded prices shape:", prices.shape)
print("First few rows for AAPL:")
print(prices["AAPL"].head())

prices.to_pickle("prices_raw.pkl")
print("Saved prices to prices_raw.pkl")


