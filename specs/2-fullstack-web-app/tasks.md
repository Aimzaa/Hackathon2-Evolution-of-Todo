# Tasks: Full-Stack Web App with Persistence

**Input**: Design documents from `/specs/2-fullstack-web-app/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: The examples below include test tasks. Tests are OPTIONAL - only include them if explicitly requested in the feature specification.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- **Web app**: `backend/src/`, `frontend/src/`
- **Mobile**: `api/src/`, `ios/src/` or `android/src/`
- Paths shown below assume single project - adjust based on plan.md structure

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [X] T001 Create phase-2-web directory structure with backend and frontend subdirectories
- [X] T002 [P] Initialize FastAPI project in phase-2-web/backend with pyproject.toml
- [X] T003 [P] Initialize Next.js 15+ project in phase-2-web/frontend with package.json
- [X] T004 Set up shared documentation files in phase-2-web/

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

Examples of foundational tasks (adjust based on your project):

- [X] T005 Set up SQLModel with PostgreSQL connection to Neon DB in phase-2-web/backend/database/database.py
- [X] T006 [P] Implement JWT-based authentication framework in phase-2-web/backend/auth/auth_handler.py
- [X] T007 [P] Setup API routing and middleware structure in phase-2-web/backend/main.py
- [X] T008 Create base User and Todo models that all stories depend on in phase-2-web/backend/models/
- [X] T009 Create Pydantic schemas for request/response validation in phase-2-web/backend/schemas/
- [X] T010 Configure error handling and logging infrastructure in phase-2-web/backend/api/deps.py
- [X] T011 Setup environment configuration management in phase-2-web/backend/config.py
- [X] T012 [P] Set up Tailwind CSS with proper configuration in phase-2-web/frontend/
- [X] T013 Create basic layout and navigation components in phase-2-web/frontend/components/layout/

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - User Registration and Login (Priority: P1) 🎯 MVP

**Goal**: Allow users to register for an account and securely log in so that they can access their personal todo list.

**Independent Test**: The application can be tested by registering a new user account, logging in successfully, and verifying access to the application dashboard, delivering the core value of personalized todo management.

### Tests for User Story 1 (OPTIONAL - only if tests requested) ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [ ] T014 [P] [US1] Contract test for auth endpoints in phase-2-web/backend/tests/test_auth.py
- [ ] T015 [P] [US1] Integration test for registration and login journey in phase-2-web/backend/tests/test_auth.py

### Implementation for User Story 1

- [X] T016 [P] [US1] Create User model in phase-2-web/backend/models/user.py
- [X] T017 [P] [US1] Create User schemas in phase-2-web/backend/schemas/user.py
- [X] T018 [US1] Implement registration endpoint in phase-2-web/backend/api/routes/auth.py
- [X] T019 [US1] Implement login endpoint in phase-2-web/backend/api/routes/auth.py
- [X] T020 [US1] Implement logout functionality in phase-2-web/backend/api/routes/auth.py
- [X] T021 [US1] Add password hashing with bcrypt in phase-2-web/backend/auth/auth_handler.py
- [X] T022 [US1] Add authentication middleware for protected routes in phase-2-web/backend/api/deps.py
- [X] T023 [US1] Create authentication forms (login/register) in phase-2-web/frontend/components/auth/
- [X] T024 [US1] Add form validation to authentication components in phase-2-web/frontend/components/auth/
- [X] T025 [US1] Implement routing for login and register pages in phase-2-web/frontend/app/

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - Manage Personal Todo Tasks (Priority: P2)

**Goal**: Allow authenticated users to create, view, update, and delete their personal todo tasks so that they can manage their daily activities effectively.

**Independent Test**: The application can be tested by logging in, creating new tasks, viewing them, updating details, and deleting tasks, delivering the core value of task management with persistence.

### Tests for User Story 2 (OPTIONAL - only if tests requested) ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [ ] T026 [P] [US2] Contract test for todo endpoints in phase-2-web/backend/tests/test_todos.py
- [ ] T027 [P] [US2] Integration test for todo management journey in phase-2-web/backend/tests/test_todos.py

### Implementation for User Story 2

- [X] T028 [P] [US2] Create Todo model in phase-2-web/backend/models/todo.py
- [X] T029 [P] [US2] Create Todo schemas in phase-2-web/backend/schemas/todo.py
- [X] T030 [US2] Implement GET todos endpoint in phase-2-web/backend/api/routes/todos.py
- [X] T031 [US2] Implement POST todos endpoint in phase-2-web/backend/api/routes/todos.py
- [X] T032 [US2] Implement PUT/PATCH todos endpoint in phase-2-web/backend/api/routes/todos.py
- [X] T033 [US2] Implement DELETE todos endpoint in phase-2-web/backend/api/routes/todos.py
- [X] T034 [US2] Add user authorization to ensure users only access their own todos in phase-2-web/backend/api/deps.py
- [X] T035 [US2] Implement proper error handling and validation for todos in phase-2-web/backend/api/routes/todos.py
- [X] T036 [US2] Build Todo list component in phase-2-web/frontend/components/todos/
- [X] T037 [US2] Implement Todo creation form in phase-2-web/frontend/components/todos/
- [X] T038 [US2] Implement Todo editing functionality in phase-2-web/frontend/components/todos/
- [X] T039 [US2] Add API client utilities for todo operations in phase-2-web/frontend/lib/api.ts

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Filter and Organize Tasks (Priority: P3)

**Goal**: Allow users to filter their tasks by status (All/Pending/Completed) and assign priority levels so that they can organize and focus on important tasks.

**Independent Test**: The application can be tested by creating tasks with different statuses and priority levels, then applying filters to see only specific subsets, delivering value by improving task organization.

### Tests for User Story 3 (OPTIONAL - only if tests requested) ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [ ] T040 [P] [US3] Contract test for todo filtering in phase-2-web/backend/tests/test_todos.py
- [ ] T041 [P] [US3] Integration test for filtering and priority features in phase-2-web/backend/tests/test_todos.py

### Implementation for User Story 3

- [X] T042 [P] [US3] Implement filtering by status and priority in phase-2-web/backend/api/routes/todos.py
- [X] T043 [US3] Add priority selection functionality to Todo model in phase-2-web/backend/models/todo.py
- [X] T044 [US3] Update Todo schemas to include priority field in phase-2-web/backend/schemas/todo.py
- [X] T045 [US3] Build filtering capabilities in Todo list component in phase-2-web/frontend/components/todos/
- [X] T046 [US3] Add priority selection dropdown/slider in phase-2-web/frontend/components/todos/
- [X] T047 [US3] Implement status toggle functionality in phase-2-web/frontend/components/todos/
- [X] T048 [US3] Add priority visualization in Todo list display in phase-2-web/frontend/components/todos/

**Checkpoint**: All user stories should now be independently functional

---

## Phase 6: Integration & Testing

**Goal**: Connect frontend to backend API endpoints and verify all features work together seamlessly.

**Independent Test**: The complete application can be tested by registering a user, logging in, creating tasks with different priorities and statuses, filtering them, and verifying data persistence.

### Tests for Integration

- [ ] T049 [P] End-to-end tests for complete user journey in phase-2-web/frontend/tests/e2e/
- [ ] T050 [P] API integration tests in phase-2-web/backend/tests/

### Implementation for Integration

- [X] T051 [P] Connect frontend to backend API endpoints in phase-2-web/frontend/lib/api.ts
- [X] T052 Implement proper error handling and loading states in phase-2-web/frontend/components/
- [X] T053 Add loading spinners and error displays in phase-2-web/frontend/components/
- [X] T054 Implement dashboard page with todo management in phase-2-web/frontend/app/dashboard/
- [ ] T055 Create unit tests for critical functionality in phase-2-web/backend/tests/ and phase-2-web/frontend/tests/
- [ ] T056 Verify all features work together seamlessly through manual testing

**Checkpoint**: Complete application is functional with all integrated features

---

## Phase 7: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [X] T057 [P] Documentation updates in phase-2-web/README.md
- [X] T058 Code cleanup and refactoring across backend and frontend
- [X] T059 Performance optimization across all stories
- [ ] T060 [P] Additional unit tests in phase-2-web/backend/tests/ and phase-2-web/frontend/tests/
- [X] T061 Security hardening of authentication and API endpoints
- [X] T062 Run quickstart.md validation to ensure setup works correctly
- [X] T063 Create docker-compose.yml for development environment in phase-2-web/

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3+)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3)
- **Polish (Final Phase)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P2)**: Can start after Foundational (Phase 2) - Builds upon US1 authentication
- **User Story 3 (P3)**: Can start after Foundational (Phase 2) - Builds upon US1/US2 todo functionality
- **Integration (Phase 6)**: Depends on all previous stories being complete

### Within Each User Story

- Tests (if included) MUST be written and FAIL before implementation
- Models before services
- Services before endpoints
- Core implementation before integration
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel (within Phase 2)
- Once Foundational phase completes, all user stories can start in parallel (if team capacity allows)
- All tests for a user story marked [P] can run in parallel
- Models within a story marked [P] can run in parallel
- Different user stories can be worked on in parallel by different team members

---

## Parallel Example: User Story 1

```bash
# Launch all tests for User Story 1 together (if tests requested):
Task: "Contract test for auth endpoints in phase-2-web/backend/tests/test_auth.py"
Task: "Integration test for registration and login journey in phase-2-web/backend/tests/test_auth.py"

# Launch all models for User Story 1 together:
Task: "Create User model in phase-2-web/backend/models/user.py"
Task: "Create User schemas in phase-2-web/backend/schemas/user.py"
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1
4. **STOP and VALIDATE**: Test User Story 1 independently
5. Deploy/demo if ready

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → Deploy/Demo (MVP!)
3. Add User Story 2 → Test independently → Deploy/Demo
4. Add User Story 3 → Test independently → Deploy/Demo
5. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1
   - Developer B: User Story 2
   - Developer C: User Story 3
3. Stories complete and integrate independently

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Verify tests fail before implementing
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence