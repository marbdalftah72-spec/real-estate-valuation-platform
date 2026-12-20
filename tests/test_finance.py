import unittest
from real_estate_valuation import mortgage, rental, taxes, insurance, forecast

class TestMortgage(unittest.TestCase):
    def test_payment_known(self): self.assertAlmostEqual(mortgage.monthly_payment(400000,0.065,30),2528.27,delta=1)
    def test_payment_zero_rate(self): self.assertAlmostEqual(mortgage.monthly_payment(120000,0,10),1000)
    def test_schedule_pays_off(self):
        s=mortgage.amortization_schedule(200000,0.06,15); self.assertEqual(s[-1]["balance"],0); self.assertEqual(len(s),180)
    def test_extra_payment_shortens(self):
        self.assertLess(len(mortgage.amortization_schedule(200000,0.06,30,500)),
                        len(mortgage.amortization_schedule(200000,0.06,30)))
    def test_total_interest_positive(self): self.assertGreater(mortgage.total_interest(200000,0.06,30),0)
    def test_ltv(self): self.assertAlmostEqual(mortgage.loan_to_value(320000,400000),0.8)
    def test_affordability(self): self.assertGreater(mortgage.max_affordable_price(8000,500,0.065,30,50000),300000)
    def test_affordability_no_budget(self): self.assertEqual(mortgage.max_affordable_price(1000,900,0.06,30,10000),10000)
    def test_dti(self): self.assertAlmostEqual(mortgage.debt_to_income(1500,6000),0.25)
    def test_refinance(self): self.assertAlmostEqual(mortgage.refinance_breakeven_months(2500,2200,6000),20)
    def test_refinance_never(self): self.assertEqual(mortgage.refinance_breakeven_months(2000,2200,6000),float("inf"))
    def test_equity_grows(self):
        self.assertGreater(mortgage.equity_after(300000,0.06,30,120,450000),
                           mortgage.equity_after(300000,0.06,30,0,450000))

class TestRentalTaxInsuranceForecast(unittest.TestCase):
    def test_gross_yield(self): self.assertAlmostEqual(rental.gross_yield(400000,2000),0.06)
    def test_net_yield(self): self.assertLess(rental.net_yield(400000,2000,6000),0.06)
    def test_cashflow(self): self.assertIsInstance(rental.monthly_cashflow(2600,1500),float)
    def test_cash_on_cash(self): self.assertAlmostEqual(rental.cash_on_cash(6000,60000),0.1)
    def test_break_even(self): self.assertAlmostEqual(rental.break_even_occupancy(24000,30000),0.8)
    def test_one_percent(self):
        self.assertTrue(rental.one_percent_rule(200000,2100)); self.assertFalse(rental.one_percent_rule(500000,2000))
    def test_irr(self): self.assertAlmostEqual(rental.irr_approx([-1000,1100]),0.1,delta=0.01)
    def test_tax(self): self.assertAlmostEqual(taxes.annual_property_tax(400000,0.011,40000),3960)
    def test_tax_cap(self): self.assertLessEqual(taxes.tax_with_cap(3000,1000000,0.02),3300.01)
    def test_insurance_flood_higher(self):
        self.assertGreater(insurance.annual_premium(400000,flood_zone=True),insurance.annual_premium(400000))
    def test_forecast_projection(self):
        p=forecast.project_value(100000,0.03,10); self.assertEqual(len(p),11); self.assertGreater(p[-1],130000)
    def test_scenarios(self):
        s=forecast.scenario_values(100000,10); self.assertLess(s["pessimistic"],s["optimistic"])
    def test_years_to_double(self): self.assertAlmostEqual(forecast.years_to_double(0.07),10.24,delta=0.1)
