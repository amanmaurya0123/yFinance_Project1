import yfinance as yf
import pandas as pd
from datetime import datetime, timedelta

def fetch_intraday_data(symbols):
    end = datetime.now()
    start = end - timedelta(days=1)
    all_data = {}

    for sym in symbols:
        try:
            df = yf.download(sym, start=start, end=end, interval="1m", progress=False)
            df = df.between_time("09:30","10:30")
            all_data[sym]=df
        except:
            pass

    pd.to_pickle(all_data, "intraday_data.pkl")

if __name__ == "__main__":
    nifty50 = ["RELIANCE.NS","TCS.NS","INFY.NS","HDFCBANK.NS","ICICIBANK.NS","SBIN.NS","BHARTIARTL.NS"]
    fetch_intraday_data(nifty50)
