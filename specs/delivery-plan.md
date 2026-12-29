# Delivery Plan

## Execution Model

We will work in small vertical slices. Each slice should end with:

- code changes
- local verification steps
- updated specs if scope changed

## Milestone 1: Foundation Audit And Cleanup

Status: Completed

Tasks:

- Identify canonical runtime entrypoint
- Identify canonical config module
- Audit duplicate or placeholder files
- Fix startup wiring for Mongo and Redis
- Add health endpoints
- Align `.env`, Docker, and local runtime behavior

Definition of Done:

- App starts locally
- Mongo works from Docker
- Redis works from Docker
- Docs endpoint loads
- Health endpoints return success when dependencies are ready

## Milestone 2: Auth Baseline

Status: In Progress

Tasks:

- Review current auth router and service behavior
- Add request and response schemas
- Add register, login, current-user, and logout flow
- Use Redis-backed token blacklist for logout
- Add route protection dependencies

Definition of Done:

- Login returns valid JWT
- Protected route works with token
- Logout revokes token
- Revoked token is rejected

Progress Notes:

- Register flow works
- Login flow works
- `GET /auth/me` works with a valid token
- Structured auth schemas have been added
- Logout endpoint has been added with Redis-backed token blacklist
- Remaining work is runtime verification of logout and revoked-token rejection

## Milestone 3: First Real Domain Module

Status: Pending

Recommended first module:

- Students

Tasks:

- Define student document
- Define student CRUD endpoints
- Add list filtering and pagination basics
- Add cache strategy for read-heavy endpoints

Definition of Done:

- CRUD flow works end-to-end
- Data persisted in Mongo
- Cache used safely for read path

## Milestone 4: Roles And Permissions

Status: Pending

Tasks:

- Define roles and permission strategy
- Attach role data to users
- Add dependency-based authorization checks
- Cache permission lookups in Redis

## Milestone 5: Core Academic Operations

Status: Pending

Tasks:

- Staff
- Classes
- Attendance
- Basic task tracking

## Working Backlog

### Immediate

- Verify logout blacklist behavior end-to-end
- Add auth-focused local test coverage
- Decide whether to keep or replace the demo `items` module

### Soon

- Harden auth flows
- Add schemas package
- Add structured logging setup
- Add tests for startup and auth

### Later

- Notifications
- Scheduler
- WebSockets
- Finance modules
- File storage

## Notes

The two shared project docs are valuable as product direction, but they should guide phased delivery rather than be treated as already-implemented architecture.
