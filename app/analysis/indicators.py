import numpy as np
import pandas as pd

def ema(s, period):
    return s.ewm(span=period, adjust=False, min_periods=period).mean()

def rsi(close, period=14):
    delta = close.diff()
    gain, loss = delta.clip(lower=0), -delta.clip(upper=0)
    ag = gain.ewm(alpha=1/period, adjust=False, min_periods=period).mean()
    al = loss.ewm(alpha=1/period, adjust=False, min_periods=period).mean()
    rs = ag / al.replace(0, np.nan)
    result = 100 - 100/(1+rs)
    result = result.where(al != 0, 100)
    return result.where(~((ag == 0) & (al == 0)), 50)

def atr(df, period=14):
    pc = df.close.shift()
    tr = pd.concat([df.high-df.low, (df.high-pc).abs(), (df.low-pc).abs()], axis=1).max(axis=1)
    return tr.ewm(alpha=1/period, adjust=False, min_periods=period).mean()

def macd(close, fast=12, slow=26, signal=9):
    line = ema(close, fast)-ema(close, slow)
    sig = line.ewm(span=signal, adjust=False, min_periods=signal).mean()
    return line, sig, line-sig

def adx(df, period=14):
    up, down = df.high.diff(), -df.low.diff()
    plus = up.where((up > down) & (up > 0), 0.0)
    minus = down.where((down > up) & (down > 0), 0.0)
    a = atr(df, period)
    pdi = 100*plus.ewm(alpha=1/period, adjust=False, min_periods=period).mean()/a
    mdi = 100*minus.ewm(alpha=1/period, adjust=False, min_periods=period).mean()/a
    dx = 100*(pdi-mdi).abs()/(pdi+mdi).replace(0, np.nan)
    return dx.ewm(alpha=1/period, adjust=False, min_periods=period).mean()

def add_indicators(df):
    x = df.copy()
    x["ema20"], x["ema50"], x["ema200"] = ema(x.close,20), ema(x.close,50), ema(x.close,200)
    x["rsi14"] = rsi(x.close)
    x["macd"], x["macd_signal"], x["macd_hist"] = macd(x.close)
    x["atr14"], x["adx14"] = atr(x), adx(x)
    mid, std = x.close.rolling(20).mean(), x.close.rolling(20).std()
    x["bb_mid"], x["bb_upper"], x["bb_lower"] = mid, mid+2*std, mid-2*std
    x["volume_sma20"] = x.volume.rolling(20).mean()
    x["obv"] = (np.sign(x.close.diff()).fillna(0)*x.volume).cumsum()
    typical = (x.high+x.low+x.close)/3
    day = x.index.floor("D")
    x["vwap"] = (typical*x.volume).groupby(day).cumsum()/x.volume.groupby(day).cumsum().replace(0,np.nan)
    return x

def classify_indicators(df):
    r, p = df.iloc[-1], df.iloc[-2]
    out = {}
    v = r.rsi14
    out["RSI"] = "BUY" if v < 30 else "SELL" if v > 70 else "NEUTRAL"
    if pd.isna(r.macd) or pd.isna(r.macd_signal):
        out["MACD"] = "NEUTRAL"
    else:
        out["MACD"] = "BUY" if r.macd > r.macd_signal else "SELL" if r.macd < r.macd_signal else "NEUTRAL"
    out["EMA"] = "BUY" if r.close > r.ema20 > r.ema50 else "SELL" if r.close < r.ema20 < r.ema50 else "NEUTRAL"
    out["BOLLINGER"] = "BUY" if r.close < r.bb_lower else "SELL" if r.close > r.bb_upper else "NEUTRAL"
    out["VWAP"] = "BUY" if r.close > r.vwap else "SELL" if r.close < r.vwap else "NEUTRAL"
    return out
