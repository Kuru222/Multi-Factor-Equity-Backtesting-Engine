import pandas as pd

def calculate_momentum(df):
    df["Momentum"] = df["Close"].pct_change(20)
    return df

def calculate_mean_reversion(df):
    df["SMA_20"] = df["Close"].rolling(window=20).mean()
    df["Mean_Reversion"] = (df["Close"] - df["SMA_20"])/ df["SMA_20"]
    return df


def calculate_volatility(df):
    df["Daily_Return"] = df["Close"].pct_change()
    df["Volatility"] = df["Daily_Return"].rolling(window=20).std()
    return df