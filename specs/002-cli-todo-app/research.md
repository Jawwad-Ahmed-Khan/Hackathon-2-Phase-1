# Research: User-Friendly CLI Todo App

## Decisions & Rationale

### 1. ID Generation: Sequential Integers
**Decision**: Use simple, auto-incrementing integers (1, 2, 3...) for Task IDs.
**Rationale**:
- **Usability**: Typing `todo complete 1` is significantly easier for humans than `todo complete a1b2c3d4`.
- **Scope**: For a local, single-user CLI app, collision risks of UUIDs are unnecessary.
- **Spec Compliance**: Explicitly required by FR-007.
**Alternatives Considered**:
- **UUIDs**: Better for distributed systems, but overkill here and poor UX for CLI typing.
- **Short Hashes (git-style)**: Better than full UUIDs, but still harder to type/remember than "1" or "2".

### 2. Storage Path: User Home Directory
**Decision**: Store data in `~/.todo_app/todo.db` (JSON format).
**Rationale**:
- **Persistence**: Data survives if the user changes their working directory.
- **Standardization**: Follows common CLI patterns for user-global data.
- **Portability**: Works across different shells and startup locations.
- **Spec Compliance**: Satisfies User Story 3 ("come back later" implies data isn't tied to a specific temp folder).
**Alternatives Considered**:
- **Current Working Directory (`./todo.json`)**: Good for project-specific tasks, but the spec implies a general personal task manager ("Managing Daily Tasks").
- **OS-specific AppData**: technically more "correct" (e.g., `%APPDATA%`), but `~/.todo_app` is a widely accepted, cross-platform convention that is easier to debug/find for users.

### 3. Error Handling: 'Fail Softly' with Typer/Rich
**Decision**: Implement a global exception handler decorator or `typer` callback wrapper.
**Rationale**:
- **UX**: Spec mandates "Zero raw stack traces".
- **Implementation**: Wrap the main entry point in a `try/except` block that catches `Exception`, uses `rich.console.Console().print_exception(show_locals=False)` (or custom message) for unexpected errors, and specific handlers for expected domain errors (e.g., `TaskNotFound`).
**Patterns**:
- Use custom exception classes `TodoAppError` for domain logic.
- Catch `TodoAppError` and print a friendly red error message.
- Catch generic `Exception` and print "An unexpected error occurred: [details]" without the traceback unless `--debug` is passed (though spec says *never* show raw traces to users, a debug flag is a common dev pattern; strictly adhering to spec means suppressing tracebacks by default).

### 4. Project Structure: Functional Core, Imperative Shell
**Decision**: strict separation between `cli/` (Typer) and `core/` (Pure Python).
**Rationale**:
- **Testability**: `core/` can be tested with `pytest` without mocking CLI inputs.
- **Maintainability**: Changing the CLI library (e.g., to Click or Argparse) won't break business logic.
**Structure**:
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
├── test_core.py      # Logic tests
└── test_cli.py       # Integration tests
```

### 5. Data Schema (JSON)
**Decision**: Flat list of task objects.
**Rationale**: Simple, easy to parse/debug.
**Schema**:
```json
[
  {
    "id": 1,
    "description": "Buy milk",
    "status": "pending",
    "created_at": "2026-01-02T10:00:00"
  }
]
```
