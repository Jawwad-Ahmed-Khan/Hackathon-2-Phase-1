# Todo App

A user-friendly, colorful CLI Todo application built with Python, [Typer](https://typer.tiangolo.com/), and [Rich](https://rich.readthedocs.io/).

## 🌟 Features

- **Simple Commands**: Intuitive CLI for adding, listing, completing, and deleting tasks.
- **Interactive Mode**: Run the app without arguments to enter a menu-driven interactive interface.
- **Task Filtering**: Filter your task list by status using `--completed` or `--pending` flags.
- **Visual Feedback**: Beautifully formatted tables and colorful status indicators.
- **Fail Softly**: Friendly, human-readable error messages instead of technical stack traces.
- **Persistence**: Automatically saves tasks to `~/.todo_app/todo.db` (JSON format).

## 🚀 Installation

### Prerequisites
- Python 3.10 or higher

### Steps
1. **Clone the repository**:
   ```bash
   git clone <your-repo-url>
   ```

2. **Set up a virtual environment** (recommended):
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**:
   ```bash
   pip install typer rich pytest
   ```

## 🛠️ Usage

### Command Line Interface

```bash
# View all available commands
python -m todo_app --help

# Add a new task
python -m todo_app add "Buy groceries"

# List all tasks
python -m todo_app list

# List only pending tasks
python -m todo_app list --pending

# List only completed tasks
python -m todo_app list --completed

# Mark a task as complete (use the ID from the list)
python -m todo_app complete 1

# Delete a task
python -m todo_app delete 1
```

### Interactive Mode
Run the app without any arguments to enter the interactive menu:
```bash
python -m todo_app
```

## 🧪 Development

### Running Tests
The project uses `pytest` for unit testing the core logic.
```bash
pytest
```

### Project Structure
- `todo_app/core.py`: Business logic and data structures.
- `todo_app/cli.py`: CLI command definitions using Typer.
- `todo_app/ui.py`: UI components and Rich formatting.
- `todo_app/storage.py`: Data persistence logic.
- `todo_app/config.py`: App configuration and paths.

## 📄 License
This project is for educational purposes as part of a Hackathon.