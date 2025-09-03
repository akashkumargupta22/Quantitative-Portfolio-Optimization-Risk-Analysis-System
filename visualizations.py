import plotly.graph_objects as go
import streamlit as st

def plot_efficient_frontier(results, max_sharpe_idx):
    """Create efficient frontier plot"""
    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=results[1], y=results[0],
        mode='markers',
        marker=dict(color=results[2], colorscale='Viridis', size=3),
        name='Portfolios'
    ))
    fig.add_trace(go.Scatter(
        x=[results[1, max_sharpe_idx]], y=[results[0, max_sharpe_idx]],
        mode='markers',
        marker=dict(color='red', size=15, symbol='star'),
        name='Optimal Portfolio'
    ))
    fig.update_layout(
        title="Efficient Frontier (10,000 Simulated Portfolios)",
        xaxis_title="Volatility",
        yaxis_title="Expected Return",
        height=500
    )
    return fig

def plot_monte_carlo(simulations, num_paths=20):
    """Create Monte Carlo simulation plot"""
    fig = go.Figure()
    
    for i in range(min(num_paths, len(simulations))):
        fig.add_trace(go.Scatter(
            y=simulations[i],
            mode='lines',
            line=dict(width=1, color='lightblue'),
            showlegend=False
        ))
    
    fig.update_layout(
        title="Monte Carlo Price Simulation",
        xaxis_title="Days",
        yaxis_title="Price",
        height=500
    )
    return fig