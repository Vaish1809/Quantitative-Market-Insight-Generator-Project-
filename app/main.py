import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from quant_engine import DataFetcher, FeatureEngineer, AlphaModel, Backtester

st.set_page_config(page_title="Quant Insight Generator", page_icon="📈", layout="wide")

st.title("📈 Quantitative Market Insight Generator")
st.markdown("### *Alpha Signal Discovery & Factor Analysis*")

# --- Sidebar Inputs ---
with st.sidebar:
    st.header("Strategy Parameters")
    ticker = st.text_input("Ticker Symbol", value="SPY")
    start_date = st.date_input("Start Date", pd.to_datetime("2020-01-01"))
    end_date = st.date_input("End Date", pd.to_datetime("today"))
    
    st.markdown("---")
    st.subheader("Model Settings")
    n_clusters = st.slider("KMeans Regimes", 2, 5, 3)
    prediction_horizon = st.selectbox("Prediction Horizon", [1, 5, 10]) # Days
    
    run_btn = st.button("Generate Alpha Signals")

if run_btn:
    with st.spinner(f"Fetching data for {ticker} and running models..."):
        try:
            # 1. Data Ingestion
            fetcher = DataFetcher(ticker, start_date, end_date)
            raw_df = fetcher.get_data()
            
            if raw_df.empty:
                st.error("No data found. Please check the ticker symbol.")
            else:
                # 2. Feature Engineering
                fe = FeatureEngineer(raw_df)
                feature_df = fe.generate_features()
                
                # 3. Modeling
                model = AlphaModel(feature_df, prediction_horizon)
                # Train ElasticNet
                predictions, coefs = model.train_elasticnet()
                feature_df['Predicted_Return'] = predictions
                # Train KMeans
                feature_df['Regime'] = model.train_kmeans_regimes(n_clusters)
                
                # 4. Backtesting
                backtester = Backtester(feature_df, prediction_horizon)
                results_df = backtester.run_backtest()
                
                # --- Visualizations ---
                
                # KPI Metrics
                total_return = results_df['Strategy_Cumulative'].iloc[-1] - 1
                buy_hold_return = results_df['Market_Cumulative'].iloc[-1] - 1
                
                col1, col2, col3 = st.columns(3)
                col1.metric("Strategy Return", f"{total_return:.2%}")
                col2.metric("Buy & Hold Return", f"{buy_hold_return:.2%}")
                col3.metric("Alpha (Excess)", f"{total_return - buy_hold_return:.2%}")

                # Tabs
                tab1, tab2, tab3, tab4 = st.tabs(["📈 Backtest Performance", "🤖 Model Insights", "📊 Market Regimes", "🔢 Data View"])
                
                with tab1:
                    st.subheader("Cumulative Returns: Strategy vs Market")
                    fig = px.line(results_df, x=results_df.index, y=['Market_Cumulative', 'Strategy_Cumulative'], 
                                  color_discrete_map={"Market_Cumulative": "gray", "Strategy_Cumulative": "green"})
                    st.plotly_chart(fig, use_container_width=True)
                
                with tab2:
                    st.subheader("ElasticNet Feature Importance")
                    st.markdown("Which factors are driving the alpha prediction?")
                    coef_df = pd.DataFrame(list(coefs.items()), columns=['Feature', 'Coefficient'])
                    fig_coef = px.bar(coef_df, x='Coefficient', y='Feature', orientation='h', color='Coefficient', color_continuous_scale='RdBu')
                    st.plotly_chart(fig_coef, use_container_width=True)

                with tab3:
                    st.subheader("Market Regimes (KMeans Clustering)")
                    st.markdown("Clustering periods based on **Volatility** and **Returns**.")
                    fig_cluster = px.scatter(feature_df, x='Volatility', y='Returns', color=feature_df['Regime'].astype(str),
                                             hover_data=['Close'], title="Market Regime Clusters")
                    st.plotly_chart(fig_cluster, use_container_width=True)

                with tab4:
                    st.subheader("Engineered Features Data")
                    st.dataframe(feature_df.tail(50))

        except Exception as e:
            st.error(f"An error occurred: {e}")
else:
    st.info("Enter parameters and click 'Generate Alpha Signals' to start.")