# Implementation Plan: Todo CRUD Operations

**Branch**: `002-todo-crud` | **Date**: 2026-01-19 | **Spec**: [specs/002-todo-crud/spec.md](./spec.md)
**Input**: Feature specification from `/specs/002-todo-crud/spec.md`

**Note**: This template is filled in by the `/sp.plan` command. See `.specify/templates/commands/plan.md` for the execution workflow.

## Summary

Implement authenticated todo management system with full CRUD operations (Create, Read, Update, Delete) and completion status toggling. The solution will leverage JWT-based authentication from Spec 1, use SQLModel with Neon PostgreSQL for data persistence, and provide a Next.js frontend with App Router for user interactions. All operations will enforce strict user ownership with proper authorization checks.

## Technical Context

**Language/Version**: Python 3.11 (FastAPI backend), JavaScript/TypeScript (Next.js 16+ frontend)
**Primary Dependencies**: FastAPI, SQLModel, Neon PostgreSQL (serverless), Next.js App Router, JWT authentication from Spec 1
**Storage**: Neon PostgreSQL Serverless database with SQLModel ORM
**Testing**: pytest (backend), Jest/Vitest (frontend)
**Target Platform**: Web application (browser-based)
**Project Type**: Web (frontend + backend)
**Performance Goals**: <2 second response time for all CRUD operations, <3 second todo creation time
**Constraints**: JWT tokens must be verified using shared secret from Spec 1, no business logic in frontend, strict user ownership enforcement, stateless backend
**Scale/Scope**: Multi-user system supporting concurrent users with individual todo isolation

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

**Test-First Principle**: All CRUD operations must have corresponding tests before implementation
- Todo creation endpoint must have unit tests
- Todo retrieval with proper authorization must have integration tests
- Update and delete operations must have proper access control tests
- Cross-user access prevention must be validated through automated tests

**Integration Testing**: Focus areas requiring integration tests
- End-to-end todo flow (create → read → update → delete)
- JWT token verification between frontend and backend
- User data isolation validation across multiple users

**Security Requirements**:
- No plaintext secrets in codebase (enforced through environment variables from Spec 1)
- JWT tokens must be properly validated using shared secret
- Proper error handling without information leakage
- Strict user ownership enforcement to prevent data access violations

**Post-Design Re-check**:
- ✓ Authentication endpoints designed with testability in mind
- ✓ JWT middleware architecture supports comprehensive testing
- ✓ Security requirements properly incorporated into design
- ✓ Integration testing approach validated through API contracts
- ✓ Data isolation properly enforced through ownership checks

## Project Structure

### Documentation (this feature)

```text
specs/002-todo-crud/
├── plan.md              # This file (/sp.plan command output)
├── research.md          # Phase 0 output (/sp.plan command)
├── data-model.md        # Phase 1 output (/sp.plan command)
├── quickstart.md        # Phase 1 output (/sp.plan command)
├── contracts/           # Phase 1 output (/sp.plan command)
└── tasks.md             # Phase 2 output (/sp.tasks command - NOT created by /sp.plan)
```

### Source Code (repository root)

```text
backend/
├── src/
│   ├── models/
│   │   └── todo.py           # Todo model using SQLModel
│   ├── schemas/
│   │   └── todo.py           # Pydantic schemas for API validation
│   ├── api/
│   │   └── v1/
│   │       └── todo.py       # Todo CRUD endpoints
│   ├── database/
│   │   └── session.py        # Database session management
│   └── core/
│       └── security.py       # JWT verification utilities
└── tests/
    ├── todo/
    │   ├── test_todo_crud.py
    │   └── test_todo_auth.py
    └── conftest.py

frontend/
├── src/
│   ├── components/
│   │   └── todo/             # Todo-specific UI components
│   ├── app/
│   │   ├── todos/            # Todo list page
│   │   ├── todos/add/        # Add todo page
│   │   └── todos/edit/[id]/  # Edit todo page
│   └── services/
│       └── todo-api.js       # Todo API service
└── tests/
    ├── todo/
    │   └── todo-flow.test.js
    └── __mocks__/
```

**Structure Decision**: Selected web application structure with separate frontend (Next.js) and backend (FastAPI) components to handle the todo management functionality with proper separation of concerns between UI and business logic.

## Complexity Tracking

> **Fill ONLY if Constitution Check has violations that must be justified**

| Violation | Why Needed | Simpler Alternative Rejected Because |
|-----------|------------|-------------------------------------|
| [e.g., 4th project] | [current need] | [why 3 projects insufficient] |
| [e.g., Repository pattern] | [specific problem] | [why direct DB access insufficient] |
