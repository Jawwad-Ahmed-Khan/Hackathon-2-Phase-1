# Tasks: User-Friendly CLI Todo App

**Feature Branch**: `002-cli-todo-app`
**Status**: Pending
**Input**: Plan from `/specs/002-cli-todo-app/plan.md`

## Dependencies

1. **Phase 1: Setup** - No dependencies.
2. **Phase 2: Foundation** - Depends on Setup. Unblocks all User Stories.
3. **Phase 3: US1 (Managing Tasks)** - Depends on Foundation (Storage & Data Structures).
4. **Phase 4: US2 (Friendly Errors)** - Depends on US1 (Validation logic in commands).
5. **Phase 5: US3 (Persistence)** - Depends on Foundation. Refines storage logic.

## Parallel Execution Opportunities

- **US1**: `core.py` logic (Pure Python) and `ui.py` (Rich formatting) can be developed in parallel.
- **US1**: Unit tests (`test_core.py`) can be written in parallel with Core implementation.

## Phase 1: Setup
**Goal**: Initialize project structure and configuration.

- [x] T001 Create project directories (`todo_app/`, `tests/`)
- [x] T002 Create `todo_app/__init__.py` and `todo_app/__main__.py`
- [x] T003 Create `todo_app/config.py` with application constants (APP_NAME, VERSION)
- [x] T004 Create `tests/conftest.py` for pytest configuration

## Phase 2: Foundation
**Goal**: Establish data structures and basic storage to support feature development.
**Blocking**: Must be complete before US1.

- [x] T005 Define `Task` TypedDict and `Status` Enum in `todo_app/core.py`
- [x] T006 Implement basic `load_tasks` and `save_tasks` in `todo_app/storage.py` (JSON handling)
- [x] T007 Initialize `rich.console.Console` singleton in `todo_app/ui.py`

## Phase 3: User Story 1 (Managing Daily Tasks)
**Goal**: Users can Add, List, Complete, and Delete tasks.
**Priority**: P1
**Independent Test**: Full CRUD lifecycle (Add -> List -> Complete -> Delete) functions correctly.

- [x] T008 [P] [US1] Create unit tests for `add_task` and `get_all_tasks` in `tests/test_core.py`
- [x] T009 [P] [US1] Implement `add_task` function in `todo_app/core.py`
- [x] T010 [P] [US1] Implement `get_all_tasks` function in `todo_app/core.py`
- [x] T011 [P] [US1] Create unit tests for `complete_task` and `delete_task` in `tests/test_core.py`
- [x] T012 [P] [US1] Implement `complete_task` and `delete_task` functions in `todo_app/core.py`
- [x] T013 [US1] Initialize Typer app in `todo_app/cli.py`
- [x] T014 [US1] Implement `add` command in `todo_app/cli.py` (wiring core and storage)
- [x] T015 [US1] Implement `list` command in `todo_app/cli.py` using Rich Table
- [x] T016 [US1] Implement `complete` command in `todo_app/cli.py`
- [x] T017 [US1] Implement `delete` command in `todo_app/cli.py`

## Phase 4: User Story 2 (Friendly Error Handling)
**Goal**: Replace stack traces with friendly error messages.
**Priority**: P2
**Independent Test**: Invalid inputs trigger red error messages, not Python tracebacks.

- [x] T018 [US2] Define custom exceptions (`TodoAppError`, `TaskNotFoundError`) in `todo_app/core.py`
- [x] T019 [US2] Update `core.py` functions to raise specific exceptions instead of generic errors
- [x] T020 [US2] Create global exception handler wrapper/callback in `todo_app/cli.py`
- [x] T021 [US2] Create helper function `print_error` in `todo_app/ui.py` for styled error output
- [x] T022 [US2] Verify "Fail Softly" behavior with manual CLI tests (document in `tests/manual_validation.md`)

## Phase 5: User Story 3 (Persistent Organization)
**Goal**: Ensure data safety with atomic writes and robust loading.
**Priority**: P2
**Independent Test**: Data survives app restart; corrupted files handled gracefully.

- [x] T023 [US3] Implement atomic write pattern (`save_atomic`) in `todo_app/storage.py`
- [x] T024 [US3] Implement robust error handling in `load_tasks` (catch JSONDecodeError) in `todo_app/storage.py`
- [x] T025 [US3] Update `todo_app/cli.py` to use the robust storage methods

## Phase 6: User Story 4 (Interactive Mode)
**Goal**: Implement continuous interactive loop.
**Priority**: P1

- [x] T026 [US4] Refactor `cli.py` to expose shared logic (if needed) or prepare for interactive loop.
- [x] T027 [US4] Implement `interactive()` function in `todo_app/cli.py` using `rich.prompt`.
- [x] T028 [US4] Wire up `typer` to call `interactive()` when no command is provided (invoke_without_command).

## Phase 7: User Story 5 (Filtering & Validation)
**Goal**: Add list filtering and improve validation.
**Priority**: P2

- [x] T032 [US5] Implement `TaskAlreadyCompletedError` in `todo_app/core.py` and update `complete_task`.
- [x] T033 [US5] Add `--completed` and `--pending` flags to `list` command in `todo_app/cli.py`.
- [x] T034 [US5] Verify filtering and error handling with manual tests.

## Phase 8: Polish
**Goal**: Final cleanup and integration verification.

- [x] T029 Create `README.md` with usage instructions
- [x] T030 Run full test suite and ensure 100% pass rate
- [x] T031 Verify Help Menu (`--help`) formatting and content
