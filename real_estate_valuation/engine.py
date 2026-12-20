"""Reconciliation engine combining the three approaches."""
from .config import ValuationConfig
from .models import ValuationResult
from .validation import validate_property
from .valuation_comparative import comparative_value
from .valuation_income import income_value
from .valuation_cost import cost_value
from .utils import stdev, mean, clamp

class ValuationEngine:
    def __init__(self, config=None): self.config=config or ValuationConfig()
    def value(self, prop, comps=None):
        validate_property(prop)
        comp=comps or []
        cv=comparative_value(prop, comp, self.config)
        iv=income_value(prop, self.config)
        kv=cost_value(prop)
        parts={"comparative":cv,"income":iv,"cost":kv}
        active={k:v for k,v in parts.items() if v>0}
        wsum=sum(self.config.weights[k] for k in active)
        reconciled=sum(v*self.config.weights[k] for k,v in active.items())/wsum if wsum else 0
        spread=stdev(list(active.values()))/mean(list(active.values())) if len(active)>1 and mean(list(active.values())) else 0.15
        confidence=clamp(0.95-spread,0.35,0.97)
        if comp: confidence=clamp(confidence+0.03,0,0.98)
        margin=reconciled*(1-confidence)*0.6
        notes=[]
        if not prop.rent_monthly: notes.append("Income approach skipped: no rent supplied.")
        if not comp: notes.append("Comparative approach used city price-per-sqft baseline.")
        return ValuationResult(property_id=prop.id, comparative_value=round(cv,2),
            income_value=round(iv,2), cost_value=round(kv,2),
            reconciled_value=round(reconciled,2), confidence=round(confidence,4),
            low_estimate=round(reconciled-margin,2), high_estimate=round(reconciled+margin,2),
            notes=notes)
