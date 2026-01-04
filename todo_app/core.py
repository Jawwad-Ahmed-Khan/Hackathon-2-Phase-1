"""Core business logic and types."""
from typing import TypedDict, List, Literal, Tuple
from datetime import datetime

class TodoAppError(Exception):
    """Base exception for Todo App."""
    pass

class TaskNotFoundError(TodoAppError):
    """Raised when a task ID is not found."""
    pass

class TaskAlreadyCompletedError(TodoAppError):
    """Raised when attempting to complete an already completed task."""
    pass

class ValidationError(TodoAppError):
    """Raised when input validation fails."""
    pass

class Task(TypedDict):
    """Task entity definition."""
    id: int
    description: str
    status: Literal["pending", "done"]
    created_at: str

def create_task_object(task_id: int, description: str) -> Task:
    """Helper to create a new task object."""
    return {
        "id": task_id,
        "description": description,
        "status": "pending",
        "created_at": datetime.now().isoformat()
    }

def add_task(tasks: List[Task], description: str) -> Tuple[List[Task], Task]:
    """Create a new task."""
    if not description.strip():
        raise ValidationError("Description cannot be empty")
        
    new_id = max([t["id"] for t in tasks], default=0) + 1
    new_task = create_task_object(new_id, description)
    tasks.append(new_task)
    return tasks, new_task

def get_all_tasks(tasks: List[Task]) -> List[Task]:
    """Return all tasks."""
    return tasks

def complete_task(tasks: List[Task], task_id: int) -> Tuple[List[Task], Task]:
    """Mark a task as done."""
    for task in tasks:
        if task["id"] == task_id:
            if task["status"] == "done":
                raise TaskAlreadyCompletedError(f"Task {task_id} is already completed.")
            task["status"] = "done"
            return tasks, task
    raise TaskNotFoundError(f"Task with ID {task_id} not found")

def delete_task(tasks: List[Task], task_id: int) -> Tuple[List[Task], Task]:
    """Remove a task."""
    for i, task in enumerate(tasks):
        if task["id"] == task_id:
            deleted_task = tasks.pop(i)
            return tasks, deleted_task
    raise TaskNotFoundError(f"Task with ID {task_id} not found")
