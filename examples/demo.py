"""Runnable example."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from real_estate_valuation import Property, ValuationEngine, ValuationAPI
from real_estate_valuation.reporting import to_markdown

if __name__ == "__main__":
    prop = Property(sqft=2100, bedrooms=4, bathrooms=3, year_built=2012,
                    city="Denver", rent_monthly=3200)
    print(to_markdown(prop, ValuationEngine().value(prop)))
    print(ValuationAPI().handle("POST", "/mortgage",
          {"principal": 500000, "annual_rate": 0.06, "years": 30}))
