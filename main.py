from src.downloader import DataDownloader
from src.factors import (
    calculate_momentum,
    calculate_mean_reversion,
    calculate_volatility,
)

tickers = ["RELIANCE.NS"]

downloader = DataDownloader()

data = downloader.download(
    tickers=tickers,
    start="2020-01-01",
    end="2025-01-01"
)

df = data["RELIANCE.NS"]

df = calculate_momentum(df)
df = calculate_mean_reversion(df)
df = calculate_volatility(df)

print(df[["Close", "Momentum", "SMA_20", "Mean_Reversion", "Volatility"]].tail())