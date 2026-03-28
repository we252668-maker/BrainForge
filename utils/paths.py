from __future__ import annotations

from pathlib import Path

from utils.config import DATABASE_FILE_NAME


BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"


def ensure_data_dir() -> Path:
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    return DATA_DIR


def get_database_path() -> Path:
    return ensure_data_dir() / DATABASE_FILE_NAME
