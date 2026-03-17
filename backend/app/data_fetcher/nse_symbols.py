import requests
import pandas as pd

def get_nifty50_symbols():

    url = "https://archives.nseindia.com/content/indices/ind_nifty50list.csv"

    df = pd.read_csv(url)

    symbols = df["Symbol"].tolist()

    return symbols


if __name__ == "__main__":
    symbols = get_nifty50_symbols()
    print(symbols)