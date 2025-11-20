# Quantitative Market Insight Generator

**QuantInsight** is an end-to-end quantitative research platform. It automates the pipeline of downloading market data, engineering alpha factors, training predictive models, and backtesting strategies.

Features

1.  **Feature Engineering**: Automatically calculates **RSI**, **Volatility**, **Momentum**, and **Returns**.
2.  **Predictive Modeling**:
    * **ElasticNet Regression**: Predicts future returns based on technical factors.
    * **KMeans Clustering**: Segments the market into regimes (e.g., "High Volatility/Bearish" vs "Low Volatility/Bullish").
3.  **Backtesting Engine**: Simulates a trading strategy based on the ElasticNet alpha signals.
4.  **Interactive Dashboard**: Visualizes factor performance and cumulative returns using **Streamlit**.

