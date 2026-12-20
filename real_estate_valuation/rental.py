"""Rental economics."""
def gross_yield(price, rent_monthly): return rent_monthly*12/price if price else 0.0
def net_yield(price, rent_monthly, annual_expenses):
    return (rent_monthly*12-annual_expenses)/price if price else 0.0
def monthly_cashflow(rent, mortgage=0.0, taxes_m=0.0, insurance_m=0.0, hoa=0.0,
                     maintenance_m=0.0, vacancy_rate=0.05, management_rate=0.08):
    effective = rent*(1-vacancy_rate)
    return effective - effective*management_rate - mortgage - taxes_m - insurance_m - hoa - maintenance_m
def cash_on_cash(annual_cashflow, cash_invested):
    return annual_cashflow/cash_invested if cash_invested else 0.0
def break_even_occupancy(fixed_costs_annual, gross_potential_rent):
    return fixed_costs_annual/gross_potential_rent if gross_potential_rent else 0.0
def one_percent_rule(price, rent_monthly): return rent_monthly >= price*0.01
def rent_to_price_ratio(price, rent_monthly): return rent_monthly/price if price else 0.0
def irr_approx(cashflows, guess=0.1):
    """Newton/bisection IRR for periodic cashflows."""
    def npv(r): return sum(cf/(1+r)**i for i, cf in enumerate(cashflows))
    lo, hi = -0.9, 5.0
    if npv(lo)*npv(hi) > 0: return 0.0
    for _ in range(100):
        mid = (lo+hi)/2
        if npv(lo)*npv(mid) <= 0: hi = mid
        else: lo = mid
    return (lo+hi)/2
