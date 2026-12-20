"""Income capitalization and DCF approaches."""
from .validation import validate_rate

def net_operating_income(annual_rent, vacancy_rate=0.05, operating_expenses=0.0,
                         management_rate=0.08, maintenance=0.0, taxes=0.0, insurance=0.0, hoa_annual=0.0):
    validate_rate(vacancy_rate, "vacancy_rate")
    effective = annual_rent * (1 - vacancy_rate)
    expenses = operating_expenses + effective*management_rate + maintenance + taxes + insurance + hoa_annual
    return effective - expenses

def cap_rate_value(noi, cap_rate):
    validate_rate(cap_rate, "cap_rate")
    return noi / cap_rate if cap_rate else 0.0

def implied_cap_rate(noi, price): return noi / price if price else 0.0

def gross_rent_multiplier(price, annual_rent):
    return price / annual_rent if annual_rent else 0.0

def value_by_grm(annual_rent, grm): return annual_rent * grm

def dcf_value(annual_rent, years=10, rent_growth=0.025, discount_rate=0.08,
              vacancy_rate=0.05, expense_ratio=0.35, terminal_cap=0.06):
    if years <= 0: return 0.0
    total = 0.0; rent = annual_rent
    for t in range(1, years+1):
        noi = rent * (1-vacancy_rate) * (1-expense_ratio)
        total += noi / (1+discount_rate)**t
        rent *= (1+rent_growth)
    terminal_noi = rent * (1-vacancy_rate) * (1-expense_ratio)
    total += (terminal_noi/terminal_cap) / (1+discount_rate)**years if terminal_cap else 0
    return total

def income_value(subject, config):
    if not subject.rent_monthly: return 0.0
    annual = subject.gross_annual_rent
    taxes = subject.sale_price * subject.tax_rate if subject.sale_price else annual*0.12
    noi = net_operating_income(annual, config.vacancy_rate,
        management_rate=config.management_rate,
        maintenance=annual*config.maintenance_rate*4, taxes=taxes,
        hoa_annual=subject.hoa_monthly*12)
    cap_val = cap_rate_value(noi, config.default_cap_rate)
    dcf = dcf_value(annual, discount_rate=config.discount_rate,
                    rent_growth=config.rent_growth_rate, vacancy_rate=config.vacancy_rate)
    return (cap_val + dcf) / 2 if dcf else cap_val
