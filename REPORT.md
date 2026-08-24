

EARNINGS VOLATILITY EVENT STUDY: FINAL REPORT

July 24, 2026

EXECUTIVE SUMMARY

This study investigates how corporate earnings announcements impact
realized volatility across 14 major publicly traded companies over a
4-year period (2022-2026). Using an event study methodology with 209
earnings events, we find that earnings announcements cause a
statistically significant increase in realized volatility, with effects
concentrated in technology and consumer sectors.

Key Finding: Realized volatility spikes by 7.12 percentage points
(from 30.18% to 37.31% annualized) during the ±5-day earnings window
compared to a 60-day pre-earnings baseline period. This effect is highly
significant (p \< 0.000001, t = 6.00).

------------------------------------------------------------------------

METHODOLOGY

Data Collection

-   **Price Data:** 4 years of daily stock prices (2022-2026) for 14
    tickers via yfinance
-   **Earnings Data:** Historical earnings announcement dates and
    surprise magnitudes (Reported EPS vs. Consensus estimates)
-   **Sample:** 209 earnings events across AAPL, MSFT, GOOGL, AMZN,
    META, NVDA, TSLA, JPM, GS, XOM, CVX, PFE, WMT, DIS

Event Study Design

-   **Event Window:** ±5 trading days around earnings announcement (11
    trading days total)
-   **Baseline Period:** 60 trading days immediately before the event
    window
-   **Metric:** Realized volatility = annualized standard deviation of
    daily log returns

Definition: Log returns are used because they are additive over
time, making rolling window calculations more statistically sound than
simple percentage returns.

Statistical Tests

1.  **Paired t-test:** Compares event window vol vs. baseline vol for
    each event (n=209)
    -   Tests whether mean(EventVol - BaselineVol) ≠ 0
2.  **Wilcoxon Signed-Rank Test:** Non-parametric alternative to paired
    t-test
    -   Does not assume normal distribution of differences
    -   Useful for volatility data which is right-skewed
3.  **Linear Regression:** Tests whether earnings surprise magnitude
    predicts vol spike
    -   Regresses VolDiff on Surprise(%)
4.  **Stratified Analysis:** Breaks results by sector and market cap

------------------------------------------------------------------------

RESULTS

Overall Finding

-   **n = 209 events**
-   **Mean Event Vol:** 37.31% (annualized)
-   **Mean Baseline Vol:** 30.18% (annualized)
-   **Mean Difference:** +7.12 percentage points
-   **t-statistic:** 6.0042
-   **p-value (one-sided):** \< 0.000001
-   **Cohen's d:** 0.415 (medium effect size)
-   **Wilcoxon p-value:** 9.34e-09 (confirms result with non-parametric
    test)

Regression Analysis: Does Earnings Surprise Predict Vol Spike?

-   **Regression Equation:** VolDiff = 0.0832 - 0.001118 × Surprise(%)
-   **R-squared:** 0.0215 (explains 2.15% of variance)
-   **Slope:** -0.001118 (p = 0.0341, statistically significant but
    weak)
-   **Interpretation:** Earnings surprise magnitude does NOT
    meaningfully predict volatility spikes. The announcement event
    itself drives vol, not the surprise magnitude.

Stratification by Sector

| Sector     | n   | Mean VolDiff | t-stat | p-value  | Significant? |
|------------|-----|--------------|--------|----------|--------------|
| Technology | 104 | 0.0980       | 4.84   | \<0.0001 | ✅ Yes       |
| Consumer   | 30  | 0.1174       | 4.45   | 0.0001   | ✅ Yes       |
| Financials | 30  | 0.0321       | 1.49   | 0.1476   | ❌ No        |
| Healthcare | 15  | 0.0064       | 0.28   | 0.7853   | ❌ No        |
| Energy     | 30  | 0.0038       | 0.23   | 0.8168   | ❌ No        |

Finding: Earnings effects are concentrated in Technology (AAPL,
MSFT, GOOGL, AMZN, META, NVDA, TSLA) and Consumer (WMT, DIS) sectors.
Defensive sectors (Healthcare, Energy) and Financials show no
significant earnings-related volatility spikes.

Stratification by Market Cap

