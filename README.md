# Trading AI Analyzer — Version 1.0

Rule-based research application for Binance spot crypto data. It analyzes completed OHLCV candles, indicators, candlestick patterns, approximate chart patterns, market structure, volume, multiple timeframes, heuristic signal confidence, and ATR-based risk levels. Includes FastAPI, CLI, Streamlit dashboard, basic backtest and tests.

**Important:** Educational/research software only. No broker execution. Scores are heuristic signal-confidence distributions, NOT calibrated probabilities of profit or financial advice. Validate with out-of-sample testing before considering real use.

## Requirements
Python 3.10+. Internet connection. No Binance API key required for public spot klines.

## Windows setup
```powershell
cd Trading_AI_Analyzer_V1
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```
If activation is blocked, run `.venv\Scripts\python.exe -m pip install -r requirements.txt`.

## Run
API: `uvicorn app.main:app --reload` then open `http://127.0.0.1:8000/docs`

CLI: `python -m app.cli --symbol BTCUSDT --timeframe 15m`

Backtest: `python -m app.cli --symbol BTCUSDT --timeframe 15m --backtest`

Dashboard: `streamlit run dashboard.py`

Tests: `pytest -q`

## V1 defaults
- BTCUSDT; 15m main timeframe; context 5m, 1h, 4h, 1d.
- Indicators: RSI, MACD, EMA20/50/200, Bollinger Bands, ATR, ADX, OBV, volume SMA, VWAP.
- Candle patterns: Doji, Hammer, Shooting Star, Marubozu, Engulfing, Morning/Evening Star.
- Chart patterns: approximate Double Top/Bottom, Head & Shoulders variants, triangle candidates.
- Market structure: pivot highs/lows, HH/HL/LH/LL approximation, support/resistance.
- Regime: bullish/bearish trend, range, high volatility.
- Risk: ATR-based SL/TP and risk-based position-size estimate.
- Backtest: signal at close, entry next open; stop assumed first if SL and TP hit in same candle; fees/slippage approximated.

## API
- `GET /health`
- `GET /symbols`
- `GET /analyze?symbol=BTCUSDT&timeframe=15m&limit=500`
- `GET /backtest?symbol=BTCUSDT&timeframe=15m&limit=1000`

## Methodology caveats
1. The latest incomplete candle is dropped.
2. Chart pattern detection is heuristic and should be treated as candidate detection.
3. Indicator combinations are correlated; weights are initial hypotheses, not proven.
4. Scores are not win probabilities. V2 should create labelled outcomes, chronological splits, walk-forward validation and probability calibration.
5. Backtest is a baseline simulator, not production-grade. It omits partial fills, funding, borrow costs, spread dynamics, outages and portfolio-level risk.
6. Volume is exchange-specific. VWAP is calculated from the fetched candle data.
