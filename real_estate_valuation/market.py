"""Market statistics and indices."""
from .utils import median, percentile, mean, cagr, linear_regression

class MarketSeries:
    def __init__(self, city, prices):  # prices: list of (year, median_price)
        self.city = city; self.prices = sorted(prices)
    def latest(self): return self.prices[-1][1] if self.prices else 0.0
    def growth_cagr(self):
        if len(self.prices) < 2: return 0.0
        (y0,p0),(y1,p1) = self.prices[0], self.prices[-1]
        return cagr(p0,p1,y1-y0)
    def trend(self):
        xs=[float(y) for y,_ in self.prices]; ys=[float(p) for _,p in self.prices]
        slope, intercept, r2 = linear_regression(xs,ys)
        return {"slope_per_year":slope,"intercept":intercept,"r_squared":r2}
    def forecast(self, year):
        t=self.trend(); return max(0.0, t["slope_per_year"]*year+t["intercept"])
    def index(self, base_year=None):
        if not self.prices: return []
        base = dict(self.prices).get(base_year, self.prices[0][1])
        return [(y, p/base*100) for y,p in self.prices]

def market_stats(prices):
    if not prices: return {"count":0,"median":0,"mean":0,"p25":0,"p75":0,"min":0,"max":0}
    return {"count":len(prices),"median":median(prices),"mean":mean(prices),
            "p25":percentile(prices,25),"p75":percentile(prices,75),
            "min":min(prices),"max":max(prices)}

def months_of_supply(active_listings, monthly_sales):
    return active_listings/monthly_sales if monthly_sales else 0.0
def market_condition(months):
    return "seller" if months < 4 else ("balanced" if months <= 6 else "buyer")
def price_reduction_rate(original, current):
    return (original-current)/original if original else 0.0
