import argparse,json
from app.analysis.pipeline import analyze_market
from app.data.binance import fetch_klines
from app.backtesting.engine import backtest
from app.config import FEE_RATE,SLIPPAGE_RATE
def main():
    p=argparse.ArgumentParser(description="Trading AI Analyzer V1")
    p.add_argument("--symbol",default="BTCUSDT");p.add_argument("--timeframe",default="15m")
    p.add_argument("--limit",type=int,default=500);p.add_argument("--backtest",action="store_true")
    a=p.parse_args()
    if a.backtest:r={"symbol":a.symbol,"timeframe":a.timeframe,"backtest":backtest(fetch_klines(a.symbol,a.timeframe,a.limit),FEE_RATE,SLIPPAGE_RATE)}
    else:r=analyze_market(a.symbol,a.timeframe,a.limit)
    print(json.dumps(r,indent=2,default=str))
if __name__=="__main__":main()
