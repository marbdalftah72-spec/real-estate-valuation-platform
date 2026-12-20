"""Core domain models."""
from dataclasses import dataclass, field, asdict
import datetime

PROPERTY_TYPES = {"single_family","condo","townhouse","duplex","multi_family","commercial","land"}

@dataclass
class Property:
    sqft: float
    bedrooms: int = 3
    bathrooms: float = 2.0
    year_built: int = 2000
    city: str = "Austin"
    state: str = "TX"
    address: str = "100 Main Street"
    postal_code: str = "73301"
    property_type: str = "single_family"
    lot_sqft: float = 6000.0
    condition: float = 7.0          # 1..10
    latitude: float = 30.2672
    longitude: float = -97.7431
    sale_price: float = 0.0
    rent_monthly: float = 0.0
    hoa_monthly: float = 0.0
    tax_rate: float = 0.011
    id: str = ""
    def __post_init__(self):
        if not self.id:
            self.id = f"{self.city.lower()}-{int(self.sqft)}-{self.year_built}"
    @property
    def age(self): return max(0, datetime.date.today().year - self.year_built)
    @property
    def price_per_sqft(self):
        return self.sale_price / self.sqft if self.sqft and self.sale_price else 0.0
    @property
    def gross_annual_rent(self): return self.rent_monthly * 12
    def to_dict(self): return asdict(self)
    @classmethod
    def from_dict(cls, d):
        allowed = {f for f in cls.__dataclass_fields__}
        return cls(**{k: v for k, v in d.items() if k in allowed})

@dataclass
class ComparableSale:
    sale_price: float
    sqft: float
    bedrooms: int = 3
    bathrooms: float = 2.0
    year_built: int = 2000
    condition: float = 7.0
    distance_km: float = 1.0
    months_ago: float = 1.0
    city: str = "Austin"
    @property
    def price_per_sqft(self): return self.sale_price / self.sqft if self.sqft else 0.0

@dataclass
class ValuationResult:
    property_id: str
    comparative_value: float = 0.0
    income_value: float = 0.0
    cost_value: float = 0.0
    reconciled_value: float = 0.0
    confidence: float = 0.0
    low_estimate: float = 0.0
    high_estimate: float = 0.0
    notes: list = field(default_factory=list)
    def to_dict(self): return asdict(self)
