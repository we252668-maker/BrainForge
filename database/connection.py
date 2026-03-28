from __future__ import annotations

import sqlite3
from pathlib import Path

from database.init_db import initialize_database
from utils.paths import ensure_data_dir, get_database_path


class DatabaseManager:
    def __init__(self, database_path: Path | None = None) -> None:
        ensure_data_dir()
        self.database_path = database_path or get_database_path()
        self._connection: sqlite3.Connection | None = None

    def initialize(self) -> None:
        connection = self.get_connection()
        initialize_database(connection)

    def get_connection(self) -> sqlite3.Connection:
        if self._connection is None:
            self._connection = sqlite3.connect(self.database_path)
            self._connection.row_factory = sqlite3.Row
        return self._connection
