"""Unit tests for core logic."""
import pytest
from todo_app import core

def test_add_task():
    tasks = []
    updated_tasks, new_task = core.add_task(tasks, "Buy milk")
    
    assert len(updated_tasks) == 1
    assert new_task["id"] == 1
    assert new_task["description"] == "Buy milk"
    assert new_task["status"] == "pending"

def test_add_task_increments_id():
    tasks = [core.create_task_object(1, "First")]
    updated_tasks, new_task = core.add_task(tasks, "Second")
    
    assert new_task["id"] == 2
    assert len(updated_tasks) == 2

def test_add_task_empty_description_raises_error():
    with pytest.raises(core.ValidationError, match="Description cannot be empty"):
        core.add_task([], "")

def test_get_all_tasks():
    tasks = [core.create_task_object(1, "Task 1")]
    assert core.get_all_tasks(tasks) == tasks

def test_complete_task():
    tasks = [core.create_task_object(1, "Task 1")]
    updated_tasks, completed_task = core.complete_task(tasks, 1)
    
    assert completed_task["status"] == "done"
    assert updated_tasks[0]["status"] == "done"

def test_complete_task_not_found():
    with pytest.raises(core.TaskNotFoundError, match="Task with ID 99 not found"):
        core.complete_task([], 99)

def test_delete_task():
    tasks = [core.create_task_object(1, "Task 1")]
    updated_tasks, deleted_task = core.delete_task(tasks, 1)
    
    assert len(updated_tasks) == 0
    assert deleted_task["id"] == 1

def test_delete_task_not_found():
    with pytest.raises(core.TaskNotFoundError, match="Task with ID 99 not found"):
        core.delete_task([], 99)
