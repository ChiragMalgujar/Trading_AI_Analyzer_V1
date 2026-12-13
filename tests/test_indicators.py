import pandas as pd
from app.analysis.indicators import ema,rsi,add_indicators
def test_ema_rising():
    s=pd.Series(range(1,100),dtype=float)
    assert ema(s,10).iloc[-1]>ema(s,10).iloc[-10]
def test_rsi_bounds():
    x=rsi(pd.Series(range(1,80),dtype=float)).dropna()
    assert x.between(0,100).all()
def test_indicator_columns():
    idx=pd.date_range("2024-01-01",periods=250,freq="h",tz="UTC")
    c=pd.Series(range(100,350),index=idx,dtype=float)
    d=pd.DataFrame({"open":c-.5,"high":c+1,"low":c-1,"close":c,"volume":100.},index=idx)
    out=add_indicators(d)
    assert {"rsi14","atr14","macd","ema200"}.issubset(out.columns)
