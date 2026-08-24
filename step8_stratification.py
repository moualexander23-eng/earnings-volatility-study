import pandas as pd
import numpy as np
from scipy import stats

print("Loading data...")
event_study = pd.read_pickle("event_study.pkl")

sector_map = {
    "AAPL": "Technology",
    "MSFT": "Technology",
    "GOOGL": "Technology",
    "AMZN": "Technology",
    "META": "Technology",
    "NVDA": "Technology",
    "TSLA": "Technology",
    "JPM": "Financials",
    "GS": "Financials",
    "XOM": "Energy",
    "CVX": "Energy",
    "JNJ": "Healthcare",
    "PFE": "Healthcare",
    "WMT": "Consumer",
    "DIS": "Consumer",
}

market_cap_map = {
    "AAPL": "Mega",
    "MSFT": "Mega",
    "GOOGL": "Mega",
    "AMZN": "Mega",
    "META": "Mega",
    "NVDA": "Large",
    "TSLA": "Large",
    "JPM": "Large",
    "GS": "Large",
    "XOM": "Large",
    "CVX": "Large",
    "JNJ": "Large",
    "PFE": "Large",
    "WMT": "Large",
    "DIS": "Large",
}

event_study["Sector"] = event_study["Ticker"].map(sector_map)
event_study["MarketCap"] = event_study["Ticker"].map(market_cap_map)

print("\n=== STRATIFICATION BY SECTOR ===")
print("\nResults by Sector:")
for sector in sorted(event_study["Sector"].unique()):
    sector_data = event_study[event_study["Sector"] == sector]
    mean_diff = sector_data["VolDiff"].mean()
    n = len(sector_data)
    t_stat, p_val = stats.ttest_1samp(sector_data["VolDiff"], 0)
    print(f"\n{sector}:")
    print(f"  n events: {n}")
    print(f"  Mean vol diff: {mean_diff:.4f}")
    print(f"  t-stat: {t_stat:.4f}, p-value: {p_val:.4f}")

print("\n\n=== STRATIFICATION BY MARKET CAP ===")
print("\nResults by Market Cap:")
for cap in ["Mega", "Large"]:
    cap_data = event_study[event_study["MarketCap"] == cap]
    mean_diff = cap_data["VolDiff"].mean()
    n = len(cap_data)
    t_stat, p_val = stats.ttest_1samp(cap_data["VolDiff"], 0)
    print(f"\n{cap}:")
    print(f"  n events: {n}")
    print(f"  Mean vol diff: {mean_diff:.4f}")
    print(f"  t-stat: {t_stat:.4f}, p-value: {p_val:.4f}")

stratified = event_study[["Ticker", "EarningsDate", "EventVol", "BaselineVol", "VolDiff", "Sector", "MarketCap"]]
stratified.to_csv("event_study_stratified.csv", index=False)
print("\n\nSaved event_study_stratified.csv")
