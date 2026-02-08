# Tasks: Phase 2 - Full-Stack Web App

## Feature Overview
Full-stack todo application with Next.js frontend, FastAPI backend, authentication, and PostgreSQL database.

## Implementation Strategy
- MVP: Basic todo CRUD with authentication
- Incremental delivery: Add advanced features progressively
- Independent testing: Each user story can be tested separately

## Dependencies
- User Story 2 (Authentication) blocks User Story 1 (Todos) - todos require authentication

## Parallel Execution Examples
- Backend models and frontend components can be developed in parallel
- API endpoints can be developed while frontend makes mock calls
- Styling and UI components can be worked on separately

---

## Phase 1: Backend Setup

- [X] T001 Initialize /phase-2-web/backend with required dependencies
- [X] T002 [P] Install fastapi, sqlmodel, psycopg2-binary, and uvicorn in backend
- [X] T003 [P] Configure database connection to Neon DB using environment variables in backend/config.py
- [X] T004 [P] Create SQLModel schemas for User in backend/models/user.py
- [X] T005 [P] Create SQLModel schemas for Todo in backend/models/todo.py

---

## Phase 2: Authentication & Security

- [X] T010 Setup Better Auth configuration in backend
- [X] T011 [P] Implement User Registration endpoint in backend/api/auth.py
- [X] T012 [P] Implement User Login endpoint in backend/api/auth.py
- [X] T013 [P] Add JWT middleware to protect Todo-related API routes in backend/middleware/auth.py

---

## Phase 3: API Implementation

- [X] T020 [P] Implement GET /tasks endpoint (filtered by user_id) in backend/api/tasks.py
- [X] T021 [P] Implement POST /tasks endpoint (with title, description, and priority) in backend/api/tasks.py
- [X] T022 [P] Implement PATCH /tasks/{id} endpoint in backend/api/tasks.py
- [X] T023 [P] Implement DELETE /tasks/{id} endpoint in backend/api/tasks.py

---

## Phase 4: Frontend Setup

- [X] T030 Initialize /phase-2-web/frontend using Next.js 15 (App Router, TS)
- [X] T031 [P] Setup Tailwind CSS and layout components in frontend/src/app/layout.tsx
- [X] T032 [P] Implement Auth Context to manage user sessions in frontend/src/context/AuthContext.tsx
- [X] T033 [P] Create Auth Hooks for session management in frontend/src/hooks/useAuth.ts

---

## Phase 5: UI & Integration

- [X] T040 [P] Build Login page component in frontend/src/app/login/page.tsx
- [X] T041 [P] Build Signup page component in frontend/src/app/signup/page.tsx
- [X] T042 [P] Build Task Dashboard component in frontend/src/app/dashboard/page.tsx
- [X] T043 [P] Create Add Task form in frontend/src/components/AddTaskForm.tsx
- [X] T044 [P] Create Task List view in frontend/src/components/TaskList.tsx
- [X] T045 [P] Implement Status toggle functionality in frontend/src/components/TaskItem.tsx
- [X] T046 Connect Frontend services to Backend API endpoints in frontend/src/services/api.ts

---

## Phase 6: Verification

- [X] T050 Perform end-to-end test: Register -> Login -> Create Task -> Refresh -> Verify persistence
- [X] T051 Test authentication flow and session management
- [X] T052 Verify all API endpoints work correctly with frontend
- [X] T053 Test database persistence across sessions