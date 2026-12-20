"""Input validation."""
from .exceptions import ValidationError
from .models import PROPERTY_TYPES
import datetime, re

def validate_property(p):
    errors = []
    if p.sqft <= 0: errors.append("sqft must be positive")
    if p.sqft > 200000: errors.append("sqft implausibly large")
    if p.bedrooms < 0 or p.bedrooms > 50: errors.append("bedrooms out of range")
    if p.bathrooms < 0 or p.bathrooms > 50: errors.append("bathrooms out of range")
    if not (1600 <= p.year_built <= datetime.date.today().year + 2):
        errors.append("year_built out of range")
    if not (1 <= p.condition <= 10): errors.append("condition must be 1..10")
    if p.property_type not in PROPERTY_TYPES: errors.append("unknown property_type")
    if not (-90 <= p.latitude <= 90): errors.append("latitude out of range")
    if not (-180 <= p.longitude <= 180): errors.append("longitude out of range")
    if p.sale_price < 0 or p.rent_monthly < 0 or p.hoa_monthly < 0:
        errors.append("money fields cannot be negative")
    if p.postal_code and not re.fullmatch(r"\d{5}(-\d{4})?", str(p.postal_code)):
        errors.append("postal_code format invalid")
    if errors: raise ValidationError("; ".join(errors))
    return True

def validate_rate(rate, name="rate"):
    if not (0 <= rate < 1): raise ValidationError(f"{name} must be in [0,1)")
    return True

def validate_positive(value, name):
    if value <= 0: raise ValidationError(f"{name} must be positive")
    return True

def validate_payload(payload, required):
    if not isinstance(payload, dict): raise ValidationError("payload must be an object")
    missing = [k for k in required if k not in payload]
    if missing: raise ValidationError(f"missing fields: {', '.join(missing)}")
    return True
