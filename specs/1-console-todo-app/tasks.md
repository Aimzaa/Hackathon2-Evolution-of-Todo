# Tasks: Console Todo Application

**Feature**: Console Todo Application | **Branch**: `1-console-todo-app` | **Generated**: 2026-01-30

**Input**: Based on feature specification and implementation plan from `/specs/1-console-todo-app/`

**Note**: This template is filled in by the `/sp.tasks` command. See `.specify/templates/commands/tasks.md` for the execution workflow.

## Dependencies

- **User Story 2 depends on**: User Story 1 (foundational components must be implemented first)
- **User Story 3 depends on**: User Story 1 (foundational components must be implemented first)
- **Foundational Phase**: All user stories depend on completion of foundational setup

## Parallel Execution Opportunities

- **User Story 1**: Task model and TodoManager can be developed in parallel [P]
- **User Story 2**: Update and delete functionality can be developed in parallel [P]
- **User Story 3**: Complete/pending toggle can be developed alongside other features [P]

## Implementation Strategy

1. **MVP Scope**: User Story 1 only (Add and View tasks)
2. **Incremental Delivery**: Complete User Story 1, test, then implement User Story 2, test, then User Story 3
3. **Foundation First**: Setup and foundational components must be completed before user stories

---

## Phase 1: Setup and Project Initialization

### Goal
Initialize the Python project with proper structure, dependencies, and tooling to support the console todo application.

### Independent Test
The project can be created with proper structure and dependencies to support the subsequent user stories.

### Tasks

- [X] T001 Create the /phase-1-console directory structure
- [X] T002 Initialize UV project in /phase-1-console with pyproject.toml
- [X] T003 Set up project structure: phase-1-console/main.py, phase-1-console/models.py, phase-1-console/todo_manager.py
- [X] T004 Set up tests directory: phase-1-console/tests/

---

## Phase 2: Foundational Components

### Goal
Implement foundational components including data models and core business logic layer that all user stories will depend on.

### Independent Test
Basic data structures and business logic functions can be instantiated and operated without error.

### Tasks

- [X] T005 [P] Create Task model class in phase-1-console/models.py with id (UUID), title, description, status, and created_at
- [X] T006 [P] Implement Task model methods: to_dict(), from_dict(), is_complete(), toggle_status()
- [X] T007 [P] Implement validation for Task model: title validation, status validation
- [X] T008 [P] Create TodoManager class in phase-1-console/todo_manager.py with internal task storage
- [X] T009 [P] Implement add_task method in TodoManager with UUID generation
- [X] T010 [P] Implement get_all_tasks method in TodoManager
- [X] T011 [P] Implement get_task_by_id method in TodoManager
- [X] T012 [P] Implement update_task method in TodoManager
- [X] T013 [P] Implement delete_task method in TodoManager with bounds checking
- [X] T014 [P] Implement toggle_task_status method in TodoManager
- [X] T015 [P] Implement error handling classes: TaskNotFoundError, InvalidTaskDataError, ValidationError
- [X] T016 [P] Create basic CLI parser in main.py to handle argument parsing

---

## Phase 3: User Story 1 - Add and View Tasks (Priority: P1)

### Goal
As a user, I want to add new tasks to my todo list and view all tasks with their status so that I can manage my daily activities effectively.

### Independent Test
The application can be tested by adding multiple tasks and verifying they appear in the list with appropriate status indicators, delivering the core value of a todo app.

### Acceptance Criteria
1. Given I am using the console todo app, When I add a new task with a title, Then the task appears in the list with a unique ID and pending status indicator [ ]
2. Given I have added multiple tasks, When I view the task list, Then all tasks are displayed with their IDs, titles, descriptions, and status indicators

### Tasks

- [X] T017 [P] [US1] Create 'add' command handler in main.py to capture task creation input
- [X] T018 [P] [US1] Connect 'add' command to TodoManager.add_task method
- [X] T019 [US1] Create 'list' or 'view' command handler in main.py to display all tasks
- [X] T020 [US1] Implement proper task display format with ID, title, description and status indicators ([ ], [x])
- [X] T021 [US1] Implement interactive mode loop in main.py to accept user commands continuously
- [X] T022 [US1] Test adding and viewing tasks in the console application
- [X] T023 [US1] Add error handling for invalid task creation (empty title, etc.)

---

## Phase 4: User Story 2 - Update and Delete Tasks (Priority: P2)

### Goal
As a user, I want to modify existing tasks or remove them from my list so that I can keep my todo list accurate and organized.

### Independent Test
The application can be tested by creating tasks, modifying their details, and verifying the changes persist, delivering value by allowing task maintenance.

### Acceptance Criteria
1. Given I have existing tasks in the list, When I update a task's details by ID, Then the task's information is modified accordingly
2. Given I have a task in the list, When I delete it by ID, Then the task is removed from the list

### Tasks

- [X] T024 [P] [US2] Create 'update' command handler in main.py to capture task update input
- [X] T025 [P] [US2] Connect 'update' command to TodoManager.update_task method
- [X] T026 [US2] Create 'delete' command handler in main.py to capture task deletion input
- [X] T027 [US2] Connect 'delete' command to TodoManager.delete_task method
- [X] T028 [US2] Implement error handling for invalid task IDs in update and delete operations
- [X] T029 [US2] Test update and delete functionality in the console application
- [X] T030 [US2] Implement user feedback for successful/failed update and delete operations

---

## Phase 5: User Story 3 - Mark Tasks as Complete (Priority: P3)

### Goal
As a user, I want to mark tasks as complete so that I can track my progress and distinguish between pending and completed items.

### Independent Test
The application can be tested by marking tasks as complete and verifying their status changes, delivering value by allowing progress tracking.

### Acceptance Criteria
1. Given I have a pending task, When I mark it as complete, Then its status indicator changes from [ ] to [x]

### Tasks

- [X] T031 [P] [US3] Create 'complete' command handler in main.py to mark tasks as complete
- [X] T032 [P] [US3] Connect 'complete' command to TodoManager.toggle_task_status method
- [X] T033 [US3] Create 'pending' command handler in main.py to mark tasks as pending
- [X] T034 [US3] Test complete/pending toggle functionality in the console application
- [X] T035 [US3] Ensure proper status indicators are shown when tasks are viewed

---

## Phase 6: Polish and Cross-Cutting Concerns

### Goal
Complete the application with proper error handling, command-line argument support, and quality checks.

### Independent Test
Application handles all operations gracefully and supports both interactive and command-line modes.

### Tasks

- [X] T036 Add command-line argument support for non-interactive mode using argparse
- [X] T037 Implement 'help' command to show available commands in interactive mode
- [X] T038 Implement 'exit' command to gracefully close the application
- [X] T039 Add comprehensive error handling for invalid commands and inputs
- [X] T040 Create unit tests for Task model in phase-1-console/tests/test_models.py
- [X] T041 Create unit tests for TodoManager in phase-1-console/tests/test_todo_manager.py
- [X] T042 Create integration tests for CLI functionality in phase-1-console/tests/test_cli.py
- [X] T043 Implement proper exit procedure that handles Ctrl+C and other interruptions
- [X] T044 Verify that adding a task and then viewing it shows the correct data
- [X] T045 Verify that 'exit' closes the program without errors
- [X] T046 Update pyproject.toml with proper dependencies and entry points
- [X] T047 Document the application usage in README.md