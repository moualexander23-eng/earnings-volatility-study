import pandas as pd
import numpy as np
from scipy import stats

print("Loading data...")
log_returns = pd.read_pickle("log_returns.pkl")
earnings = pd.read_pickle("earnings_raw.pkl")

EVENT_HALF_WINDOW = 5
BASELINE_LEN = 60
TRADING_DAYS_PER_YEAR = 252

print("Cleaning earnings data...")
earnings = earnings.dropna(subset=["Reported EPS"]).copy()

earnings["EarningsDateOnly"] = pd.to_datetime(earnings["EarningsDate"]).dt.tz_localize(None).dt.normalize()
earnings["Hour"] = pd.to_datetime(earnings["EarningsDate"]).dt.hour

earnings["AnchorDate"] = np.where(
    earnings["Hour"] >= 16,
    earnings["EarningsDateOnly"] + pd.Timedelta(days=1),
    earnings["EarningsDateOnly"],
)
earnings["AnchorDate"] = pd.to_datetime(earnings["AnchorDate"])

results = []

print("Building event windows...")
for ticker, group in earnings.groupby("Ticker"):
    if ticker not in log_returns.columns:
        continue
    ticker_returns = log_returns[ticker].dropna()
    trading_days = ticker_returns.index

    for _, row in group.iterrows():
        anchor = row["AnchorDate"]
        pos = trading_days.searchsorted(anchor)

        if pos >= len(trading_days):
            continue

        event_start = pos - EVENT_HALF_WINDOW
        event_end = pos + EVENT_HALF_WINDOW
        baseline_start = event_start - BASELINE_LEN
        baseline_end = event_start - 1

        if baseline_start < 0 or event_end >= len(trading_days):
            continue

        event_window_returns = ticker_returns.iloc[event_start:event_end + 1]
        baseline_window_returns = ticker_returns.iloc[baseline_start:baseline_end + 1]

        event_vol = event_window_returns.std() * np.sqrt(TRADING_DAYS_PER_YEAR)
        baseline_vol = baseline_window_returns.std() * np.sqrt(TRADING_DAYS_PER_YEAR)

        results.append({
            "Ticker": ticker,
            "EarningsDate": row["EarningsDateOnly"],
            "AnchorTradingDay": trading_days[pos],
            "EventVol": event_vol,
            "BaselineVol": baseline_vol,
            "VolDiff": event_vol - baseline_vol,
        })

event_study = pd.DataFrame(results)
print(f"Total usable events: {len(event_study)}")
print("\nSample of events:")
print(event_study.head(10))

print("\n--- Paired t-test: Event Vol vs Baseline Vol ---")
t_stat, p_value = stats.ttest_rel(event_study["EventVol"], event_study["BaselineVol"], alternative="greater")
print(f"n = {len(event_study)} events")
print(f"Mean EventVol:    {event_study['EventVol'].mean():.4f}")
print(f"Mean BaselineVol: {event_study['BaselineVol'].mean():.4f}")
print(f"Mean difference:  {event_study['VolDiff'].mean():.4f}")
print(f"t-statistic: {t_stat:.4f}")
print(f"p-value (one-sided, H1: event > baseline): {p_value:.6f}")

event_study.to_pickle("event_study.pkl")
print("\nSaved event_study.pkl")