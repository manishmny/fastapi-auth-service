# Specs Workspace

This directory is the source of truth for planning this project before and during implementation.

We will use it in this order:

1. `product-spec.md`
   Defines the project scope, users, goals, non-goals, and release slices.
2. `architecture-spec.md`
   Defines the backend structure, runtime decisions, infra dependencies, and technical constraints.
3. `delivery-plan.md`
   Breaks the work into phases, milestones, tasks, and readiness criteria.

## Working Rules

- Update specs before major code changes.
- Keep requirements and implementation aligned.
- Prefer small milestones that can be tested end-to-end.
- Record scope changes in the relevant spec instead of relying on chat history.

## Current Project Reality

The shared docs describe a large education management backend, but the current repository is still an early-stage backend foundation with:

- FastAPI app bootstrap
- MongoDB integration
- Basic auth and item routes
- Initial Redis-related files
- Docker-based local infrastructure

That means our first goal is not to build the entire platform at once. Our first goal is to turn this repo into a stable backend foundation that can support the larger product in phases.
