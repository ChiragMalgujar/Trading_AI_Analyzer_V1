from app.data.binance import fetch_klines
from app.analysis.indicators import add_indicators,classify_indicators
from app.analysis.candles import detect_candle_patterns
from app.analysis.structure import analyze_structure
from app.analysis.chart_patterns import detect_chart_patterns
from app.analysis.regime import detect_regime
from app.analysis.scoring import calculate_score,volume_signal
from app.analysis.risk import calculate_risk

def _number(v):
    try:return None if v!=v else float(v)
    except (TypeError,ValueError):return None

def analyze_market(symbol="BTCUSDT",timeframe="15m",limit=500,account_equity=10000,risk_percent=1):
    df=add_indicators(fetch_klines(symbol,timeframe,limit))
    mtf={}
    for tf in ["5m","1h","4h","1d"]:
        try:
            d=add_indicators(fetch_klines(symbol,tf,max(250,min(limit,500))))
            sig=classify_indicators(d); nums=[1 if x=="BUY" else -1 if x=="SELL" else 0 for x in sig.values()]
            avg=sum(nums)/len(nums)
            mtf[tf]="BUY" if avg>=.25 else "SELL" if avg<=-.25 else "NEUTRAL"
        except Exception:
            mtf[tf]="UNAVAILABLE"
    indicators=classify_indicators(df); structure=analyze_structure(df)
    candles=detect_candle_patterns(df); patterns=detect_chart_patterns(df); regime=detect_regime(df)
    vol=volume_signal(df)
    score=calculate_score(indicators,structure,patterns,candles,vol,{k:v for k,v in mtf.items() if v!="UNAVAILABLE"})
    risk=calculate_risk(df,score["decision"],account_equity,risk_percent)
    r=df.iloc[-1]
    return {"symbol":symbol.upper(),"timeframe":timeframe,"as_of":df.index[-1].isoformat(),
      "last_price":float(r.close),"market_condition":regime,"indicator_signals":indicators,
      "indicator_values":{k:_number(r.get(k)) for k in ["rsi14","macd","macd_signal","ema20","ema50","ema200","atr14","adx14","volume","volume_sma20"]},
      "candlestick_patterns":candles,"chart_patterns":patterns,"market_structure":structure,
      "volume_signal":vol,"multi_timeframe_signals":mtf,"overall":score,"risk":risk,
      "warnings":["Heuristic output only; not calibrated win probability or a recommendation.",
      "Pattern recognition is approximate. Confirm independently.","Latest incomplete candle is excluded."]}
