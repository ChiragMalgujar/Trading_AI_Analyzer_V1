import requests
import pandas as pd
from app.config import BINANCE_BASE_URL, TIMEFRAMES

COLS = ["open_time","open","high","low","close","volume","close_time","quote_volume","trades","taker_buy_base","taker_buy_quote","ignore"]

def fetch_klines(symbol="BTCUSDT", interval="15m", limit=500, drop_open_candle=True):
    symbol = symbol.upper().strip()
    if interval not in TIMEFRAMES:
        raise ValueError(f"Unsupported timeframe: {interval}")
    if not symbol.isalnum():
        raise ValueError("Symbol must contain only letters and numbers")
    if not 50 <= limit <= 1000:
        raise ValueError("limit must be between 50 and 1000")
    response = requests.get(f"{BINANCE_BASE_URL}/api/v3/klines",
        params={"symbol":symbol,"interval":interval,"limit":limit}, timeout=20)
    if response.status_code != 200:
        raise RuntimeError(f"Binance API error {response.status_code}: {response.text[:250]}")
    raw = response.json()
    if not raw:
        raise RuntimeError("No data returned. Check symbol and market availability.")
    df = pd.DataFrame(raw, columns=COLS)
    for c in ["open","high","low","close","volume","quote_volume","taker_buy_base","taker_buy_quote"]:
        df[c] = pd.to_numeric(df[c], errors="coerce")
    df["open_time"] = pd.to_datetime(df["open_time"], unit="ms", utc=True)
    df["close_time"] = pd.to_datetime(df["close_time"], unit="ms", utc=True)
    df = df.set_index("open_time").sort_index()
    df = df[["open","high","low","close","volume","close_time","quote_volume","trades"]].dropna()
    if drop_open_candle and len(df) > 1:
        df = df[df.close_time < pd.Timestamp.now(tz="UTC")]
    if len(df) < 50:
        raise RuntimeError("Not enough completed candles.")
    return df
