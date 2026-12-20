import unittest
from real_estate_valuation.models import Property, ComparableSale
from real_estate_valuation.validation import validate_property, validate_rate, validate_payload
from real_estate_valuation.exceptions import ValidationError
from real_estate_valuation.config import ValuationConfig
from real_estate_valuation.exceptions import ConfigurationError

class TestModels(unittest.TestCase):
    def test_defaults_and_id(self):
        p=Property(sqft=1500); self.assertTrue(p.id); self.assertEqual(p.city,"Austin")
    def test_age_nonnegative(self): self.assertGreaterEqual(Property(sqft=1000,year_built=2000).age,20)
    def test_price_per_sqft(self):
        self.assertEqual(Property(sqft=1000,sale_price=300000).price_per_sqft,300)
    def test_price_per_sqft_zero(self): self.assertEqual(Property(sqft=1000).price_per_sqft,0)
    def test_gross_rent(self): self.assertEqual(Property(sqft=1000,rent_monthly=2000).gross_annual_rent,24000)
    def test_roundtrip_dict(self):
        p=Property(sqft=1234,city="Denver"); q=Property.from_dict(p.to_dict())
        self.assertEqual(q.sqft,1234); self.assertEqual(q.city,"Denver")
    def test_from_dict_ignores_unknown(self):
        self.assertEqual(Property.from_dict({"sqft":900,"unknown":1}).sqft,900)
    def test_comp_ppsf(self): self.assertEqual(ComparableSale(400000,2000).price_per_sqft,200)
    def test_valid_property(self): self.assertTrue(validate_property(Property(sqft=1000)))
    def test_invalid_sqft(self):
        with self.assertRaises(ValidationError): validate_property(Property(sqft=0))
    def test_invalid_condition(self):
        with self.assertRaises(ValidationError): validate_property(Property(sqft=1000,condition=99))
    def test_invalid_type(self):
        with self.assertRaises(ValidationError): validate_property(Property(sqft=1000,property_type="castle"))
    def test_invalid_latitude(self):
        with self.assertRaises(ValidationError): validate_property(Property(sqft=1000,latitude=200))
    def test_invalid_postal(self):
        with self.assertRaises(ValidationError): validate_property(Property(sqft=1000,postal_code="abc"))
    def test_validate_rate(self):
        self.assertTrue(validate_rate(0.05))
        with self.assertRaises(ValidationError): validate_rate(1.5)
    def test_validate_payload(self):
        self.assertTrue(validate_payload({"a":1},["a"]))
        with self.assertRaises(ValidationError): validate_payload({},["a"])
    def test_config_defaults(self):
        c=ValuationConfig(); self.assertEqual(c.price_per_sqft("Austin"),285)
        self.assertEqual(c.price_per_sqft("Nowhere"),250)
    def test_config_bad_weights(self):
        with self.assertRaises(ConfigurationError): ValuationConfig(weights={"comparative":1,"income":1,"cost":0})
