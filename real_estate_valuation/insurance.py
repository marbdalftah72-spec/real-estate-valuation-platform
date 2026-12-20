"""Insurance premium estimation."""
def annual_premium(home_value, base_rate=0.0035, flood_zone=False, age=0, condition=7):
    premium=home_value*base_rate
    if flood_zone: premium*=1.6
    premium*=1+min(age,60)*0.004
    premium*=1+(10-condition)*0.02
    return premium
def coverage_ratio(coverage, replacement_cost):
    return coverage/replacement_cost if replacement_cost else 0.0
def deductible_saving(premium, deductible_increase, factor=0.00008):
    return premium*factor*deductible_increase/1000*10
