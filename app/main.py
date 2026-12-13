from fastapi import FastAPI,HTTPException,Query
from app.config import DEFAULT_SYMBOL,DEFAULT_TIMEFRAME,DEFAULT_LIMIT,TIMEFRAMES,FEE_RATE,SLIPPAGE_RATE
from app.analysis.pipeline import analyze_market
from app.data.binance import fetch_klines
from app.backtesting.engine import backtest

app=FastAPI(title="Trading AI Analyzer V1",version="1.0.0",
 description="Rule-based market research analyzer. No order execution.")
@app.get("/health")
def health():return {"status":"ok","version":"1.0.0"}
@app.get("/symbols")
def symbols():return {"symbols":["BTCUSDT","ETHUSDT","BNBUSDT","SOLUSDT","XRPUSDT"],"note":"Examples only."}
@app.get("/analyze")
def analyze(symbol=DEFAULT_SYMBOL,timeframe=DEFAULT_TIMEFRAME,limit:int=Query(DEFAULT_LIMIT,ge=250,le=1000),
 account_equity:float=Query(10000,gt=0),risk_percent:float=Query(1,gt=0,le=5)):
    if timeframe not in TIMEFRAMES:raise HTTPException(400,"Unsupported timeframe")
    try:return analyze_market(symbol,timeframe,limit,account_equity,risk_percent)
    except Exception as e:raise HTTPException(502,str(e))
@app.get("/backtest")
def run_backtest(symbol=DEFAULT_SYMBOL,timeframe=DEFAULT_TIMEFRAME,limit:int=Query(1000,ge=250,le=1000)):
    try:return {"symbol":symbol.upper(),"timeframe":timeframe,
      "results":backtest(fetch_klines(symbol,timeframe,limit),FEE_RATE,SLIPPAGE_RATE)}
    except Exception as e:raise HTTPException(502,str(e))
