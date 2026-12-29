# Architecture Spec

## Overview

This project should evolve into a layered FastAPI backend with clear boundaries between:

- app bootstrap
- configuration
- infrastructure clients
- models
- routers
- services

## Desired High-Level Structure

```text
app/
  main.py                 # canonical FastAPI entrypoint
  core/
    config.py             # canonical settings
    mongo.py              # Mongo connection management
    redis.py              # Redis connection management
    security.py           # auth helpers and JWT functions
  models/
    *.py                  # Beanie documents
  schemas/
    *.py                  # request/response models
  routers/
    *.py                  # route modules
  services/
    *.py                  # business logic and cache services
```

## Current Architectural Gaps

- There are two config paths: `app/config.py` and `app/core/config.py`.
- Some files in `app/core/` and `app/server.py` are instruction notes, not executable project code.
- Mongo connection code and app startup code are not yet unified around a single canonical structure.
- Redis integration exists, but it is not yet confirmed as part of the active app startup path.

## Required Technical Decisions

### 1. Canonical Entrypoint

Use `app/main.py` as the only supported FastAPI entrypoint.

### 2. Canonical Settings Module

Move to one settings module only.

Preferred target:

- `app/core/config.py`

Then all imports should reference that module consistently.

### 3. Infrastructure Ownership

- Mongo client lifecycle belongs in a core infrastructure module.
- Redis client lifecycle belongs in a core infrastructure module.
- App startup should initialize both through a single lifespan function.

### 4. Redis Responsibilities

Redis is introduced for:

- token blacklist
- short-lived cache
- simple rate limiting
- future scheduler deduplication

Redis should not become a replacement for source-of-truth domain data.

### 5. Container Strategy

Supported development modes:

- app local + Mongo/Redis in Docker
- full stack in Docker

The code should not depend on Docker-only hostnames when the app runs locally.

## Environment Variables

Minimum required environment configuration:

- `MONGO_URL`
- `MONGO_DB`
- `SECRET_KEY`
- `ALGORITHM`
- `ACCESS_TOKEN_EXPIRE_MINUTES`
- `REDIS_URL`
- `REDIS_PASSWORD`

## Initial Endpoints To Preserve Or Add

- auth routes
- item routes or a replacement example resource
- `/health`
- `/health/redis`
- `/health/mongo`

## Quality Requirements

- Async-safe client lifecycle
- Clear startup and shutdown behavior
- No placeholder files committed as active runtime modules
- Local development instructions must match the actual code
- Dependency versions must work in both local and Docker-supported Python versions

## Near-Term Refactor Sequence

1. Choose the canonical config module.
2. Unify imports to the canonical module.
3. Replace note-style files with real runtime modules or remove them.
4. Wire Mongo and Redis into one lifespan path.
5. Add health endpoints.
6. Verify local and Docker startup paths.
