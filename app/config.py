import os
from dotenv import load_dotenv
load_dotenv()
BINANCE_BASE_URL = os.getenv("BINANCE_BASE_URL", "https://api.binance.com").rstrip("/")
DEFAULT_SYMBOL = os.getenv("DEFAULT_SYMBOL", "BTCUSDT").upper()
DEFAULT_TIMEFRAME = os.getenv("DEFAULT_TIMEFRAME", "15m")
DEFAULT_LIMIT = int(os.getenv("DEFAULT_LIMIT", "500"))
FEE_RATE = float(os.getenv("FEE_RATE", "0.001"))
SLIPPAGE_RATE = float(os.getenv("SLIPPAGE_RATE", "0.0005"))
TIMEFRAMES = {"1m","3m","5m","15m","30m","1h","2h","4h","6h","8h","12h","1d","3d","1w"}
