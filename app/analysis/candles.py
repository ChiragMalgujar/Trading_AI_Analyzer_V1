def detect_candle_patterns(df):
    if len(df) < 3: return []
    a,b,c = df.iloc[-3],df.iloc[-2],df.iloc[-1]
    o,h,l,cl = c.open,c.high,c.low,c.close
    body, rng = abs(cl-o), max(h-l,1e-12)
    upper, lower = h-max(o,cl), min(o,cl)-l
    prev_body = abs(b.close-b.open)
    result = []
    def add(name, direction, strength="LOW"):
        result.append({"pattern":name,"direction":direction,"signal":"BUY" if direction=="BULLISH" else "SELL","strength":strength})
    if body/rng <= .10:
        result.append({"pattern":"Doji","direction":"INDECISION","signal":"NEUTRAL","strength":"LOW"})
    if lower >= 2*max(body,1e-12) and upper <= max(body,rng*.15) and cl>o: add("Hammer","BULLISH")
    if upper >= 2*max(body,1e-12) and lower <= max(body,rng*.15) and cl<o: add("Shooting Star","BEARISH")
    if cl>o and body/rng>=.85: add("Bullish Marubozu","BULLISH","MEDIUM")
    if cl<o and body/rng>=.85: add("Bearish Marubozu","BEARISH","MEDIUM")
    if b.close<b.open and cl>o and o<=b.close and cl>=b.open: add("Bullish Engulfing","BULLISH","MEDIUM")
    if b.close>b.open and cl<o and o>=b.close and cl<=b.open: add("Bearish Engulfing","BEARISH","MEDIUM")
    if a.close<a.open and prev_body<abs(a.close-a.open)*.6 and cl>o and cl>(a.open+a.close)/2: add("Morning Star","BULLISH","MEDIUM")
    if a.close>a.open and prev_body<abs(a.close-a.open)*.6 and cl<o and cl<(a.open+a.close)/2: add("Evening Star","BEARISH","MEDIUM")
    return result
