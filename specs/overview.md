# Project Overview: Phase II - Todo Full-Stack Web Application

## 1. Objective
The primary objective of Phase II is to develop a secure, multi-user, full-stack todo list application. This system will be built from the ground up following a rigorous, spec-driven, and agent-driven development methodology.

## 2. Core Architecture
The project architecture is fixed and non-negotiable, ensuring a consistent and robust technology stack.

- **Frontend:** Next.js 16+ (App Router)
- **Backend:** FastAPI (Python) with SQLModel ORM
- **Database:** Neon Serverless PostgreSQL
- **Authentication:** Better Auth (JWT-based)

## 3. Key Principles
This project is governed by a strict constitution that emphasizes several key principles:

- **Spec-Driven Development:** All implementation work is derived directly from approved specifications. The `/specs` directory is the ultimate source of truth.
- **Agent-Driven Implementation:** Development is executed by specialized agents, each responsible for a specific domain (e.g., frontend, backend). Manual coding is forbidden.
- **Strict User Isolation:** Every piece of data, specifically each task, is owned by a single user. All database and API queries must be scoped to the authenticated user, enforced via JWT.

## 4. Specification Structure
This project follows the Spec-Kit Plus methodology. All detailed requirements are broken down into the following categories:

- `@specs/features/`: User-facing features and user stories.
- `@specs/api/`: API endpoint contracts and behavior.
- `@specs/database/`: Database schema, relationships, and constraints.
- `@specs/ui/`: UI components, layout, and user experience.
