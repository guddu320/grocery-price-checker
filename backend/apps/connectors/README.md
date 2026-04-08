# Connectors

Each connector must return `ConnectorResult` with:
- `status`: `ok`, `partial`, or `failed`
- `offers`: normalized `ConnectorOffer` records
- `message`: optional source status details

## Zero-cost implementation notes
- Amazon uses official credential-gated path and returns explicit status when credentials are missing.
- Blinkit, Zepto, and Instamart use best-effort HTML extraction with retries/timeouts.
- Do not introduce paid proxies or paid APIs.
