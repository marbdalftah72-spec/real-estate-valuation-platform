"""Configuration with validated defaults."""
from dataclasses import dataclass, field
from .exceptions import ConfigurationError

@dataclass
class ValuationConfig:
    default_cap_rate: float = 0.055
    discount_rate: float = 0.08
    vacancy_rate: float = 0.05
    management_rate: float = 0.08
    maintenance_rate: float = 0.01
    appreciation_rate: float = 0.03
    rent_growth_rate: float = 0.025
    price_per_sqft_by_city: dict = field(default_factory=lambda: {
        "Austin": 285.0, "Denver": 320.0, "Seattle": 450.0,
        "Chicago": 240.0, "Miami": 380.0, "Phoenix": 260.0,
        "default": 250.0})
    weights: dict = field(default_factory=lambda: {
        "comparative": 0.5, "income": 0.3, "cost": 0.2})
    def __post_init__(self):
        for name in ("default_cap_rate","discount_rate","vacancy_rate"):
            v = getattr(self, name)
            if not (0 <= v < 1): raise ConfigurationError(f"{name} out of range")
        if abs(sum(self.weights.values()) - 1.0) > 1e-6:
            raise ConfigurationError("weights must sum to 1")
    def price_per_sqft(self, city):
        return self.price_per_sqft_by_city.get(city, self.price_per_sqft_by_city["default"])
