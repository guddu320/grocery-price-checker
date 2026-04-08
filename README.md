# Grocery Price Checker

A web app that compares product prices across Amazon, Blinkit, Zepto, and Instamart.

## Stack
- Backend: Django + DRF + Celery
- Frontend: React + TypeScript + Bootstrap
- Data: PostgreSQL (SQLite fallback for local)

## Quick Start (local)
1. Create virtual env and install dependencies:
   - `python -m venv .venv`
   - `.venv\Scripts\python -m pip install -r backend/requirements.txt`
2. Run migrations:
   - `.venv\Scripts\python backend/manage.py migrate`
3. Start backend:
   - `.venv\Scripts\python backend/manage.py runserver`
4. Install frontend dependencies (requires Node):
   - `cd frontend && npm install && npm run dev`

## API
- `GET /api/health/`
- `GET /api/search/?query=<term>&location=<city_or_pincode>`

## Notes
- Set `USE_MOCK_CONNECTORS=1` for safe local development.
- Real connectors are scaffolded per source and can be extended with API/browser automation adapters.