| Market Cap | n   | Mean VolDiff | t-stat | p-value  | Significant? |
|------------|-----|--------------|--------|----------|--------------|
| Mega-cap   | 75  | 0.1089       | 4.92   | \<0.0001 | ✅ Yes       |
| Large-cap  | 134 | 0.0502       | 3.73   | 0.0003   | ✅ Yes       |

Finding: Mega-cap stocks (AAPL, MSFT, GOOGL, AMZN, META) show
stronger earnings-driven volatility effects (+10.89pp) than large-cap
stocks (+5.02pp), despite being more liquid. This suggests market
participants reprice megacap earnings more aggressively.

------------------------------------------------------------------------

INTERPRETATION & INSIGHTS

1.  **Earnings announcements cause realized volatility to spike
    significantly.** The effect is robust, statistically significant,
    and economically meaningful (7pp increase).

2.  **The effect is NOT driven by surprise magnitude.** Whether earnings
    beat expectations by 1% or 10%, the vol spike is similar. This
    suggests the market reprices fundamentals broadly around earnings,
    not just on surprise magnitudes.

3.  **Effect is concentrated in growth/cyclical sectors.** Technology
    and Consumer stocks show strong effects; defensive sectors
    (Healthcare, Energy) do not. This makes intuitive sense: earnings
    matter more for growth stocks than stable defensive names.

4.  **Larger companies show larger effects.** Mega-cap stocks have
    larger earnings-driven vol spikes than large-cap stocks, possibly
    because they attract more analyst attention and trading volume
    around earnings dates.

------------------------------------------------------------------------

IMPLICATIONS FOR OPTIONS TRADING

1.  **Implied Vol Pricing:** Options traders should expect implied vol
    to spike before earnings. Our finding quantifies the realized vol
    effect (7pp), which helps traders assess whether implied vol pricing
    is reasonable.

2.  **Volatility Arbitrage:** The weak relationship between surprise
    magnitude and vol spike suggests opportunities for strategies that
    exploit differences between implied and realized vol around
    earnings.

3.  **Sector Dynamics:** Hedging strategies should account for sector
    differences. Tech/Consumer vol spikes are predictable and large;
    Energy/Healthcare vol spikes are negligible.

4.  **Mega-cap Premium:** Larger positions in mega-cap names may require
    larger vol hedges around earnings due to the larger realized vol
    effect.

------------------------------------------------------------------------

LIMITATIONS

1.  **Realized vs. Implied Vol:** This study measures realized
    volatility from stock prices. Options traders care primarily about
    implied volatility from options prices. A full analysis would
    incorporate options data.

2.  **Limited Historical Horizon:** 4 years of data during a period of
    generally low volatility (2022-2026 did not include major market
    crises). Results may not hold in extremely volatile regimes.

3.  **JNJ Data Missing:** One ticker (Johnson & Johnson) had data
    unavailable from yfinance, reducing the Healthcare sample size and
    possibly underestimating effects in that sector.

4.  **Earnings Timing Assumption:** We assume earnings reported after
    4pm impact the market the next trading day. Some intraday
    announcements may be incorporated before close.

------------------------------------------------------------------------

CONCLUSION

This earnings volatility event study provides quantitative evidence that
corporate earnings announcements significantly increase realized
volatility, with effects concentrated in technology and consumer
sectors. The finding is robust to alternative statistical tests and
holds across both mega-cap and large-cap companies.

For quantitative finance professionals, this work demonstrates the
importance of understanding how corporate events drive volatility
dynamics — a critical input for options pricing, risk management, and
trading strategy design.

------------------------------------------------------------------------

APPENDICES

**Data Sources:** - Stock prices: yfinance (Yahoo Finance) - Earnings
dates & surprises: yfinance

**Sample Composition:** - Technology: AAPL, MSFT, GOOGL, AMZN, META,
NVDA, TSLA (7 tickers, 104 events) - Consumer: WMT, DIS (2 tickers, 30
events) - Financials: JPM, GS (2 tickers, 30 events) - Healthcare: PFE
(1 ticker, 15 events) [JNJ unavailable] - Energy: XOM, CVX (2 tickers,
30 events)

**Output Files Generated:** - event_vs_baseline_vol.png — Bar chart
comparing event vs. baseline vol by ticker -
regression_surprise_vs_voldiff.png — Scatter plot with regression line -
per_ticker_summary.csv — Per-ticker summary statistics -
event_study_stratified.csv — Full event-level data with sector/market
cap labels - event_study_full.csv — Complete event study dataset

