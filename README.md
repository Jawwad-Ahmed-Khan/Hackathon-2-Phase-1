# Todo App

A user-friendly CLI Todo application built with Python, Typer, and Rich.

## Features

- **Simple Commands**: Add, list, complete, and delete tasks.
- **Visual Feedback**: Colorful output and tables.
- **Fail Softly**: Friendly error messages instead of stack traces.
- **Persistence**: Auto-saves to `~/.todo_app/todo.db`.

## Installation

1. Clone the repository.
2. Install dependencies:
   ```bash
   pip install typer rich
   ```

## Usage

```bash
# Interactive Mode (Menu)
python -m todo_app

# Add a task
python -m todo_app add "Buy milk"

# List tasks
python -m todo_app list

# Complete a task
python -m todo_app complete 1

# Delete a task
python -m todo_app delete 1

# Help
python -m todo_app --help
```
