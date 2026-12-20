# API Reference

ValuationAPI.handle(method, path, payload) returns (status, body). Routes: GET /health, POST /value, /mortgage, /rental, /forecast, /risk, /market/stats, /tax, /insurance, /properties, GET /properties/count. Errors return 400 for validation and 404 for unknown routes.
