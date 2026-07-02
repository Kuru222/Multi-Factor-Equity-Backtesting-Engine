import os
import pandas as pd
import yfinance as yf


class DataDownloader:
    def __init__(self, data_dir="data"):
        """
        Initialize the downloader.

        Parameters:
        data_dir (str): Folder where downloaded CSV files will be stored.
        """
        self.data_dir = data_dir

        # Create the data folder if it doesn't exist
        os.makedirs(self.data_dir, exist_ok=True)

    def download(self, tickers, start, end):
        """
        Download historical stock data.

        Parameters:
        tickers (list): List of stock ticker symbols.
        start (str): Start date (YYYY-MM-DD).
        end (str): End date (YYYY-MM-DD).

        Returns:
        dict: Dictionary of DataFrames.
        """

        stock_data = {}

        for ticker in tickers:
            print(f"Downloading {ticker}...")

            df = yf.download(
                ticker,
                start=start,
                end=end,
                progress=False,
                auto_adjust=False
            )

            df.columns = df.columns.get_level_values(0)

            if df.empty:
                print(f"No data found for {ticker}")
                continue

            # Keep only required columns
            df = df[["Open", "Close", "Volume" , "High" , "Low"]]

            # Save CSV
            filename = os.path.join(self.data_dir, f"{ticker}.csv")
            df.to_csv(filename)

            stock_data[ticker] = df

            print(f"Saved {ticker}.csv")

        return stock_data