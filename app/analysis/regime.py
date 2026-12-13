def detect_regime(df):
    r=df.iloc[-1]; adx,atr,close=r.adx14,r.atr14,r.close
    pct=float(atr/close*100) if close and atr==atr else None
    if pct is None or adx!=adx: regime="UNKNOWN"
    elif pct>=2.5: regime="HIGH_VOLATILITY"
    elif adx>=22 and r.ema20>r.ema50: regime="TRENDING_BULLISH"
    elif adx>=22 and r.ema20<r.ema50: regime="TRENDING_BEARISH"
    else: regime="RANGE"
    return {"regime":regime,"adx":None if adx!=adx else float(adx),"atr_percent":pct}
