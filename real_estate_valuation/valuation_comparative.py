"""Sales comparison approach."""
from .utils import weighted_average, median, clamp

def adjust_comparable(subject, comp, market_monthly_growth=0.002):
    """Adjust a comparable sale toward the subject; return adjusted price."""
    ppsf = comp.price_per_sqft
    price = comp.sale_price
    price += (subject.sqft - comp.sqft) * ppsf * 0.85
    price += (subject.bedrooms - comp.bedrooms) * 8000
    price += (subject.bathrooms - comp.bathrooms) * 12000
    price += (subject.condition - comp.condition) * 6000
    price += (comp.year_built - subject.year_built) * -350  # newer subject worth more
    price *= (1 + market_monthly_growth) ** comp.months_ago
    return max(price, 0.0)

def comp_weight(comp):
    return 1.0 / (1.0 + comp.distance_km) * 1.0 / (1.0 + comp.months_ago / 6.0)

def comparative_value(subject, comps, config=None):
    if not comps:
        base = config.price_per_sqft(subject.city) if config else 250.0
        cond_factor = 0.8 + subject.condition / 50.0   # 0.82..1.0
        age_factor = clamp(1 - subject.age * 0.0015, 0.7, 1.0)
        return subject.sqft * base * cond_factor * age_factor + subject.bedrooms*3000
    adjusted = [adjust_comparable(subject, c) for c in comps]
    weights = [comp_weight(c) for c in comps]
    return weighted_average(adjusted, weights)

def comparative_detail(subject, comps):
    rows = [{"adjusted_price": adjust_comparable(subject, c),
             "weight": comp_weight(c), "price_per_sqft": c.price_per_sqft} for c in comps]
    prices = [r["adjusted_price"] for r in rows]
    return {"rows": rows, "median": median(prices),
            "spread_pct": (max(prices)-min(prices))/median(prices) if prices and median(prices) else 0.0}
