"""CLI commands using Typer."""
import typer
from rich.table import Table
from rich.prompt import Prompt
from typing import Optional
from todo_app import core, storage, ui

app = typer.Typer(pretty_exceptions_show_locals=False)

def interactive():
    """Run the app in interactive mode."""
    ui.console.print("[bold green]Welcome to Todo App Interactive Mode[/bold green]")
    while True:
        ui.console.print("\n[bold cyan]Menu:[/bold cyan]")
        ui.console.print("1. Add Task")
        ui.console.print("2. List Tasks")
        ui.console.print("3. Complete Task")
        ui.console.print("4. Delete Task")
        ui.console.print("5. Exit")
        
        choice = Prompt.ask("Select an option", choices=["1", "2", "3", "4", "5"], default="2")
        
        if choice == "1":
            description = Prompt.ask("Enter task description")
            add(description)
        elif choice == "2":
            list_tasks()
        elif choice == "3":
            task_id = int(Prompt.ask("Enter Task ID"))
            complete(task_id)
        elif choice == "4":
            task_id = int(Prompt.ask("Enter Task ID"))
            delete(task_id)
        elif choice == "5":
            ui.console.print("[yellow]Goodbye![/yellow]")
            break

@app.callback(invoke_without_command=True)
def main_callback(ctx: typer.Context):
    """
    Todo App CLI.
    """
    # Run interactive mode if no subcommand is invoked
    if ctx.invoked_subcommand is None:
        interactive()

def handle_exception(e: Exception):
    """Global exception handler logic."""
    if isinstance(e, core.TodoAppError):
        ui.print_error(str(e))
    else:
        ui.print_error(f"An unexpected error occurred: {e}")
        # In a real app, might want to log the traceback to a file

@app.command()
def add(description: str):
    """Add a new task."""
    try:
        tasks = storage.load_tasks()
        updated_tasks, new_task = core.add_task(tasks, description)
        storage.save_tasks(updated_tasks)
        ui.console.print(f"[green]✔ Added task: {new_task['description']} (ID: {new_task['id']})[/green]")
    except Exception as e:
        handle_exception(e)

@app.command(name="list")
def list_tasks(
    completed: bool = typer.Option(False, "--completed", "-c", help="Show only completed tasks."),
    pending: bool = typer.Option(False, "--pending", "-p", help="Show only pending tasks.")
):
    """List tasks. Default shows all. Use flags to filter."""
    try:
        tasks = storage.load_tasks()
        if not tasks:
            ui.console.print("No tasks found. Add one with `todo add`.")
            return

        filtered_tasks = []
        if completed and pending:
            # If both requested, show all (or logic could be different, but simplest is all)
            filtered_tasks = tasks
        elif completed:
            filtered_tasks = [t for t in tasks if t["status"] == "done"]
        elif pending:
            filtered_tasks = [t for t in tasks if t["status"] == "pending"]
        else:
            # Default: show all
            filtered_tasks = tasks

        if not filtered_tasks:
            status_filter = "completed" if completed else "pending"
            ui.console.print(f"No {status_filter} tasks found.")
            return

        table = Table("ID", "Status", "Description", "Created")
        for task in filtered_tasks:
            status_icon = "✔" if task["status"] == "done" else " "
            status_color = "green" if task["status"] == "done" else "yellow"
            table.add_row(
                str(task["id"]),
                f"[{status_color}]{status_icon}[/{status_color}]",
                task["description"],
                task["created_at"]
            )
        ui.console.print(table)
    except Exception as e:
        handle_exception(e)

@app.command()
def complete(task_id: int):
    """Mark a task as done."""
    try:
        tasks = storage.load_tasks()
        updated_tasks, task = core.complete_task(tasks, task_id)
        storage.save_tasks(updated_tasks)
        ui.console.print(f"[green]✔ Task {task_id} marked as done.[/green]")
    except Exception as e:
        handle_exception(e)

@app.command()
def delete(task_id: int):
    """Remove a task."""
    try:
        tasks = storage.load_tasks()
        updated_tasks, task = core.delete_task(tasks, task_id)
        storage.save_tasks(updated_tasks)
        ui.console.print(f"[green]✔ Task {task_id} deleted.[/green]")
    except Exception as e:
        handle_exception(e)

if __name__ == "__main__":
    app()