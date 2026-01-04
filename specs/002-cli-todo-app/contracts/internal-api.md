# Internal API Contract (Core Logic)

**Module**: `todo_app.core`
**Principle**: Pure functions where possible. No `print()` calls. Return values or raise exceptions.

## Types
```python
class Task(TypedDict):
    id: int
    description: str
    status: Literal["pending", "done"]
    created_at: str
```

## Functions

### `add_task`
```python
def add_task(tasks: List[Task], description: str) -> Tuple[List[Task], Task]:
    """
    Creates a new task with auto-incremented ID.
    Returns (updated_list, new_task).
    Raises ValueError if description is empty.
    """
```

### `complete_task`
```python
def complete_task(tasks: List[Task], task_id: int) -> Tuple[List[Task], Task]:
    """
    Updates status to 'done'.
    Returns (updated_list, updated_task).
    Raises TaskNotFoundError if id not present.
    Raises TaskAlreadyCompletedError if status is already 'done'.
    """
```

### `delete_task`
```python
def delete_task(tasks: List[Task], task_id: int) -> Tuple[List[Task], Task]:
    """
    Removes task.
    Returns (updated_list, deleted_task).
    Raises TaskNotFoundError if id not present.
    """
```

### `get_all_tasks`
```python
def get_all_tasks(tasks: List[Task]) -> List[Task]:
    """
    Returns list of tasks (could add filtering later).
    """
```

## Exceptions
**Module**: `todo_app.exceptions`

```python
class TodoAppError(Exception): ...
class TaskNotFoundError(TodoAppError): ...
class TaskAlreadyCompletedError(TodoAppError): ...
class ValidationError(TodoAppError): ...
```
