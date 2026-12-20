"""Portfolio aggregation and diversification."""
from collections import defaultdict

class Portfolio:
    def __init__(self, name="Portfolio"):
        self.name=name; self.entries=[]  # (property, value)
    def add(self, prop, value): self.entries.append((prop, float(value)))
    def total_value(self): return sum(v for _,v in self.entries)
    def count(self): return len(self.entries)
    def allocation(self, key="city"):
        buckets=defaultdict(float)
        for p,v in self.entries: buckets[getattr(p,key)]+=v
        total=self.total_value()
        return {k:(v/total if total else 0) for k,v in buckets.items()}
    def hhi(self, key="city"):
        return sum(s*s for s in self.allocation(key).values())
    def diversification_score(self, key="city"):
        return round((1-self.hhi(key))*100,2) if self.entries else 0.0
    def weighted_yield(self):
        total=self.total_value()
        if not total: return 0.0
        return sum(p.gross_annual_rent for p,_ in self.entries)/total
    def summary(self):
        return {"name":self.name,"count":self.count(),"total_value":self.total_value(),
                "by_city":self.allocation("city"),"by_type":self.allocation("property_type"),
                "diversification":self.diversification_score(),"gross_yield":self.weighted_yield()}
