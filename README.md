# Quantitative Market Insight Generator

**QuantInsight** is an end-to-end quantitative research platform. It automates the pipeline of downloading market data, engineering alpha factors, training predictive models, and backtesting strategies.

## 🧠 Core Features

1.  **Feature Engineering**: Automatically calculates **RSI**, **Volatility**, **Momentum**, and **Returns**.
2.  **Predictive Modeling**:
    * **ElasticNet Regression**: Predicts future returns based on technical factors.
    * **KMeans Clustering**: Segments the market into regimes (e.g., "High Volatility/Bearish" vs "Low Volatility/Bullish").
3.  **Backtesting Engine**: Simulates a trading strategy based on the ElasticNet alpha signals.
4.  **Interactive Dashboard**: Visualizes factor performance and cumulative returns using **Streamlit**.

## 🚀 Tech Stack

* **Python 3.10**
* **Pandas & NumPy** (Vectorized calculations)
* **Scikit-Learn** (Machine Learning)
* **YFinance** (Market Data API)
* **Streamlit** (Visualization)
* **Plotly** (Interactive Charts)
* **Docker**

## 🛠 How to Run

1.  **Prerequisites**: Docker Desktop installed.
2.  **Build and Run**:
    ```bash
    docker-compose up --build
    ```
3.  **Access the Dashboard**:
    Open http://localhost:8501 in your browser.

4.  **Usage**:
    * Enter a ticker symbol (e.g., `SPY`, `AAPL`, `NVDA`).
    * Select a date range.
    * Click **"Generate Alpha Signals"**.