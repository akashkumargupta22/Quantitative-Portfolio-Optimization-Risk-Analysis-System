import numpy as np
import pandas as pd
from config import RISK_FREE_RATE, TRADING_DAYS

class QuantTrader:
    def __init__(self):
        self.data = {}
        self.returns = {}
    
    def calculate_capm(self, stock_returns, market_returns):
        """Calculate CAPM beta and expected return"""
        covariance = np.cov(stock_returns, market_returns)[0][1]
        market_variance = np.var(market_returns)
        beta = covariance / market_variance
        
        market_return = market_returns.mean() * TRADING_DAYS
        expected_return = RISK_FREE_RATE + beta * (market_return - RISK_FREE_RATE)
        
        return beta, expected_return
    
    def portfolio_stats(self, weights, returns):
        """Calculate portfolio statistics"""
        portfolio_return = np.sum(returns.mean() * weights) * TRADING_DAYS
        portfolio_std = np.sqrt(np.dot(weights.T, np.dot(returns.cov() * TRADING_DAYS, weights)))
        sharpe_ratio = (portfolio_return - RISK_FREE_RATE) / portfolio_std
        return portfolio_return, portfolio_std, sharpe_ratio
    
    def optimize_portfolio(self, returns, num_portfolios=10000):
        """Markowitz optimization with Monte Carlo simulation"""
        num_assets = len(returns.columns)
        results = np.zeros((3, num_portfolios))
        weights_array = np.zeros((num_portfolios, num_assets))
        
        np.random.seed(42)
        for i in range(num_portfolios):
            weights = np.random.random(num_assets)
            weights /= np.sum(weights)
            weights_array[i] = weights
            
            portfolio_return, portfolio_std, sharpe_ratio = self.portfolio_stats(weights, returns)
            results[0, i] = portfolio_return
            results[1, i] = portfolio_std
            results[2, i] = sharpe_ratio
        
        max_sharpe_idx = np.argmax(results[2])
        optimal_weights = weights_array[max_sharpe_idx]
        
        return results, optimal_weights, max_sharpe_idx
    
    def monte_carlo_simulation(self, current_price, returns, days=1000, simulations=100):
        """Monte Carlo simulation for stock price forecasting"""
        dt = 1/TRADING_DAYS
        mu = returns.mean() * TRADING_DAYS
        sigma = returns.std() * np.sqrt(TRADING_DAYS)
        
        np.random.seed(42)
        simulations_array = np.zeros((simulations, days))
        
        for i in range(simulations):
            prices = [current_price]
            for j in range(days - 1):
                drift = mu * dt
                shock = sigma * np.sqrt(dt) * np.random.normal()
                price = prices[-1] * np.exp(drift + shock)
                prices.append(price)
            simulations_array[i] = prices
        
        return simulations_array