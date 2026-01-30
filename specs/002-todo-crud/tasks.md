# Tasks: Todo CRUD Operations

**Feature**: Todo CRUD Operations
**Branch**: 002-todo-crud
**Generated**: 2026-01-19
**Input**: Feature specification from `/specs/002-todo-crud/spec.md`

## Implementation Strategy

**MVP Scope**: Implement User Story 1 (Create New Todo) with basic authenticated CRUD functionality, allowing users to create and view their own todos.

**Incremental Delivery**:
- Phase 1: Project setup and foundational components
- Phase 2: Core database and authentication infrastructure
- Phase 3: User Story 1 - Create New Todo
- Phase 4: User Story 2 - View Owned Todos
- Phase 5: User Story 3 - Update Todo Details
- Phase 6: User Story 4 - Delete Todo
- Phase 7: User Story 5 - Toggle Todo Completion Status
- Final Phase: Polish and cross-cutting concerns

## Dependencies

- User Story 2 (P1) depends on User Story 1 (P1) for basic todo creation
- User Stories 3-5 (P2) depend on User Stories 1-2 (P1) for basic functionality
- All user stories depend on foundational authentication from Spec 1

## Parallel Execution Opportunities

- Backend API endpoints can be developed in parallel after foundational models are established
- Frontend components can be developed in parallel with backend API implementation
- Unit tests can be written in parallel with implementation

---

## Phase 1: Setup

**Goal**: Initialize project structure and configure development environment

**Tasks**:
- [X] T001 Create backend directory structure: backend/src/{models,schemas,api/v1,database,core}
- [X] T002 Create frontend directory structure: frontend/src/{components,todo,app/todos,services}
- [X] T003 Initialize backend requirements.txt with FastAPI, SQLModel, Neon PostgreSQL dependencies
- [X] T004 Initialize frontend package.json with Next.js, axios dependencies for todo functionality
- [X] T005 Create environment configuration files for backend with database and JWT settings

---

## Phase 2: Foundation

**Goal**: Establish core database models and authentication infrastructure

**Tasks**:
- [X] T006 [P] Create Todo model in backend/src/models/todo.py based on data model
- [X] T007 [P] Create Todo schemas in backend/src/schemas/todo.py (Create, Read, Update)
- [X] T008 [P] Set up database session management in backend/src/database/session.py
- [X] T009 [P] Create JWT verification utilities in backend/src/core/security.py
- [X] T010 [P] Create database connection and initialization in backend/src/database/init.py
- [X] T011 Create base API router in backend/src/api/v1/__init__.py
- [X] T012 Set up environment variables validation in backend

---

## Phase 3: User Story 1 - Create New Todo (Priority: P1)

**Goal**: Enable authenticated users to create new todo items associated with their account

**Independent Test Criteria**: Can create a new todo item and verify it is saved correctly and accessible only to the owner

**Tasks**:
- [X] T013 [P] [US1] Create todo creation endpoint in backend/src/api/v1/todos.py
- [X] T014 [P] [US1] Implement todo creation logic with JWT user extraction
- [X] T015 [P] [US1] Add validation for required fields (title) in creation
- [X] T016 [US1] Create add todo page in frontend/src/app/todos/add/page.jsx
- [X] T017 [US1] Create add todo form component in frontend/src/components/todo/add-todo-form.jsx
- [X] T018 [US1] Connect frontend form to backend API with proper error handling
- [X] T019 [US1] Test successful todo creation flow: form submission → validation → database storage → response
- [X] T020 [US1] Test unauthenticated user rejection: no JWT → 401 Unauthorized

---

## Phase 4: User Story 2 - View Owned Todos (Priority: P1)

**Goal**: Allow authenticated users to see their list of todos with accurate details

**Independent Test Criteria**: Can create multiple todos for a user and verify they can view only their own todos while being unable to see others' todos

