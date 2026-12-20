import unittest
from real_estate_valuation import market, location, risk
from real_estate_valuation.utils import *

class TestUtils(unittest.TestCase):
    def test_median_mean(self): self.assertEqual(median([1,3,2]),2); self.assertEqual(mean([2,4]),3)
    def test_percentile(self): self.assertAlmostEqual(percentile([0,100],25),25)
    def test_clamp(self): self.assertEqual(clamp(5,0,3),3)
    def test_weighted(self): self.assertAlmostEqual(weighted_average([10,20],[1,3]),17.5)
    def test_cagr(self): self.assertAlmostEqual(cagr(100,121,2),0.1,delta=1e-9)
    def test_regression(self):
        slope,_,r2=linear_regression([1,2,3],[2,4,6]); self.assertAlmostEqual(slope,2); self.assertAlmostEqual(r2,1)
    def test_haversine_same(self): self.assertAlmostEqual(haversine_km(30,-97,30,-97),0,delta=1e-9)
    def test_haversine_known(self): self.assertTrue(1100<haversine_km(30.27,-97.74,39.74,-104.99)<1400)
    def test_format(self): self.assertEqual(format_currency(1234.5),"$1,234.50"); self.assertEqual(format_percent(0.055),"5.50%")

class TestMarket(unittest.TestCase):
    def setUp(self): self.s=market.MarketSeries("Austin",[(2020,400000),(2022,484000),(2024,520000)])
    def test_latest(self): self.assertEqual(self.s.latest(),520000)
    def test_cagr(self): self.assertGreater(self.s.growth_cagr(),0)
    def test_trend(self): self.assertGreater(self.s.trend()["slope_per_year"],0)
    def test_forecast(self): self.assertGreater(self.s.forecast(2030),520000)
    def test_index(self): self.assertEqual(self.s.index()[0][1],100)
    def test_stats(self):
        st=market.market_stats([100,200,300]); self.assertEqual(st["median"],200); self.assertEqual(st["count"],3)
    def test_stats_empty(self): self.assertEqual(market.market_stats([])["count"],0)
    def test_supply_and_condition(self):
        self.assertEqual(market.months_of_supply(600,100),6); self.assertEqual(market.market_condition(3),"seller")
        self.assertEqual(market.market_condition(9),"buyer")

class TestLocationRisk(unittest.TestCase):
    def test_amenity_close_better(self): self.assertGreater(location.amenity_score([0.2,0.5]),location.amenity_score([5,8]))
    def test_location_score(self): self.assertAlmostEqual(location.location_score(100,100,100,100,100),100)
    def test_walkability(self): self.assertEqual(location.walkability_band(90),"excellent")
    def test_nearest(self):
        n=location.nearest(30,-97,[{"name":"a","lat":31,"lon":-97},{"name":"b","lat":30.1,"lon":-97}])
        self.assertEqual(n["name"],"b")
    def test_risk_flood_higher(self): self.assertGreater(risk.risk_score(flood_zone=True),risk.risk_score())
    def test_risk_band(self): self.assertEqual(risk.risk_band(10),"low"); self.assertEqual(risk.risk_band(90),"severe")
    def test_sensitivity(self): self.assertEqual(risk.sensitivity(100,{"down":-0.1})["down"],90)
