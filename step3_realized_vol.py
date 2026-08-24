import pandas as pd
import numpy as np

print("Loading log returns...")
log_returns = pd.read_pickle("log_returns.pkl")

WINDOW = 20
TRADING_DAYS_PER_YEAR = 252

print("Computing rolling volatility...")
rolling_vol = log_returns.rolling(window=WINDOW).std() * np.sqrt(TRADING_DAYS_PER_YEAR)

print("Rolling vol shape:", rolling_vol.shape)
print("\nLast 5 rows (most recent vol):")
print(rolling_vol.tail())

print("\nMean annualized vol per ticker:")
print(rolling_vol.mean().round(3).sort_values(ascending=False))

print("\nSaving rolling volatility...")
rolling_vol.to_pickle("rolling_vol.pkl")
print("Saved rolling_vol.pkl")