import pandas as pd
import numpy as np
from scipy import stats
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

print("Loading event study...")
event_study = pd.read_pickle("event_study.pkl")
earnings = pd.read_pickle("earnings_raw.pkl")

print("Merging earnings data with event study...")
earnings_clean = earnings.dropna(subset=["Reported EPS", "Surprise(%)"])
earnings_clean = earnings_clean[["Ticker", "Surprise(%)", "EarningsDate"]].copy()
earnings_clean["EarningsDate"] = pd.to_datetime(earnings_clean["EarningsDate"]).dt.tz_localize(None).dt.normalize()

merged = event_study.merge(earnings_clean, on=["Ticker", "EarningsDate"], how="left")
merged = merged.dropna(subset=["Surprise(%)"])

print(f"Events with surprise data: {len(merged)}")
print("\nSample:")
print(merged[["Ticker", "EarningsDate", "Surprise(%)", "VolDiff"]].head(10))

print("\n--- Regression: Does Earnings Surprise Predict Vol Spike? ---")
X = merged["Surprise(%)"].values
y = merged["VolDiff"].values

slope, intercept, r_value, p_value, std_err = stats.linregress(X, y)

print(f"Regression equation: VolDiff = {intercept:.4f} + {slope:.6f} * Surprise(%)")
print(f"R-squared: {r_value**2:.4f}")
print(f"Slope: {slope:.6f} (p-value: {p_value:.4f})")
print(f"Interpretation: A 1% earnings surprise is associated with a {slope:.6f} change in vol difference")

print("\nCreating regression plot...")
fig, ax = plt.subplots(figsize=(10, 6))
ax.scatter(X, y, alpha=0.5, s=30)
x_line = np.array([X.min(), X.max()])
y_line = intercept + slope * x_line
ax.plot(x_line, y_line, 'r-', linewidth=2, label=f'y = {intercept:.4f} + {slope:.6f}x (R² = {r_value**2:.3f})')
ax.set_xlabel("Earnings Surprise (%)")
ax.set_ylabel("Volume Difference (Event Vol - Baseline Vol)")
ax.set_title("Does Earnings Surprise Predict Volatility Spike?")
ax.legend()
ax.grid(True, alpha=0.3)
fig.tight_layout()
fig.savefig("regression_surprise_vs_voldiff.png", dpi=150)
print("Saved regression plot")

merged.to_pickle("merged_with_surprise.pkl")
print("\nSaved merged_with_surprise.pkl")