**Tasks**:
- [X] T021 [P] [US2] Create todo listing endpoint in backend/src/api/v1/todos.py
- [X] T022 [P] [US2] Implement todo filtering by owner_id from JWT
- [X] T023 [P] [US2] Add pagination support for todo lists
- [X] T024 [US2] Create todo list page in frontend/src/app/todos/page.jsx
- [X] T025 [US2] Create todo list component in frontend/src/components/todo/todo-list.jsx
- [X] T026 [US2] Connect frontend to backend API for todo retrieval
- [X] T027 [US2] Test successful todo viewing: authenticated user → own todos only
- [X] T028 [US2] Test cross-user access prevention: different owner → 403 Forbidden

---

## Phase 5: User Story 3 - Update Todo Details (Priority: P2)

**Goal**: Allow authenticated users to modify their existing todos' title, description, or completion status

**Independent Test Criteria**: Can update a todo owned by the authenticated user and verify the changes are persisted, while attempts to update others' todos are rejected

**Tasks**:
- [X] T029 [P] [US3] Create todo update endpoint in backend/src/api/v1/todos.py
- [X] T030 [P] [US3] Implement todo ownership verification for updates
- [X] T031 [P] [US3] Add partial update logic with TodoUpdate schema
- [X] T032 [US3] Create edit todo page in frontend/src/app/todos/edit/[id]/page.jsx
- [X] T033 [US3] Create edit todo form component in frontend/src/components/todo/edit-todo-form.jsx
- [X] T034 [US3] Connect frontend to backend API for todo updates
- [X] T035 [US3] Test successful todo update: authenticated user → own todo updated
- [X] T036 [US3] Test cross-user update prevention: different owner → 403 Forbidden

---

## Phase 6: User Story 4 - Delete Todo (Priority: P2)

**Goal**: Allow authenticated users to remove their todos from the system

**Independent Test Criteria**: Can delete a todo owned by the authenticated user and verify it is removed, while attempts to delete others' todos are rejected

**Tasks**:
- [X] T037 [P] [US4] Create todo delete endpoint in backend/src/api/v1/todos.py
- [X] T038 [P] [US4] Implement todo ownership verification for deletion
- [X] T039 [P] [US4] Add hard delete functionality with proper response codes
- [X] T040 [US4] Create delete confirmation dialog in frontend/src/components/todo/delete-dialog.jsx
- [X] T041 [US4] Add delete functionality to todo list component
- [X] T042 [US4] Connect frontend to backend API for todo deletion
- [X] T043 [US4] Test successful todo deletion: authenticated user → todo removed
- [X] T044 [US4] Test cross-user delete prevention: different owner → 403 Forbidden

---

## Phase 7: User Story 5 - Toggle Todo Completion Status (Priority: P2)

**Goal**: Allow authenticated users to mark their todos as completed or incomplete

**Independent Test Criteria**: Can toggle completion status on a todo owned by the authenticated user and verify the change is persisted, while attempts to modify others' todos are rejected

**Tasks**:
- [X] T045 [P] [US5] Create todo completion toggle endpoint in backend/src/api/v1/todos.py
- [X] T046 [P] [US5] Implement completion status update logic with ownership verification
- [X] T047 [P] [US5] Add completion toggle to existing update endpoint
- [X] T048 [US5] Create completion toggle component in frontend/src/components/todo/completion-toggle.jsx
- [X] T049 [US5] Integrate toggle into todo list and detail views
- [X] T050 [US5] Connect frontend to backend API for completion updates
- [X] T051 [US5] Test successful completion toggle: authenticated user → status updated
- [X] T052 [US5] Test cross-user toggle prevention: different owner → 403 Forbidden

---

## Phase 8: Polish & Cross-Cutting Concerns

**Goal**: Enhance the todo system with additional features and security measures

**Tasks**:
- [X] T053 Add comprehensive error handling and user-friendly messages throughout the system
- [X] T054 Implement proper logging for todo operations in backend
- [X] T055 Add input sanitization and security measures to prevent injection attacks
- [X] T056 Create comprehensive test suite for all todo operations
- [X] T057 Add rate limiting to todo endpoints to prevent abuse
- [X] T058 Implement proper cleanup and validation for edge cases
- [X] T059 Add documentation for todo API endpoints
- [X] T060 Perform security audit of todo implementation
- [X] T061 Conduct end-to-end testing of all user stories