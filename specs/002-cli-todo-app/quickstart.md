# Quickstart

## Installation

1. **Clone the repo**
2. **Install dependencies**:
   ```bash
   pip install typer rich pytest
   ```

## Running the App

The app is runnable via the `python -m` syntax or directly calling the entry point.

```bash
# View help
python -m todo_app --help

# Add a task
python -m todo_app add "Hello World"

# List tasks
python -m todo_app list
```

## Running Tests

```bash
pytest tests/
```
