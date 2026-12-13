import pandas as pd
from app.analysis.indicators import add_indicators,classify_indicators
from app.analysis.structure import analyze_structure
from app.analysis.scoring import calculate_score,volume_signal

def backtest(df,fee_rate=.001,slippage_rate=.0005,account_equity=10000,risk_percent=1,atr_multiple=1.5,reward_risk=2):
    data=add_indicators(df.copy()); trades=[]; equity=float(account_equity)
    i=220 if len(data)>230 else 50
    while i<len(data)-1:
        hist=data.iloc[:i+1]
        sig=classify_indicators(hist); st=analyze_structure(hist)
        score=calculate_score(sig,st,[],[],volume_signal(hist),{})
        decision=score["decision"]
        if decision=="NO_TRADE": i+=1; continue
        side=1 if decision=="BUY" else -1
        entry=float(data.open.iloc[i+1])*(1+slippage_rate*side)
        av=float(data.atr14.iloc[i])
        if pd.isna(av) or av<=0:i+=1;continue
        dist=av*atr_multiple; stop=entry-side*dist; target=entry+side*dist*reward_risk
        exit_price=None; reason=None; exit_i=None
        for j in range(i+1,len(data)):
            hi,lo=float(data.high.iloc[j]),float(data.low.iloc[j])
            sh=lo<=stop if side==1 else hi>=stop
            th=hi>=target if side==1 else lo<=target
            if sh and th:exit_price,reason,exit_i=stop,"STOP_SAME_BAR_CONSERVATIVE",j;break
            if sh:exit_price,reason,exit_i=stop,"STOP",j;break
            if th:exit_price,reason,exit_i=target,"TARGET",j;break
        if exit_price is None:exit_i=len(data)-1;exit_price=float(data.close.iloc[-1]);reason="END_OF_DATA"
        exit_price*=1-slippage_rate*side
        ret=side*(exit_price-entry)/entry-2*fee_rate
        pnl=equity*(risk_percent/100)*(ret/(dist/entry))
        equity+=pnl
        trades.append({"signal_time":data.index[i].isoformat(),"entry_time":data.index[i+1].isoformat(),
          "exit_time":data.index[exit_i].isoformat(),"side":decision,"entry":entry,"exit":exit_price,
          "reason":reason,"net_return_pct":ret*100,"pnl":pnl,"equity":equity})
        i=exit_i+1
    if not trades:return {"trade_count":0,"message":"No trades generated.","trades":[]}
    t=pd.DataFrame(trades); wins=t.loc[t.pnl>0,"pnl"].sum(); losses=abs(t.loc[t.pnl<0,"pnl"].sum())
    peak=t.equity.cummax(); dd=(t.equity-peak)/peak
    return {"trade_count":len(t),"win_rate_pct":round(100*(t.pnl>0).sum()/len(t),2),
      "net_pnl":round(float(t.pnl.sum()),2),"ending_equity":round(equity,2),
      "profit_factor":round(float(wins/losses),3) if losses else None,
      "max_drawdown_pct":round(float(abs(dd.min())*100),2),
      "average_trade_return_pct":round(float(t.net_return_pct.mean()),4),
      "assumptions":["Signal at close; enter next candle open.","If SL and TP hit in same candle, assume SL first.",
      "Fees and slippage are simplified estimates.","One position at a time; baseline simulator only."],"trades":trades}
