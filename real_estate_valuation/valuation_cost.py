"""Cost approach: land + replacement cost - depreciation."""
from .utils import clamp

COST_PER_SQFT = {"single_family":210,"condo":190,"townhouse":200,"duplex":195,
                 "multi_family":180,"commercial":240,"land":0}

def replacement_cost(subject, cost_per_sqft=None):
    rate = cost_per_sqft or COST_PER_SQFT.get(subject.property_type, 200)
    quality = 0.85 + subject.condition/40.0
    return subject.sqft * rate * quality

def depreciation(subject, economic_life=60):
    effective_age = subject.age * (1.15 - subject.condition/20.0)
    fraction = clamp(effective_age / economic_life, 0, 0.85)
    return replacement_cost(subject) * fraction

def land_value(subject, land_price_per_sqft=28.0):
    return subject.lot_sqft * land_price_per_sqft

def cost_value(subject, land_price_per_sqft=28.0):
    if subject.property_type == "land":
        return land_value(subject, land_price_per_sqft)
    return land_value(subject, land_price_per_sqft) + replacement_cost(subject) - depreciation(subject)
