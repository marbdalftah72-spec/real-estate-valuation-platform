"""Domain exceptions."""
class ValuationError(Exception):
    """Base error."""
class ValidationError(ValuationError, ValueError):
    """Invalid input data."""
class NotFoundError(ValuationError, KeyError):
    """Requested record does not exist."""
class ConfigurationError(ValuationError):
    """Invalid configuration."""
