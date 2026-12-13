import streamlit as st
import plotly.graph_objects as go
from app.data.binance import fetch_klines
from app.analysis.pipeline import analyze_market
st.set_page_config(page_title="Trading AI Analyzer V1",layout="wide")
st.title("Trading AI Analyzer — Version 1.0")
st.caption("Research tool. Scores are heuristic, not calibrated win probabilities. No trade execution.")
with st.sidebar:
    symbol=st.text_input("Binance spot symbol","BTCUSDT").upper().strip()
    timeframe=st.selectbox("Timeframe",["5m","15m","1h","4h","1d"],index=1)
    limit=st.slider("Candles",250,1000,500,50)
    equity=st.number_input("Account equity",min_value=1.0,value=10000.0)
    risk=st.number_input("Risk per setup (%)",min_value=.1,max_value=5.0,value=1.0)
    run=st.button("Analyze",type="primary")
if run:
    try:
        with st.spinner("Analyzing completed candles..."):
            result=analyze_market(symbol,timeframe,limit,equity,risk);df=fetch_klines(symbol,timeframe,limit)
        c1,c2=st.columns([2,1])
        with c1:
            fig=go.Figure(data=[go.Candlestick(x=df.index,open=df.open,high=df.high,low=df.low,close=df.close)])
            fig.update_layout(title=f"{symbol} · {timeframe}",xaxis_rangeslider_visible=False,height=550)
            st.plotly_chart(fig,use_container_width=True)
        with c2:
            st.subheader("Decision");st.metric("Signal",result["overall"]["decision"])
            st.metric("Last price",f'{result["last_price"]:,.6f}')
            st.json(result["overall"]["confidence_distribution"])
            st.subheader("Risk levels");st.json(result["risk"])
            st.subheader("Market condition");st.json(result["market_condition"])
        for title,key in [("Indicator signals","indicator_signals"),("Candle patterns","candlestick_patterns"),
          ("Chart patterns","chart_patterns"),("Market structure","market_structure"),
          ("Multi-timeframe","multi_timeframe_signals")]:
            st.subheader(title);st.json(result[key])
        for w in result["warnings"]:st.warning(w)
        with st.expander("Full report"):st.json(result)
    except Exception as e:st.error(str(e))
else:st.info("Select a market and timeframe, then click Analyze.")
