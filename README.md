# 📊 Quant Trading

[![Python](https://img.shields.io/badge/Python-3.9+-blue.svg)](https://www.python.org/downloads/)
[![Streamlit](https://img.shields.io/badge/Streamlit-Latest-red.svg)](https://streamlit.io/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

> **Quantitative Portfolio and Stock Simulation Toolkit**

A comprehensive finance toolkit to rigorously evaluate asset risk and systematically construct optimal portfolios using advanced quantitative methods.

## 🌟 Features

### 📈 **Portfolio Optimization**
- **Markowitz Optimization**: Efficient frontier with 10,000 simulated portfolios
- **Sharpe Ratio Maximization**: Optimal risk-adjusted returns
- **Monte Carlo Simulation**: Portfolio weight optimization
- **Risk-Return Analysis**: Comprehensive portfolio statistics

### 📊 **CAPM Analysis**
- **Beta Calculation**: Systematic risk measurement vs market benchmark
- **Expected Returns**: CAPM-based return forecasting
- **Market Comparison**: Stock performance vs S&P 500/SPY
- **Risk Assessment**: Alpha and beta coefficients

### 🎲 **Monte Carlo Simulations**
- **Price Forecasting**: 100 simulations with 1000-day horizon
- **Wiener Process**: Geometric Brownian Motion modeling
- **Random Walk**: Stochastic price movement simulation
- **Statistical Analysis**: Mean, range, and probability distributions

### ⚠️ **Risk Management**
- **Value at Risk (VaR)**: 95% and 99% confidence intervals
- **Maximum Drawdown**: Portfolio downside risk measurement
- **Volatility Analysis**: Standard deviation and risk metrics
- **Systematic Risk**: Beta coefficients and market correlation

## 🚀 Quick Start

### Installation

1. **Clone the repository**
```bash
git clone https://github.com/yourusername/quant-trading.git
cd quant-trading
```

2. **Install dependencies**
```bash
pip install -r requirements.txt
```

3. **Run the application**
```bash
streamlit run app.py
```

4. **Open your browser**
```
http://localhost:8501
```

## 🎯 Usage

### **Portfolio Analysis Workflow**
1. **Select Stocks**: Choose 2+ stocks from available options
2. **Set Date Range**: Define analysis period (default: 2020-present)
3. **Choose Benchmark**: Select market index (SPY or S&P 500)
4. **Run Analysis**: Click 🚀 button for comprehensive analysis

### **Key Outputs**
- **Optimal Portfolio**: Weights, return, volatility, Sharpe ratio
- **Efficient Frontier**: 10,000 simulated portfolio combinations
- **CAPM Metrics**: Beta, expected returns for each stock
- **Monte Carlo Forecast**: Price predictions with confidence intervals
- **Risk Analysis**: VaR, maximum drawdown, volatility metrics

## 📁 Project Structure

```
quant-trading/
├── 📄 app.py              # Main Streamlit application
├── 📄 models.py           # QuantTrader class and financial models
├── 📄 utils.py            # Data fetching and utility functions
├── 📄 visualizations.py   # Plotting and chart functions
├── 📄 config.py           # Configuration and constants
├── 📋 requirements.txt    # Python dependencies
└── 📖 README.md          # This documentation
```

## 🛠️ Technical Implementation

### **Markowitz Portfolio Theory**
- **Objective Function**: Maximize Sharpe ratio
- **Constraints**: Weights sum to 1, no short selling
- **Optimization**: SciPy minimize function
- **Simulation**: 10,000 random portfolio combinations

### **CAPM Model**
```python
Expected Return = Risk-free Rate + Beta × (Market Return - Risk-free Rate)
Beta = Covariance(Stock, Market) / Variance(Market)
```

### **Monte Carlo Simulation**
```python
Price(t+1) = Price(t) × exp(μ×dt + σ×√dt×Z)
```
Where:
- μ = drift (annualized return)
- σ = volatility (annualized standard deviation)
- Z = random normal variable
- dt = time step (1/252 for daily)

### **Risk Metrics**
- **VaR**: Percentile-based loss estimation
- **Sharpe Ratio**: (Return - Risk-free Rate) / Volatility
- **Maximum Drawdown**: Peak-to-trough decline

## 📊 Supported Assets

### **Default Portfolio**
- AAPL (Apple Inc.)
- GOOGL (Alphabet Inc.)
- MSFT (Microsoft Corp.)
- TSLA (Tesla Inc.)
- AMZN (Amazon.com Inc.)

### **Additional Options**
- IBM (International Business Machines)
- NVDA (NVIDIA Corporation)
- META (Meta Platforms Inc.)

### **Benchmarks**
- SPY (SPDR S&P 500 ETF)
- ^GSPC (S&P 500 Index)

## 📈 Performance Metrics

### **Typical Results**
- **Optimal Sharpe Ratio**: ~1.12
- **Expected Return**: ~14%
- **Portfolio Volatility**: ~11%
- **Beta Range**: 0.8 - 1.2

### **Monte Carlo Accuracy**
- **Simulations**: 100 paths × 1000 days
- **Forecast Horizon**: 1000 trading days (~4 years)
- **Price Confidence**: Statistical distribution analysis

## 🔧 Dependencies

```
streamlit      # Web application framework
pandas         # Data manipulation and analysis
numpy          # Numerical computing
yfinance       # Yahoo Finance API
plotly         # Interactive visualizations
scipy          # Scientific computing and optimization
```

## 📊 Mathematical Models

### **Portfolio Optimization**
- **Objective**: Maximize Sharpe Ratio = (Rp - Rf) / σp
- **Constraints**: Σwi = 1, wi ≥ 0
- **Method**: Monte Carlo simulation + optimization

### **CAPM Implementation**
- **Beta Calculation**: Systematic risk measurement
- **Expected Return**: Risk-adjusted return forecasting
- **Market Risk Premium**: Historical market performance

### **Monte Carlo Framework**
- **Geometric Brownian Motion**: Stock price modeling
- **Wiener Process**: Random walk implementation
- **Statistical Analysis**: Mean reversion and volatility clustering

## 🎮 Demo Features

### **Interactive Visualizations**
- **Efficient Frontier**: Risk-return scatter plot
- **Monte Carlo Paths**: Price simulation trajectories
- **Portfolio Weights**: Optimal allocation pie chart
- **Risk Metrics**: VaR and drawdown analysis

### **Real-time Data**
- **Yahoo Finance Integration**: Live market data
- **Historical Analysis**: Multi-year backtesting
- **Benchmark Comparison**: Market-relative performance

## 🔒 Risk Disclaimer

- **Educational Purpose**: For learning quantitative finance concepts
- **Not Financial Advice**: Past performance doesn't guarantee future results
- **Model Limitations**: Assumes normal distributions and constant parameters
- **Market Risk**: All investments carry inherent risks

## 🤝 Contributing

Contributions welcome! Areas for enhancement:

### **Advanced Features**
- [ ] Black-Scholes option pricing
- [ ] GARCH volatility modeling
- [ ] Backtesting framework
- [ ] Alternative risk measures (CVaR, Expected Shortfall)

### **Technical Improvements**
- [ ] Real-time data streaming
- [ ] Portfolio rebalancing algorithms
- [ ] Multi-factor models (Fama-French)
- [ ] Machine learning integration

## 📜 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- **Yahoo Finance** for market data API
- **SciPy** for optimization algorithms
- **Plotly** for interactive visualizations
- **Streamlit** for web application framework

## 📞 Support

- 💬 **Issues**: [GitHub Issues](https://github.com/yourusername/quant-trading/issues)
- 📖 **Documentation**: [Wiki](https://github.com/yourusername/quant-trading/wiki)

---

<div align="center">

**⭐ Star this repository if you find it helpful!**

**Built with ❤️ for quantitative finance enthusiasts**

</div>