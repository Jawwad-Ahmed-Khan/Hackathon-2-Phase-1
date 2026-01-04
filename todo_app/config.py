"""Configuration settings for Todo App."""
import os
from pathlib import Path

APP_NAME = "todo-app"
VERSION = "0.1.0"

# User home directory for storage
# Using ~/.todo_app/todo.db as per research.md
DATA_DIR = Path.home() / ".todo_app"
DB_PATH = DATA_DIR / "todo.db"

def init_db():
    """Ensure the data directory exists."""
    DATA_DIR.mkdir(parents=True, exist_ok=True)
