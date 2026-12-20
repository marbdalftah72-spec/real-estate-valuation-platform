"""API-like dispatcher: handle(method, path, payload) -> (status, body)."""
from .engine import ValuationEngine
from .models import Property, ComparableSale
from .exceptions import ValidationError, NotFoundError
from .validation import validate_payload
from . import mortgage, rental, market, forecast, risk, taxes, insurance
from .reporting import valuation_report, to_markdown
from .persistence import SqliteStore

class ValuationAPI:
    def __init__(self, engine=None, store=None):
        self.engine=engine or ValuationEngine()
        self.store=store or SqliteStore()
        self.routes={
            ("GET","/health"): lambda p:(200,{"status":"ok","service":"real-estate-valuation"}),
            ("POST","/value"): self._value,
            ("POST","/mortgage"): self._mortgage,
            ("POST","/rental"): self._rental,
            ("POST","/forecast"): self._forecast,
            ("POST","/risk"): self._risk,
            ("POST","/market/stats"): self._market_stats,
            ("POST","/tax"): self._tax,
            ("POST","/insurance"): self._insurance,
            ("POST","/properties"): self._create_property,
            ("GET","/properties/count"): lambda p:(200,{"count":self.store.count()}),
        }
    def handle(self, method, path, payload=None):
        payload=payload or {}
        handler=self.routes.get((method.upper(), path))
        if handler is None: return (404,{"error":"route not found","method":method,"path":path})
        try: return handler(payload)
        except (ValidationError, ValueError) as e: return (400,{"error":str(e)})
        except NotFoundError as e: return (404,{"error":str(e)})
    def _value(self,p):
        validate_payload(p,["sqft"])
        comps=[ComparableSale(**c) for c in p.pop("comps",[])] if isinstance(p,dict) else []
        prop=Property.from_dict(p); result=self.engine.value(prop,comps)
        body=valuation_report(prop,result); body.update(result.to_dict())
        body["markdown"]=to_markdown(prop,result)
        return (200,body)
    def _mortgage(self,p):
        validate_payload(p,["principal","annual_rate","years"])
        pay=mortgage.monthly_payment(p["principal"],p["annual_rate"],p["years"])
        return (200,{"monthly_payment":round(pay,2),
            "total_interest":round(mortgage.total_interest(p["principal"],p["annual_rate"],p["years"]),2)})
    def _rental(self,p):
        validate_payload(p,["price","rent_monthly"])
        return (200,{"gross_yield":rental.gross_yield(p["price"],p["rent_monthly"]),
            "one_percent_rule":rental.one_percent_rule(p["price"],p["rent_monthly"]),
            "monthly_cashflow":round(rental.monthly_cashflow(p["rent_monthly"],p.get("mortgage",0)),2)})
    def _forecast(self,p):
        validate_payload(p,["value","years"])
        return (200,{"scenarios":forecast.scenario_values(p["value"],p["years"]),
            "projection":forecast.project_value(p["value"],p.get("rate",0.03),p["years"])})
    def _risk(self,p):
        score=risk.risk_score(**{k:v for k,v in p.items() if k in
            {"age","flood_zone","vacancy_rate","condition","ltv","market_volatility"}})
        return (200,{"risk_score":score,"band":risk.risk_band(score)})
    def _market_stats(self,p):
        validate_payload(p,["prices"]); return (200,market.market_stats(p["prices"]))
    def _tax(self,p):
        validate_payload(p,["assessed_value","tax_rate"])
        return (200,{"annual_tax":taxes.annual_property_tax(p["assessed_value"],p["tax_rate"],p.get("exemption",0))})
    def _insurance(self,p):
        validate_payload(p,["home_value"])
        return (200,{"annual_premium":round(insurance.annual_premium(p["home_value"],
            flood_zone=p.get("flood_zone",False),age=p.get("age",0),condition=p.get("condition",7)),2)})
    def _create_property(self,p):
        validate_payload(p,["sqft"]); prop=Property.from_dict(p)
        from .validation import validate_property; validate_property(prop)
        self.store.add(prop); return (201,{"id":prop.id,"property":prop.to_dict()})
