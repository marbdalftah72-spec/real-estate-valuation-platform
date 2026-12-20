"""Risk assessment and sensitivity."""
from .utils import clamp

def risk_score(age=0, flood_zone=False, vacancy_rate=0.05, condition=7,
               ltv=0.8, market_volatility=0.1):
    score=0.0
    score+=clamp(age/80,0,1)*20
    score+=25 if flood_zone else 0
    score+=clamp(vacancy_rate/0.25,0,1)*20
    score+=(10-condition)/10*15
    score+=clamp((ltv-0.6)/0.4,0,1)*10
    score+=clamp(market_volatility/0.3,0,1)*10
    return clamp(score,0,100)

def risk_band(score):
    return "low" if score<30 else "moderate" if score<55 else "high" if score<75 else "severe"

def sensitivity(base_value, shocks):
    """shocks: dict name->fractional change; returns dict name->value."""
    return {k: base_value*(1+v) for k,v in shocks.items()}

def value_at_risk(values, confidence=0.95):
    if not values: return 0.0
    s=sorted(values); idx=int((1-confidence)*len(s))
    return s[clamp(idx,0,len(s)-1)]
