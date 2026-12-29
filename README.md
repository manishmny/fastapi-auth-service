# FastAPI Auth & Items Service

A Python FastAPI backend with JWT authentication, MongoDB (Beanie / Motor), Redis caching, Docker Compose setup, and modular routers, schemas, and services.

## Structure

- `app/main.py`, `app/server.py` — application entrypoints
- `app/routers/` — auth, health, and items endpoints
- `app/services/` — authentication and Redis cache services
- `app/core/`, `app/config.py` — MongoDB, Redis, and settings
- `app/models/`, `app/schemas/` — data models and request/response schemas
- `specs/` — product, architecture, and delivery specs

## Getting Started

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env   # set MongoDB, Redis, and JWT values
uvicorn app.main:app --reload
```

Or with Docker:

```bash
docker compose up --build
```

Interactive API docs are available at `/docs`.

> Keep `.env` out of version control; `venv/`, `__pycache__/`, and `.env` are ignored.
