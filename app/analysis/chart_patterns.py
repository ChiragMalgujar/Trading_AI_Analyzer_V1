from app.analysis.structure import pivots

def detect_chart_patterns(df):
    # Heuristic candidate detection, not definitive pattern recognition.
    if len(df)<80:return []
    highs,lows=pivots(df.high),pivots(df.low,kind="low")
    close=float(df.close.iloc[-1]); atr=float((df.high-df.low).tail(14).mean())
    tol=max(atr*.8,close*.002); found=[]
    if len(highs)>=2:
        p,q=highs[-2],highs[-1]
        if abs(p[1]-q[1])<=tol:
            found.append({"pattern":"Possible Double Top","direction":"BEARISH","signal":"SELL",
                          "confirmed":close<float(df.low.iloc[p[0]:q[0]+1].min())})
    if len(lows)>=2:
        p,q=lows[-2],lows[-1]
        if abs(p[1]-q[1])<=tol:
            found.append({"pattern":"Possible Double Bottom","direction":"BULLISH","signal":"BUY",
                          "confirmed":close>float(df.high.iloc[p[0]:q[0]+1].max())})
    if len(highs)>=3:
        p=[x[1] for x in highs[-3:]]
        if p[1]>p[0]+tol*.25 and p[1]>p[2]+tol*.25 and abs(p[0]-p[2])<=tol*1.5:
            found.append({"pattern":"Possible Head and Shoulders","direction":"BEARISH","signal":"SELL","confirmed":close<min(p[0],p[2])})
    if len(lows)>=3:
        p=[x[1] for x in lows[-3:]]
        if p[1]<p[0]-tol*.25 and p[1]<p[2]-tol*.25 and abs(p[0]-p[2])<=tol*1.5:
            found.append({"pattern":"Possible Inverse Head and Shoulders","direction":"BULLISH","signal":"BUY","confirmed":close>max(p[0],p[2])})
    recent=df.tail(30)
    hs=(recent.high.iloc[-1]-recent.high.iloc[0])/30
    ls=(recent.low.iloc[-1]-recent.low.iloc[0])/30
    if hs < -atr*.005 and ls > atr*.005:
        found.append({"pattern":"Possible Symmetrical Triangle","direction":"NEUTRAL","signal":"NEUTRAL","confirmed":False})
    elif abs(hs)<atr*.005 and ls>atr*.005:
        found.append({"pattern":"Possible Ascending Triangle","direction":"BULLISH","signal":"BUY","confirmed":False})
    elif hs < -atr*.005 and abs(ls)<atr*.005:
        found.append({"pattern":"Possible Descending Triangle","direction":"BEARISH","signal":"SELL","confirmed":False})
    return found
