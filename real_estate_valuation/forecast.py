"""Appreciation and rent forecasting."""
def project_value(value, annual_rate, years):
    return [value*(1+annual_rate)**t for t in range(years+1)]
def project_rent(rent_monthly, annual_rate, years):
    return [rent_monthly*(1+annual_rate)**t for t in range(years+1)]
def years_to_double(rate):
    import math
    return math.log(2)/math.log(1+rate) if rate>0 else float("inf")
def scenario_values(value, years, rates=None):
    rates=rates or {"pessimistic":0.0,"base":0.03,"optimistic":0.06}
    return {k:value*(1+r)**years for k,r in rates.items()}
