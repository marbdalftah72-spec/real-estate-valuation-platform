import unittest
from real_estate_valuation.models import Property, ComparableSale
from real_estate_valuation.config import ValuationConfig
from real_estate_valuation.engine import ValuationEngine
from real_estate_valuation.valuation_comparative import comparative_value, adjust_comparable, comparative_detail
from real_estate_valuation.valuation_income import *
from real_estate_valuation.valuation_cost import cost_value, replacement_cost, depreciation, land_value

P=lambda **kw: Property(sqft=1800,bedrooms=3,bathrooms=2,year_built=2005,rent_monthly=2600,**kw)
class TestValuation(unittest.TestCase):
    def test_comparative_baseline_positive(self): self.assertGreater(comparative_value(P(),[],ValuationConfig()),200000)
    def test_comparative_with_comps(self):
        comps=[ComparableSale(500000,1800),ComparableSale(520000,1900,distance_km=2)]
        v=comparative_value(P(),comps); self.assertTrue(400000<v<650000)
    def test_adjust_larger_subject_higher(self):
        c=ComparableSale(400000,1500)
        self.assertGreater(adjust_comparable(Property(sqft=2000),c),adjust_comparable(Property(sqft=1500),c))
    def test_comparative_detail(self):
        d=comparative_detail(P(),[ComparableSale(500000,1800)]); self.assertEqual(len(d["rows"]),1)
    def test_noi(self): self.assertAlmostEqual(net_operating_income(12000,0.0,management_rate=0.0),12000)
    def test_noi_vacancy(self): self.assertLess(net_operating_income(12000,0.1,management_rate=0),12000)
    def test_cap_value(self): self.assertAlmostEqual(cap_rate_value(55000,0.055),1000000)
    def test_implied_cap(self): self.assertAlmostEqual(implied_cap_rate(50000,1000000),0.05)
    def test_grm(self): self.assertAlmostEqual(gross_rent_multiplier(600000,60000),10)
    def test_value_by_grm(self): self.assertEqual(value_by_grm(60000,10),600000)
    def test_dcf_positive(self): self.assertGreater(dcf_value(36000),200000)
    def test_dcf_zero_years(self): self.assertEqual(dcf_value(36000,years=0),0)
    def test_income_value(self): self.assertGreater(income_value(P(),ValuationConfig()),0)
    def test_income_no_rent(self): self.assertEqual(income_value(Property(sqft=1000),ValuationConfig()),0)
    def test_cost_value(self): self.assertGreater(cost_value(P()),100000)
    def test_land_only(self):
        v=cost_value(Property(sqft=100,property_type="land",lot_sqft=10000)); self.assertEqual(v,280000)
    def test_replacement_and_depreciation(self):
        self.assertGreater(replacement_cost(P()),depreciation(P()))
    def test_land_value(self): self.assertEqual(land_value(Property(sqft=100,lot_sqft=5000)),140000)
    def test_engine_reconciled(self):
        r=ValuationEngine().value(P()); self.assertGreater(r.reconciled_value,0)
        self.assertLess(r.low_estimate,r.reconciled_value); self.assertGreater(r.high_estimate,r.reconciled_value)
        self.assertTrue(0<r.confidence<=1)
    def test_engine_notes_no_rent(self):
        r=ValuationEngine().value(Property(sqft=1200)); self.assertTrue(any("Income" in n for n in r.notes))
    def test_engine_with_comps_confidence(self):
        r=ValuationEngine().value(P(),[ComparableSale(500000,1800)]); self.assertGreater(r.confidence,0.3)
