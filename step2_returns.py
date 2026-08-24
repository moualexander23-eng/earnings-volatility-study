import pandas as pd
import numpy as np

print("Loading prices...")
prices = pd.read_pickle("prices_raw.pkl")

print("Extracting Close prices...")
close = prices.xs("Close", level="Price", axis=1)
print("Close prices shape:", close.shape)
print(close.head())

print("\nComputing log returns...")
log_returns = np.log(close / close.shift(1))
log_returns = log_returns.dropna(how="all")

print("Log returns shape:", log_returns.shape)
print(log_returns.head())

print("\nSaving log returns...")
log_returns.to_pickle("log_returns.pkl")
close.to_pickle("close_prices.pkl")
print("Saved log_returns.pkl and close_prices.pkl")
