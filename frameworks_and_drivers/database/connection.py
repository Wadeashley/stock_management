"""
Database Connection

Creates and manages the SQLite database connection.
This module isolates the database configuration from the
rest of the application.
"""

import sqlite3


class DatabaseConnection:

    def __init__(self, database_name="stock_management.db"):
        self.database_name = database_name

    def connect(self):
        return sqlite3.connect(self.database_name)