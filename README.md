# Real Estate Valuation Platform

A runnable, Python-standard-library-only platform for residential and
small commercial real estate valuation, mortgage analysis, rental economics,
market analytics, location scoring, risk assessment, portfolio reporting,
forecasting, tax and insurance estimation, persistence, and API-style access.

## Highlights
- Three valuation approaches: sales comparison, income capitalization / DCF,
  and cost approach, plus a reconciled blended value with confidence scoring.
- Mortgage amortization, affordability, refinance break-even.
- Rental yield, cash flow, cash-on-cash, break-even occupancy.
- Market indices, median / percentile statistics, CAGR and trend fitting.
- Haversine distance, amenity / transit / school location scoring.
- Risk scoring, sensitivity analysis, portfolio diversification (HHI).
- JSON and SQLite persistence, Markdown / text / JSON reporting.
- CLI (`python -m real_estate_valuation.cli ...`) and an API-like dispatcher
  (`ValuationAPI.handle(method, path, payload)`) with no web framework needed.
- 50+ unit tests, all standard library (`unittest`).

## Quick start
```bash
cd project36-real-estate-valuation-platform
python -m real_estate_valuation.cli demo
python -m real_estate_valuation.cli value --sqft 1800 --bedrooms 3 --bathrooms 2 --year-built 2005 --city Austin
python -m real_estate_valuation.cli mortgage --principal 400000 --rate 0.065 --years 30
python -m real_estate_valuation.cli rental --price 450000 --rent 2600 --expenses 700
python -m unittest discover -s tests -v
```

## Python API
```python
from real_estate_valuation import Property, ValuationAPI
api = ValuationAPI()
status, body = api.handle("POST", "/value", {"sqft": 1800, "bedrooms": 3,
    "bathrooms": 2, "year_built": 2005, "city": "Austin", "rent_monthly": 2600})
print(status, body["reconciled_value"])
```

## Layout
- `real_estate_valuation/` - 20+ modules (models, validation, three valuation
  engines, mortgage, rental, market, location, risk, portfolio, reporting,
  persistence, taxes, insurance, forecast, config, api, cli, utils).
- `tests/` - unit tests for every subsystem.
- `docs/` - architecture, valuation methods, API reference, CLI guide.
- `examples/` - runnable example script.

## Author

Ammar, AI Engineer.

## License
MIT - see `LICENSE`.


---

## 🖼️ Project Snapshot

![Real Estate Valuation Platform cover](https://capsule-render.vercel.app/api?type=waving&color=0:0f2027,50:203a43,100:2c5364&height=160&section=header&text=Real%20Estate%20Valuation&fontSize=38&fontColor=ffffff&animation=fadeIn)

![Real Estate Valuation Platform repository card](https://github-readme-stats.vercel.app/api/pin/?username=marbdalftah72-spec&repo=real-estate-valuation-platform&theme=tokyonight&hide_border=true)

[🌐 Portfolio](https://marbdalftah72-spec.github.io/portfolio/) · [💼 LinkedIn](https://www.linkedin.com/in/ammar-abdelfttah-4279b0325/) · [🐙 GitHub Profile](https://github.com/marbdalftah72-spec)
