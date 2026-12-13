def calculate_risk(df,decision,account_equity=10000,risk_percent=1,atr_multiple=1.5,reward_risk=2):
    r=df.iloc[-1]; entry=float(r.close); a=float(r.atr14) if r.atr14==r.atr14 else 0
    risk_amount=account_equity*risk_percent/100
    if decision not in {"BUY","SELL"} or a<=0:
        return {"entry":entry,"stop_loss":None,"take_profit":None,"risk_reward":f"1:{reward_risk}",
                "position_size_units":None,"risk_amount":round(risk_amount,2),"status":"NO_TRADE_OR_INSUFFICIENT_ATR"}
    d=a*atr_multiple; side=1 if decision=="BUY" else -1
    stop=entry-side*d; target=entry+side*d*reward_risk
    return {"entry":entry,"stop_loss":stop,"take_profit":target,"risk_reward":f"1:{reward_risk}",
            "position_size_units":risk_amount/d,"risk_amount":risk_amount,"atr":a,
            "status":"PROPOSED_LEVELS_NOT_EXECUTION_INSTRUCTIONS"}
