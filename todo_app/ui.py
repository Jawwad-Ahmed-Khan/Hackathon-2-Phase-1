"""UI helpers using Rich."""
from rich.console import Console

# Singleton console instance
console = Console()

def print_error(message: str):
    """Print an error message in red."""
    console.print(f"[red]✘ Error: {message}[/red]")