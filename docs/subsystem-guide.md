# Subsystem Guide

Each subsystem is a small, independently testable module.

## models

Property, ComparableSale, ValuationResult dataclasses.

- Pure standard library.
- Deterministic outputs for identical inputs.
- Raises typed validation errors on invalid input where applicable.

## validation

Field, range, format and payload validation.

- Pure standard library.
- Deterministic outputs for identical inputs.
- Raises typed validation errors on invalid input where applicable.

## config

Cap/discount/vacancy rates, city baselines, reconciliation weights.

- Pure standard library.
- Deterministic outputs for identical inputs.
- Raises typed validation errors on invalid input where applicable.

## valuation_comparative

Adjusted comparable sales, distance/recency weighting.

- Pure standard library.
- Deterministic outputs for identical inputs.
- Raises typed validation errors on invalid input where applicable.

## valuation_income

NOI, cap-rate value, GRM, 10-year DCF with terminal value.

- Pure standard library.
- Deterministic outputs for identical inputs.
- Raises typed validation errors on invalid input where applicable.

## valuation_cost

Land value, replacement cost, age/condition depreciation.

- Pure standard library.
- Deterministic outputs for identical inputs.
- Raises typed validation errors on invalid input where applicable.

## engine

Reconciled value, confidence, low/high range, notes.

- Pure standard library.
- Deterministic outputs for identical inputs.
- Raises typed validation errors on invalid input where applicable.

## mortgage

Payment, amortization, affordability, refinance break-even, equity.

- Pure standard library.
- Deterministic outputs for identical inputs.
- Raises typed validation errors on invalid input where applicable.

## rental

Yield, cashflow, cash-on-cash, break-even occupancy, IRR.

- Pure standard library.
- Deterministic outputs for identical inputs.
- Raises typed validation errors on invalid input where applicable.

## market

Series CAGR, trend regression, index, stats, months of supply.

- Pure standard library.
- Deterministic outputs for identical inputs.
- Raises typed validation errors on invalid input where applicable.

## location

Haversine distance, amenity and weighted location scores.

- Pure standard library.
- Deterministic outputs for identical inputs.
- Raises typed validation errors on invalid input where applicable.

## risk

Composite risk score, bands, sensitivity, value-at-risk.

- Pure standard library.
- Deterministic outputs for identical inputs.
- Raises typed validation errors on invalid input where applicable.

## portfolio

Allocation, HHI diversification, weighted yield, summary.

- Pure standard library.
- Deterministic outputs for identical inputs.
- Raises typed validation errors on invalid input where applicable.

## forecast

Value/rent projections, scenarios, years-to-double.

- Pure standard library.
- Deterministic outputs for identical inputs.
- Raises typed validation errors on invalid input where applicable.

## taxes

Assessed tax, exemptions, assessment caps.

- Pure standard library.
- Deterministic outputs for identical inputs.
- Raises typed validation errors on invalid input where applicable.

## insurance

Premium estimation with flood/age/condition factors.

- Pure standard library.
- Deterministic outputs for identical inputs.
- Raises typed validation errors on invalid input where applicable.

## reporting

Markdown, text and JSON valuation and portfolio reports.

- Pure standard library.
- Deterministic outputs for identical inputs.
- Raises typed validation errors on invalid input where applicable.

## persistence

JSON file store and SQLite store with CRUD.

- Pure standard library.
- Deterministic outputs for identical inputs.
- Raises typed validation errors on invalid input where applicable.

## api

Method/path dispatcher returning status and body.

- Pure standard library.
- Deterministic outputs for identical inputs.
- Raises typed validation errors on invalid input where applicable.

## cli

demo, value, mortgage and rental commands.

- Pure standard library.
- Deterministic outputs for identical inputs.
- Raises typed validation errors on invalid input where applicable.

## utils

Statistics, regression, currency formatting, haversine.

- Pure standard library.
- Deterministic outputs for identical inputs.
- Raises typed validation errors on invalid input where applicable.

## exceptions

Typed domain errors.

- Pure standard library.
- Deterministic outputs for identical inputs.
- Raises typed validation errors on invalid input where applicable.

## Workflows

1. Build a Property.
2. Optionally supply comparable sales.
3. Run ValuationEngine for a reconciled value.
4. Layer mortgage/rental/risk analysis.
5. Persist with JsonStore or SqliteStore.
6. Render a report or serve via ValuationAPI.
