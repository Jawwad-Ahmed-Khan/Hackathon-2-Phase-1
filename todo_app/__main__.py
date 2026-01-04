"""Entry point for the todo_app package."""
from todo_app import cli, config

if __name__ == "__main__":
    cli.app(prog_name=config.APP_NAME)
