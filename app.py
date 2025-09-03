import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go
from datetime import datetime
import warnings
warnings.filterwarnings('ignore')

from models import QuantTrader
from utils import get_stock_data, calculate_returns
from visualizations import plot_efficient_frontier, plot_monte_carlo
from config import DEFAULT_STOCKS, AVAILABLE_STOCKS, BENCHMARKS

st.set_page_config(page_title="Quant Trading", page_icon="📊", layout="wide")

def main():
    st.title("📊 Quant Trading")
    st.markdown("**Quantitative Portfolio and Stock Simulation**")
    
    trader = QuantTrader()
    
    # Sidebar
    st.sidebar.header("Portfolio Configuration")
    
    # Stock selection
    selected_stocks = st.sidebar.multiselect(
        "Select Stocks", 
        AVAILABLE_STOCKS,
        default=DEFAULT_STOCKS
    )
    
    # Date range
    start_date = st.sidebar.date_input("Start Date", datetime(2020, 1, 1))
    end_date = st.sidebar.date_input("End Date", datetime.now())
    
    # Market benchmark
    benchmark = st.sidebar.selectbox("Market Benchmark", BENCHMARKS, index=0)
    
    if st.sidebar.button("🚀 Analyze Portfolio", type="primary"):
        if len(selected_stocks) < 2:
            st.error("Please select at least 2 stocks for portfolio analysis")
            return
            
        with st.spinner("Fetching data and running analysis..."):
            # Get stock data
            stock_data = get_stock_data(selected_stocks, start_date, end_date)
            benchmark_data = get_stock_data([benchmark], start_date, end_date)
            
            if stock_data.empty:
                st.error("Failed to fetch stock data")
                return
            
            # Calculate returns
            stock_returns = calculate_returns(stock_data)
            benchmark_returns = calculate_returns(benchmark_data).iloc[:, 0]
            
            # Portfolio Optimization
            st.header("📈 Portfolio Optimization")
            
            results, optimal_weights, max_sharpe_idx = trader.optimize_portfolio(stock_returns)
            
            col1, col2, col3 = st.columns(3)
            
            with col1:
                optimal_return = results[0, max_sharpe_idx]
                st.metric("Optimal Return", f"{optimal_return:.1%}")
            
            with col2:
                optimal_volatility = results[1, max_sharpe_idx]
                st.metric("Optimal Volatility", f"{optimal_volatility:.1%}")
            
            with col3:
                optimal_sharpe = results[2, max_sharpe_idx]
                st.metric("Sharpe Ratio", f"{optimal_sharpe:.2f}")
            
            # Optimal weights
            st.subheader("🎯 Optimal Portfolio Weights")
            weights_df = pd.DataFrame({
                'Stock': selected_stocks,
                'Weight': optimal_weights,
                'Weight %': optimal_weights * 100
            })
            st.dataframe(weights_df, width='stretch')
            
            # Efficient Frontier
            fig_frontier = plot_efficient_frontier(results, max_sharpe_idx)
            st.plotly_chart(fig_frontier, width='stretch')
            
            # CAPM Analysis
            st.header("📊 CAPM Analysis")
            
            capm_results = []
            for stock in selected_stocks:
                if stock in stock_returns.columns:
                    beta, expected_return = trader.calculate_capm(
                        stock_returns[stock], benchmark_returns
                    )
                    capm_results.append({
                        'Stock': stock,
                        'Beta': beta,
                        'Expected Return': expected_return
                    })
            
            capm_df = pd.DataFrame(capm_results)
            st.dataframe(capm_df, width='stretch')
            
            # Monte Carlo Simulation
            st.header("🎲 Monte Carlo Price Simulation")
            
            selected_stock_mc = st.selectbox("Select Stock for Monte Carlo", selected_stocks)
            
            if selected_stock_mc in stock_data.columns:
                current_price = stock_data[selected_stock_mc].iloc[-1]
                stock_returns_mc = stock_returns[selected_stock_mc]
                
                simulations = trader.monte_carlo_simulation(
                    current_price, stock_returns_mc, days=1000, simulations=100
                )
                
                # Plot simulations with mean forecast
                fig_mc = plot_monte_carlo(simulations)
                
                # Add mean simulation
                mean_simulation = np.mean(simulations, axis=0)
                fig_mc.add_trace(go.Scatter(
                    y=mean_simulation,
                    mode='lines',
                    line=dict(width=3, color='red'),
                    name='Mean Forecast'
                ))
                
                fig_mc.update_layout(
                    title=f"{selected_stock_mc} Monte Carlo Price Simulation (100 simulations)",
                    xaxis_title="Days",
                    yaxis_title="Price ($)",
                    height=500
                )
                st.plotly_chart(fig_mc, width='stretch')
                
                # Simulation statistics
                final_prices = simulations[:, -1]
                col1, col2, col3, col4 = st.columns(4)
                
                with col1:
                    st.metric("Current Price", f"${current_price:.2f}")
                
                with col2:
                    st.metric("Mean Final Price", f"${np.mean(final_prices):.2f}")
                
                with col3:
                    st.metric("Price Range", f"${np.min(final_prices):.2f} - ${np.max(final_prices):.2f}")
                
                with col4:
                    expected_return_mc = (np.mean(final_prices) - current_price) / current_price
                    st.metric("Expected Return", f"{expected_return_mc:.1%}")
            
            # Risk Metrics
            st.header("⚠️ Risk Analysis")
            
            # Calculate VaR and other risk metrics
            portfolio_returns = (stock_returns * optimal_weights).sum(axis=1)
            var_95 = np.percentile(portfolio_returns, 5)
            var_99 = np.percentile(portfolio_returns, 1)
            
            col1, col2, col3 = st.columns(3)
            
            with col1:
                st.metric("VaR (95%)", f"{var_95:.2%}")
            
            with col2:
                st.metric("VaR (99%)", f"{var_99:.2%}")
            
            with col3:
                max_drawdown = (portfolio_returns.cumsum().expanding().max() - portfolio_returns.cumsum()).max()
                st.metric("Max Drawdown", f"{max_drawdown:.2%}")

if __name__ == "__main__":
    main()