"""Pytest configuration."""
import pytest
from pathlib import Path
import tempfile
import shutil
from todo_app import config

@pytest.fixture
def mock_db_path(monkeypatch):
    """Create a temporary directory for the DB file during tests."""
    with tempfile.TemporaryDirectory() as temp_dir:
        temp_path = Path(temp_dir) / "test_todo.db"
        monkeypatch.setattr(config, "DB_PATH", temp_path)
        monkeypatch.setattr(config, "DATA_DIR", Path(temp_dir))
        yield temp_path
