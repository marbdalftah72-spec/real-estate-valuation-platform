# Architecture

Modules are layered: models/validation/config at the core; three valuation engines, mortgage, rental, market, location, risk, forecast, taxes and insurance as pure-function subsystems; engine reconciles approaches; portfolio/reporting/persistence compose results; api and cli are thin interfaces over the same core. No third-party dependencies.
