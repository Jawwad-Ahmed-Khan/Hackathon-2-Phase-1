# Implementation Plan: User-Friendly CLI Todo App

**Branch**: `002-cli-todo-app` | **Date**: 2026-01-02 | **Spec**: [spec.md](spec.md)
**Input**: Feature specification from `/specs/002-cli-todo-app/spec.md`

## Summary

Build a Python CLI Todo application for general users. The technical approach enforces a strict separation between the "Functional Core" (business logic) and the "Imperative Shell" (CLI/IO). We will use `Typer` for command parsing and `Rich` for user-friendly terminal output. Data will be persisted in a flat JSON file in the user's home directory (`~/.todo_app/todo.db`), ensuring simplicity and portability. Error handling will effectively mask stack traces to "Fail Softly".

## Technical Context

**Language/Version**: Python 3.10+
**Primary Dependencies**: `typer`, `rich`, `pytest`
**Storage**: JSON file (`~/.todo_app/todo.db`) with atomic writes
**Testing**: `pytest` for unit tests; Manual validation for CLI output
**Target Platform**: Cross-platform (Windows, macOS, Linux) CLI
**Project Type**: Single python package
**Performance Goals**: <200ms startup/command execution
**Constraints**: Zero user-facing stack traces; No external database services

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

- [x] **Fail Softly**: Plan includes global exception wrapper to suppress tracebacks.
- [x] **Spec-First**: Spec is created and linked.
- [x] **Functional Core**: Logic separated into `core.py` (pure functions).
- [x] **Type Safety**: `TypedDict` and explicit hints used in contracts.
- [x] **Testing**: `pytest` included in stack; TDD approach implied by core logic separation.
- [x] **Standards**: Typer/Rich selected as mandated.

## Project Structure

### Documentation (this feature)

```text
specs/002-cli-todo-app/
├── plan.md              # This file
├── research.md          # Decisions on IDs, Storage, Error Handling
├── data-model.md        # Entity definitions & JSON schema
├── quickstart.md        # Run/Install instructions
└── contracts/
    ├── cli-commands.md  # CLI interface definition
    └── internal-api.md  # Core logic function signatures
```

### Source Code (repository root)

```text
todo_app/
├── __init__.py
├── __main__.py       # Entry point
├── cli.py            # Typer app & commands
├── config.py         # Paths & constants
├── core.py           # Business logic (Pure functions)
├── storage.py        # JSON handling (Atomic writes)
└── ui.py             # Rich formatting helpers

tests/
├── conftest.py
├── test_core.py      # Logic unit tests
└── test_cli.py       # Integration tests
```

**Structure Decision**: A flat package structure `todo_app/` is sufficient for this scope. Separation of `cli.py` and `core.py` enforces the architectural boundaries required by the spec.

## Complexity Tracking

| Violation | Why Needed | Simpler Alternative Rejected Because |
|-----------|------------|-------------------------------------|
| N/A | | |