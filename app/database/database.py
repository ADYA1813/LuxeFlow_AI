"""
LuxeFlow AI
Database Connection
"""

import sqlite3
from pathlib import Path


DATABASE_FILE = Path("app/database/queue.db")


class Database:

    def __init__(self):

        DATABASE_FILE.parent.mkdir(parents=True, exist_ok=True)

        self.connection = sqlite3.connect(DATABASE_FILE)

        self.connection.row_factory = sqlite3.Row

    def cursor(self):

        return self.connection.cursor()

    def commit(self):

        self.connection.commit()

    def close(self):

        self.connection.close()