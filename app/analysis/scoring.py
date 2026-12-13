WEIGHTS={"indicators":.25,"structure":.20,"chart_patterns":.20,"candles":.15,"volume":.10,"multi_timeframe":.10}
def val(s): return {"BUY":1.0,"SELL":-1.0,"NEUTRAL":0.0}.get(s,0.0)
def volume_signal(df):
    r=df.iloc[-1]
    if r.volume_sma20!=r.volume_sma20 or not r.volume_sma20:return "NEUTRAL"
    if r.volume>1.2*r.volume_sma20 and r.close>r.open:return "BUY"
    if r.volume>1.2*r.volume_sma20 and r.close<r.open:return "SELL"
    return "NEUTRAL"
def calculate_score(indicators,structure,patterns,candles,vol,mtf):
    cats={
      "indicators":sum(map(val,indicators.values()))/max(len(indicators),1),
      "structure":val("BUY" if structure["trend"]=="BULLISH" else "SELL" if structure["trend"]=="BEARISH" else "NEUTRAL"),
      "chart_patterns":sum(val(p["signal"]) for p in patterns if p.get("confirmed"))/max(sum(bool(p.get("confirmed")) for p in patterns),1),
      "candles":sum(val(p["signal"]) for p in candles)/max(len(candles),1),
      "volume":val(vol),
      "multi_timeframe":sum(map(val,mtf.values()))/max(len(mtf),1)}
    total=sum(WEIGHTS[k]*cats[k] for k in WEIGHTS)
    buy,sell=max(total,0),max(-total,0); neutral=max(0,1-abs(total)); denom=buy+sell+neutral
    dist={"BUY":round(100*buy/denom,1),"SELL":round(100*sell/denom,1),"NEUTRAL":round(100*neutral/denom,1)}
    decision="BUY" if total>=.20 else "SELL" if total<=-.20 else "NO_TRADE"
    return {"decision":decision,"score":round(total,4),"confidence_distribution":dist,
      "category_scores":{k:round(v,3) for k,v in cats.items()},"weights":WEIGHTS,
      "interpretation":"Heuristic signal-confidence distribution, not a calibrated probability of profit."}
