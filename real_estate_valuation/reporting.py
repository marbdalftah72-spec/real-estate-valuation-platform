"""Report generation in text, Markdown and JSON-ready dicts."""
import json
from .utils import format_currency, format_percent

def valuation_report(prop, result):
    return {"property":prop.to_dict(),"valuation":result.to_dict(),
            "price_per_sqft": (result.reconciled_value/prop.sqft if prop.sqft else 0)}

def to_markdown(prop, result):
    lines=[f"# Valuation Report - {prop.address}, {prop.city} {prop.state}","",
      f"- Type: {prop.property_type}",f"- Living area: {prop.sqft:,.0f} sqft",
      f"- Bedrooms/Bathrooms: {prop.bedrooms}/{prop.bathrooms}",
      f"- Year built: {prop.year_built} (age {prop.age})","",
      "## Approaches",
      f"- Comparative: {format_currency(result.comparative_value)}",
      f"- Income: {format_currency(result.income_value)}",
      f"- Cost: {format_currency(result.cost_value)}","",
      f"## Reconciled value: {format_currency(result.reconciled_value)}",
      f"Range: {format_currency(result.low_estimate)} - {format_currency(result.high_estimate)}",
      f"Confidence: {format_percent(result.confidence)}"]
    if result.notes:
        lines+=["","## Notes"]+[f"- {n}" for n in result.notes]
    return "\n".join(lines)+"\n"

def to_text(prop, result):
    return to_markdown(prop,result).replace("# ","").replace("## ","")

def to_json(prop, result, indent=2):
    return json.dumps(valuation_report(prop,result), indent=indent, sort_keys=True)

def portfolio_markdown(summary):
    lines=[f"# Portfolio: {summary['name']}","",
      f"- Properties: {summary['count']}",
      f"- Total value: {format_currency(summary['total_value'])}",
      f"- Gross yield: {format_percent(summary['gross_yield'])}",
      f"- Diversification score: {summary['diversification']}"]
    return "\n".join(lines)+"\n"
