import pandas as pd
from app.analysis.candles import detect_candle_patterns
def test_bullish_engulfing():
    idx=pd.date_range("2024-01-01",periods=3,freq="h")
    d=pd.DataFrame({"open":[10,10,8.5],"high":[10.5,10.2,11],"low":[9,8.8,8],
      "close":[9.5,9,10.8],"volume":[100,100,120]},index=idx)
    assert any(x["pattern"]=="Bullish Engulfing" for x in detect_candle_patterns(d))
