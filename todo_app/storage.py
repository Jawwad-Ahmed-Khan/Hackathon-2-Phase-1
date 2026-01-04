"""Storage handling for Todo App."""
import json
import os
import shutil
import tempfile
from typing import List
from todo_app import config, core, ui

def load_tasks() -> List[core.Task]:
    """Load tasks from JSON storage."""
    config.init_db()
    if not config.DB_PATH.exists():
        return []
    
    try:
        with open(config.DB_PATH, "r", encoding="utf-8") as f:
            return json.load(f)
    except json.JSONDecodeError:
        ui.print_error("Data file is corrupted. Starting with an empty list.")
        # Optionally backup the corrupted file here
        return []
    except Exception as e:
        ui.print_error(f"Failed to load tasks: {e}")
        return []

def save_tasks(tasks: List[core.Task]) -> None:
    """Save tasks to JSON storage using atomic write pattern."""
    config.init_db()
    
    # Write to a temporary file first
    try:
        with tempfile.NamedTemporaryFile("w", delete=False, encoding="utf-8", dir=config.DATA_DIR) as tmp:
            json.dump(tasks, tmp, indent=2)
            tmp_path = tmp.name
        
        # Atomically replace the target file
        shutil.move(tmp_path, config.DB_PATH)
    except Exception as e:
        ui.print_error(f"Failed to save tasks: {e}")
        # Clean up temp file if it exists and wasn't moved
        if 'tmp_path' in locals() and os.path.exists(tmp_path):
            os.remove(tmp_path)
        raise core.TodoAppError(f"Storage error: {e}")