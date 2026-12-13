import numpy as np

def pivots(series, left=3, right=3, kind="high"):
    v = series.to_numpy(dtype=float); out=[]
    for i in range(left, len(v)-right):
        w=v[i-left:i+right+1]
        if kind=="high" and v[i]==np.nanmax(w): out.append((i,float(v[i])))
        if kind=="low" and v[i]==np.nanmin(w): out.append((i,float(v[i])))
    return out

def analyze_structure(df):
    highs, lows = pivots(df.high,kind="high"), pivots(df.low,kind="low")
    def seq(points):
        if len(points)<2:return "UNKNOWN"
        a,b=points[-2][1],points[-1][1]
        return "RISING" if b>a else "FALLING" if b<a else "FLAT"
    hs,ls=seq(highs),seq(lows)
    trend="BULLISH" if hs==ls=="RISING" else "BEARISH" if hs==ls=="FALLING" else "SIDEWAYS"
    if hs=="UNKNOWN" or ls=="UNKNOWN": trend="UNKNOWN"
    price=float(df.close.iloc[-1])
    rh=[p[1] for p in highs[-5:]]; rl=[p[1] for p in lows[-5:]]
    return {"trend":trend,"swing_high_sequence":hs,"swing_low_sequence":ls,
        "higher_highs":hs=="RISING","higher_lows":ls=="RISING",
        "lower_highs":hs=="FALLING","lower_lows":ls=="FALLING",
        "support":min(rl,key=lambda z:abs(z-price)) if rl else None,
        "resistance":min(rh,key=lambda z:abs(z-price)) if rh else None,
        "pivot_highs":rh,"pivot_lows":rl}
