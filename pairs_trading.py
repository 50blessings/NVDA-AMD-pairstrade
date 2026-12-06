import os
from dotenv import load_dotenv
import requests, numpy as np, pandas as pd
import matplotlib.pyplot as plt

load_dotenv()
API_KEY = os.environ["FMP_API_KEY"]  # free key from financialmodelingprep.com


def closes(sym):
    url = ("https://financialmodelingprep.com/stable/historical-price-eod/"
           f"full?symbol={sym}&apikey={API_KEY}")
    r = requests.get(url, timeout=10)
    r.raise_for_status()
    df = pd.DataFrame(r.json())
    return df.set_index(pd.to_datetime(df["date"]))["close"]


px = pd.concat({"AMD": closes("AMD"), "NVDA": closes("NVDA")}, axis=1)
px = px.dropna().sort_index()  # align by date

y, x = np.log(px["NVDA"]), np.log(px["AMD"])  # log prices
beta, alpha = np.polyfit(x, y, 1)  # hedge ratio
spread = y - (alpha + beta * x)  # regression residual

z = (spread - spread.rolling(60).mean()) / spread.rolling(60).std()

pos = pd.Series(np.nan, index=z.index)
pos[z > 2] = -1  # short the spread
pos[z < -2] = 1  # long the spread
pos[np.sign(z).diff().abs() == 2] = 0  # exit when z crosses 0
pos = pos.ffill().fillna(0)

trades = pos.diff().fillna(0) != 0
plt.plot(z)
plt.scatter(z.index[trades], z[trades], c=pos[trades])
plt.axhline(2)
plt.axhline(-2)
plt.show()
print(f"hedge ratio = {beta:.2f}   trades = {trades.sum()}")
