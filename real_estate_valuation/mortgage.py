"""Mortgage mathematics."""
from .validation import validate_positive

def monthly_payment(principal, annual_rate, years):
    validate_positive(principal, "principal"); validate_positive(years, "years")
    n = int(years*12); r = annual_rate/12
    if r == 0: return principal/n
    return principal * r*(1+r)**n / ((1+r)**n - 1)

def amortization_schedule(principal, annual_rate, years, extra_monthly=0.0):
    pay = monthly_payment(principal, annual_rate, years)
    r = annual_rate/12; balance = principal; rows=[]
    for month in range(1, int(years*12)+1):
        interest = balance*r
        principal_paid = min(balance, pay - interest + extra_monthly)
        balance = max(0.0, balance - principal_paid)
        rows.append({"month":month,"payment":pay+extra_monthly,"interest":interest,
                     "principal":principal_paid,"balance":balance})
        if balance <= 0: break
    return rows

def total_interest(principal, annual_rate, years, extra_monthly=0.0):
    return sum(r["interest"] for r in amortization_schedule(principal, annual_rate, years, extra_monthly))

def loan_to_value(loan, value): return loan/value if value else 0.0

def max_affordable_price(monthly_income, monthly_debts, annual_rate, years,
                         down_payment=0.0, front_ratio=0.28, back_ratio=0.36):
    budget = min(monthly_income*front_ratio, monthly_income*back_ratio - monthly_debts)
    if budget <= 0: return down_payment
    r = annual_rate/12; n = int(years*12)
    loan = budget*n if r == 0 else budget*((1+r)**n-1)/(r*(1+r)**n)
    return loan + down_payment

def debt_to_income(monthly_debts, monthly_income):
    return monthly_debts/monthly_income if monthly_income else 0.0

def refinance_breakeven_months(current_payment, new_payment, closing_costs):
    saving = current_payment - new_payment
    return closing_costs/saving if saving > 0 else float("inf")

def equity_after(principal, annual_rate, years, months_paid, home_value):
    sched = amortization_schedule(principal, annual_rate, years)
    idx = min(max(months_paid,0), len(sched))
    balance = sched[idx-1]["balance"] if idx else principal
    return home_value - balance
