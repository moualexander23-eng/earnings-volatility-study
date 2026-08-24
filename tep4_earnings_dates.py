import yfinance as yf
import pandas as pd
import time

TICKERS = [
    "AAPL", "MSFT", "GOOGL", "AMZN", "META", "NVDA", "TSLA",
    "JPM", "GS", "XOM", "CVX", "JNJ", "PFE", "WMT", "DIS",
]

print("Fetching earnings dates for each ticker...")
all_earnings = {}

for ticker in TICKERS:
    try:
        t = yf.Ticker(ticker)
        df = t.get_earnings_dates(limit=40)
        if df is not None and not df.empty:
            all_earnings[ticker] = df
        print(f"✓ {ticker}")
    except Exception as e:
        print(f"✗ {ticker} - skipped (error: {type(e).__name__})")
    time.sleep(0.3)

print(f"Fetched earnings for {len(all_earnings)} tickers")

combined = []
for ticker, df in all_earnings.items():
    d = df.copy()
    d["Ticker"] = ticker
    d = d.reset_index().rename(columns={"Earnings Date": "EarningsDate"})
    combined.append(d)

earnings_long = pd.concat(combined, ignore_index=True)
print("Combined earnings shape:", earnings_long.shape)
print(earnings_long.columns.tolist())
print("\nFirst 10 rows:")
print(earnings_long.head(10))

earnings_long.to_pickle("earnings_raw.pkl")
print("\nSaved earnings_raw.pkl")