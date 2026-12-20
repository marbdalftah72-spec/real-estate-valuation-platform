import unittest, tempfile, pathlib, io, contextlib
from real_estate_valuation.models import Property
from real_estate_valuation.portfolio import Portfolio
from real_estate_valuation.persistence import JsonStore, SqliteStore
from real_estate_valuation.exceptions import NotFoundError
from real_estate_valuation.api import ValuationAPI
from real_estate_valuation.cli import main
from real_estate_valuation.engine import ValuationEngine
from real_estate_valuation.reporting import to_markdown, to_json, portfolio_markdown

class TestPortfolio(unittest.TestCase):
    def setUp(self):
        self.pf=Portfolio("Test")
        self.pf.add(Property(sqft=1500,city="Austin",rent_monthly=2000),400000)
        self.pf.add(Property(sqft=1500,city="Denver",rent_monthly=2200,property_type="condo"),600000)
    def test_total(self): self.assertEqual(self.pf.total_value(),1000000)
    def test_allocation_sums_one(self): self.assertAlmostEqual(sum(self.pf.allocation().values()),1)
    def test_diversification(self): self.assertGreater(self.pf.diversification_score(),0)
    def test_yield(self): self.assertAlmostEqual(self.pf.weighted_yield(),50400/1000000)
    def test_summary(self): self.assertEqual(self.pf.summary()["count"],2)

class TestPersistence(unittest.TestCase):
    def test_json_roundtrip(self):
        with tempfile.TemporaryDirectory() as d:
            store=JsonStore(pathlib.Path(d)/"props.json")
            store.add(Property(sqft=1500,id="p1")); self.assertEqual(store.get("p1").sqft,1500)
            self.assertTrue(store.delete("p1"))
            with self.assertRaises(NotFoundError): store.get("p1")
    def test_json_empty(self):
        with tempfile.TemporaryDirectory() as d:
            self.assertEqual(JsonStore(pathlib.Path(d)/"x.json").load_all(),[])
    def test_sqlite(self):
        s=SqliteStore(); s.add(Property(sqft=1500,id="a",city="Austin"))
        self.assertEqual(s.count(),1); self.assertEqual(len(s.list_by_city("Austin")),1)
        self.assertEqual(s.get("a").sqft,1500); s.delete("a"); self.assertEqual(s.count(),0); s.close()

class TestAPI(unittest.TestCase):
    def setUp(self): self.api=ValuationAPI()
    def test_health(self): self.assertEqual(self.api.handle("GET","/health")[0],200)
    def test_value(self):
        status,body=self.api.handle("POST","/value",{"sqft":1800,"rent_monthly":2600})
        self.assertEqual(status,200); self.assertGreater(body["reconciled_value"],0)
    def test_value_missing(self): self.assertEqual(self.api.handle("POST","/value",{})[0],400)
    def test_unknown_route(self): self.assertEqual(self.api.handle("GET","/nope")[0],404)
    def test_mortgage_route(self):
        s,b=self.api.handle("POST","/mortgage",{"principal":400000,"annual_rate":0.065,"years":30})
        self.assertEqual(s,200); self.assertGreater(b["monthly_payment"],2000)
    def test_rental_route(self):
        s,b=self.api.handle("POST","/rental",{"price":400000,"rent_monthly":2400}); self.assertEqual(s,200)
    def test_forecast_risk_market_tax_insurance(self):
        for path,payload in [("/forecast",{"value":100000,"years":5}),("/risk",{"flood_zone":True}),
            ("/market/stats",{"prices":[1,2,3]}),("/tax",{"assessed_value":400000,"tax_rate":0.01}),
            ("/insurance",{"home_value":400000})]:
            self.assertEqual(self.api.handle("POST",path,payload)[0],200,path)
    def test_create_property(self):
        s,b=self.api.handle("POST","/properties",{"sqft":1500,"id":"z1"}); self.assertEqual(s,201)
        self.assertEqual(self.api.handle("GET","/properties/count")[1]["count"],1)

class TestReportingCLI(unittest.TestCase):
    def test_markdown(self):
        p=Property(sqft=1800,rent_monthly=2600); md=to_markdown(p,ValuationEngine().value(p))
        self.assertIn("Reconciled value",md)
    def test_json_report(self):
        p=Property(sqft=1800); self.assertIn("valuation",to_json(p,ValuationEngine().value(p)))
    def test_portfolio_markdown(self):
        pf=Portfolio(); pf.add(Property(sqft=1000),300000)
        self.assertIn("Total value",portfolio_markdown(pf.summary()))
    def test_cli_demo(self):
        out=io.StringIO()
        with contextlib.redirect_stdout(out): self.assertEqual(main(["demo"]),0)
        self.assertIn("Reconciled",out.getvalue())
    def test_cli_mortgage(self):
        out=io.StringIO()
        with contextlib.redirect_stdout(out): main(["mortgage","--principal","300000"])
        self.assertIn("Monthly payment",out.getvalue())
    def test_cli_value_json(self):
        out=io.StringIO()
        with contextlib.redirect_stdout(out): main(["value","--json"])
        self.assertIn("reconciled_value",out.getvalue())
