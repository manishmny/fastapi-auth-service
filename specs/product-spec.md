# Product Spec

## Project Name

Linxed Core Backend

## Product Summary

Linxed Core Backend is a FastAPI-based backend for an education management platform. It is intended to support staff, teachers, admins, parents, and operational teams with APIs for authentication, student lifecycle management, class operations, communication, and finance workflows.

## Current Scope Baseline

The current codebase does not yet implement the full platform described in the project docs. Today, the repository is closer to a backend starter with:

- FastAPI application bootstrap
- MongoDB document models
- Basic JWT authentication utilities
- Example item routes
- Early Redis integration files
- Docker setup for infrastructure

This spec treats the current repo as Phase 0 and uses that as the starting point for delivery.

## Target Users

- Platform administrators
- Centre managers
- Teachers
- Front desk and operations staff
- Parents and family mobile clients

## Primary Product Goals

- Provide a reliable backend API for education operations.
- Support secure authentication and role-aware access.
- Centralize student, class, staff, and financial data.
- Enable near real-time product features through Redis and WebSocket-ready patterns.
- Support local development and reproducible deployment.

## Non-Goals For The Current Phase

- Full multi-tenant production architecture
- Complete mobile API surface
- Advanced reporting and analytics
- AI integrations
- Payment gateway integrations
- Full messaging and notification platform

## Phase Model

### Phase 0: Foundation Stabilization

Goal: make the current backend consistent, runnable, and structured for growth.

Includes:

- Normalize app entrypoints and config
- Clean up duplicated and placeholder files
- Stabilize MongoDB and Redis connectivity
- Confirm local + Docker development workflow
- Keep auth and example resource flow working
- Establish spec-first delivery process

### Phase 1: Core Identity And Platform Base

Goal: build the minimum production-shaped backend slice.

Includes:

- User model hardening
- Register/login/me/logout flows
- JWT lifecycle and token revocation with Redis
- Role model and permission basics
- Health checks and app observability basics

### Phase 2: Academic Core

Goal: support core education workflows.

Includes:

- Students
- Staff
- Classes
- Attendance
- Basic dashboard counts and filtered queries

### Phase 3: Operational Modules

Includes:

- Tasks
- Notifications
- Schedule caching
- Simple reminders
- Audit-friendly service boundaries

### Phase 4: Business Expansion

Includes:

- Payments and invoices
- Messaging
- File storage
- Reports
- External integrations

## Functional Requirements For Phase 0

- The app must start successfully in local development.
- MongoDB must be connectable through Docker.
- Redis must be connectable through Docker.
- The FastAPI app must expose working docs and health-style verification endpoints.
- Configuration must come from a single consistent settings module.
- Auth helpers must use one canonical config import path.
- Redis should support token blacklist and simple cache helpers.

## Success Criteria

- New developers can run infra and app locally with minimal setup friction.
- The codebase has one clear app bootstrap path.
- The codebase has one clear config path.
- Phase 1 features can be added without reworking foundation files again.

## Open Questions

- Will Python 3.8 continue to be supported locally, or should the repo standardize on Python 3.11+ or 3.12?
- Should Redis be optional in development or required for startup?
- Should items remain as demo resources or be replaced by real business modules immediately?
- What is the first real domain module after auth: students, staff, or classes?
