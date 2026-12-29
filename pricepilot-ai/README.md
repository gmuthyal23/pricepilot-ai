# PricePilot AI starter

FastAPI + PostgreSQL starter for an e-commerce competitor price intelligence SaaS.

## Run locally
1. Copy `.env.example` to `.env`.
2. Run `docker compose up --build`.
3. Open http://localhost:8000/docs.

The scraper currently defaults to a mock provider. The Thordata adapter is intentionally a placeholder: implement it against the exact current API contract in your Thordata account documentation. Do not guess endpoints or response fields.

Before production: implement real authentication, tenant membership checks, PostgreSQL row-level security, Alembic migrations, rate limits, job retries/idempotency, billing webhooks, audit logs, retention controls and monitoring. Respect target-site terms and technical restrictions.
