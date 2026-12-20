"""Property tax estimation."""
def annual_property_tax(assessed_value, tax_rate, exemption=0.0):
    return max(0.0, assessed_value-exemption)*tax_rate
def effective_tax_rate(tax_paid, market_value):
    return tax_paid/market_value if market_value else 0.0
def tax_with_cap(previous_tax, assessed_value, tax_rate, cap_rate=0.10):
    uncapped=assessed_value*tax_rate
    return min(uncapped, previous_tax*(1+cap_rate)) if previous_tax else uncapped
