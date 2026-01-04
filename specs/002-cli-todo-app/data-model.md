# Data Model: Todo App

## Entities

### Task
Represents a single unit of work to be tracked.

| Field | Type | Required | Description | Constraints |
|-------|------|----------|-------------|-------------|
| `id` | Integer | Yes | Unique identifier | > 0, Unique, Sequential |
| `description` | String | Yes | Content of the task | Non-empty, Max length 200 (soft limit) |
| `status` | String | Yes | Current state | Enum: "pending", "done" |
| `created_at` | String | Yes | Creation timestamp | ISO 8601 format |

## Storage Schema

File: `~/.todo_app/todo.db` (JSON Array)

```json
[
  {
    "id": 1,
    "description": "Buy groceries",
    "status": "pending",
    "created_at": "2026-01-02T10:00:00"
  },
  {
    "id": 2,
    "description": "Walk the dog",
    "status": "done",
    "created_at": "2026-01-02T11:30:00"
  }
]
```

## Persistence Strategy

- **Load**: Read full JSON array into memory on startup. Handle `FileNotFoundError` by returning empty list. Handle `JSONDecodeError` by raising `DataCorruptionError` (fail safely).
- **Save**: Atomic write pattern.
  1. Serialize memory state to JSON.
  2. Write to a temporary file (e.g., `todo.db.tmp`).
  3. `os.replace()` temp file to target file `todo.db`.
