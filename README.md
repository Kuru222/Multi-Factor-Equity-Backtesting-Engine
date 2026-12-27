# Multi-Factor Equity Backtesting Engine

**Work in progress.** An engine for testing stock-picking rules on past prices. The data and factor steps work. The portfolio, backtest and performance steps aren't in this repository yet, so there are no results to report.

| Step | File | Status |
|---|---|---|
| Download daily prices from Yahoo Finance | `src/downloader.py` | Done |
| Calculate factors | `src/factors.py` | Done |
| Build a portfolio from the factors | `src/portfolio.py` | Not started |
| Simulate trades and costs | `src/backtester.py` | Not started |
| Return, Sharpe ratio and drawdown | `src/metrics.py` | Not started |

## Factors

- **Momentum:** price change over 20 trading days.
- **Mean reversion:** distance from the 20-day average price.
- **Volatility:** standard deviation of daily returns over 20 days.

## Run it

```bash
pip install -r requirements.txt
python main.py
```

This downloads Reliance Industries prices for 2020 to 2024 and prints the latest factor values.
